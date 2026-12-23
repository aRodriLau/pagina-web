"""Legge gli Excel delle concessionarie e crea cypress/fixtures/link-attesi.json.

Uso: python3 scripts/excel_to_fixture.py <cartella-con-gli-xlsx>
Richiede: pip install openpyxl
"""
import json
import re
import sys
from pathlib import Path

import openpyxl

# parte iniziale del nome file -> nome esatto mostrato dal portale
NOMI = {
    "A22": "Autostrada del Brennero",
    "ADF": "Autostrada dei Fiori S.p.A.",
    "AP": "Autovia Padana",
    "APL": "Autostrada Pedemontana Lombarda",
    "ASPI": "Autostrade per l'Italia",
    "ASTI - CUNEO": "Autostrada Asti-Cuneo S.p.A.",
    "BSPD": "Autostrada BS-VR-PD S.p.A",
    "BreBeMi": "Brebemi S.p.A.",
    "CAV": "C.A.V. S.p.A.",
    "CDT": "CDT - Concessioni del Tirreno S.p.A.",
    "Mi-Se": "Milano Serravalle Milano Tangenziali S.p.A.",
    "SAAA": "Autostrade Alto Adriatico SpA",
    "SALT": "Società Autostrada Ligure Toscana p.a.",
    "SAT": "S.A.T.",
    "SATAP": "S.A.T.A.P. S.p.A. Tronco A4",
    "SAV": "S.A.V.",
    "SITAF": "S.I.T.A.F. S.p.a",
    "SPN": "Salerno Pompei Napoli",
    "SdP": "Strada dei Parchi",
    "TANA": "Tangenziale di Napoli S.p.A.",
    "Tangenziale_Esterna": "Tangenziale Esterna S.p.A.",
}
# presenti sul portale ma senza Excel: il link viene solo registrato
SENZA_EXCEL = ["ITP S.p.A. Tronco 1/2", "R.A.V."]
CODICI = [(r"pedaggio", 1), (r"aree di servizio", 2), (r"strad|infrastruttura", 3), (r"altr", 4)]


def numero(testo):
    for schema, n in CODICI:
        if re.search(schema, testo, re.I):
            return n
    raise ValueError(f"Argomento non riconosciuto: {testo}")


def url_cella(cella):
    link = cella.hyperlink
    testo = str(cella.value).strip()
    if testo.startswith("http"):
        return testo
    return ((link.target or "") + (f"#{link.location}" if link.location else "")).strip()


def leggi(file):
    chiave = re.split(r"[ _-]*Flowais", file.name)[0].strip(" -_")
    attesi = {}
    for foglio in openpyxl.load_workbook(file):
        prefisso = "i" if "informazioni" in foglio.title.lower() else "r"
        gruppo = None
        for riga in range(2, foglio.max_row + 1):
            etichetta, cella = foglio.cell(riga, 1).value, foglio.cell(riga, 2)
            if not etichetta:
                continue
            if cella.value is None:  # riga titolo, seguita dai sottocasi c.1, c.2...
                gruppo = etichetta
                continue
            codice = f"{prefisso}.{numero(gruppo or etichetta)}"
            url = url_cella(cella)
            if attesi.setdefault(codice, url) != url:
                raise ValueError(f"{file.name}: più link diversi per {codice}")
    if len(attesi) != 8:
        raise ValueError(f"{file.name}: trovati {len(attesi)} argomenti invece di 8")
    return {"concessionaria": NOMI[chiave], "file": file.name, "attesi": attesi}


def main():
    voci = [leggi(f) for f in sorted(Path(sys.argv[1]).glob("*.xlsx"))]
    voci += [{"concessionaria": n, "file": None, "attesi": {}} for n in SENZA_EXCEL]
    uscita = Path(__file__).parent.parent / "cypress/fixtures/link-attesi.json"
    uscita.parent.mkdir(parents=True, exist_ok=True)
    uscita.write_text(json.dumps(voci, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(voci)} concessionarie -> {uscita}")


if __name__ == "__main__":
    main()
