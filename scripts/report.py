"""Crea il report Excel dai risultati in cypress/results.

Uso: python3 scripts/report.py <uscita.xlsx> [note.json]
note.json (facoltativo): lista di {"gravita","concessionaria","problema","prova","azione"}
"""
import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE = Path(__file__).parent.parent / "cypress"
ARGOMENTI = {
    "i.1": "Pedaggio", "i.2": "Aree di servizio o di parcheggio",
    "i.3": "Infrastruttura e viabilità", "i.4": "Altro",
    "r.1": "Pedaggio", "r.2": "Aree di servizio o di parcheggio",
    "r.3": "Infrastruttura e viabilità", "r.4": "Altro",
}
FONT = "Arial"
BLU, CHIARO = "24188C", "EEEDF8"
COLORI = {"OK": ("D8F3DC", "1B5E20"), "ERRORE": ("FFD6D6", "9B1C1C"),
          "DA VERIFICARE": ("FFF0C2", "7A5200"), "SENZA EXCEL": ("E3E7ED", "3B4758"),
          "NON ESEGUITO": ("E3E7ED", "3B4758")}
BORDO = Border(bottom=Side(style="thin", color="D9D9E3"))


def righe(nome):
    f = BASE / "results" / nome
    return [json.loads(r) for r in f.read_text(encoding="utf-8").splitlines()] if f.exists() else []


def tabella(ws, titoli, dati, larghezze, col_esito=None, col_link=(), riga0=1):
    for c, (t, w) in enumerate(zip(titoli, larghezze), 1):
        x = ws.cell(riga0, c, t)
        x.font = Font(name=FONT, bold=True, color="FFFFFF")
        x.fill = PatternFill("solid", fgColor=BLU)
        x.alignment = Alignment(vertical="center", wrap_text=True)
        ws.column_dimensions[get_column_letter(c)].width = w
    ws.row_dimensions[riga0].height = 28
    for r, riga in enumerate(dati, riga0 + 1):
        for c, v in enumerate(riga, 1):
            x = ws.cell(r, c, v)
            x.font = Font(name=FONT, size=10)
            x.alignment = Alignment(vertical="top", wrap_text=True)
            x.border = BORDO
            if c in col_link and str(v or "").startswith("http"):
                x.hyperlink = v
                x.font = Font(name=FONT, size=10, color="0563C1", underline="single")
    if col_esito and dati:
        lettera = get_column_letter(col_esito)
        area = f"{lettera}{riga0 + 1}:{lettera}{riga0 + len(dati)}"
        for testo, (sf, tx) in COLORI.items():
            ws.conditional_formatting.add(area, CellIsRule(
                operator="equal", formula=[f'"{testo}"'],
                fill=PatternFill("solid", bgColor=sf), font=Font(bold=True, color=tx)))
    ws.freeze_panes = ws.cell(riga0 + 1, 1)
    if dati:
        ws.auto_filter.ref = f"A{riga0}:{get_column_letter(len(titoli))}{riga0 + len(dati)}"
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def main():
    voci = json.loads((BASE / "fixtures/link-attesi.json").read_text(encoding="utf-8"))
    note = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")) if len(sys.argv) > 2 else []
    fatti = {(r["codice"], r["concessionaria"]): r for r in righe("percorso.jsonl")}

    percorso = []
    for v in voci:
        for cod, arg in ARGOMENTI.items():
            r, atteso = fatti.get((cod, v["concessionaria"])), v["attesi"].get(cod)
            if not r:
                esito, trovato, luoghi = "NON ESEGUITO", None, None
            else:
                trovato = r["primo"]["href"]
                luoghi = r["primo"]["luogo"] + "\n" + r["ultimo"]["luogo"]
                uguali = trovato == r["ultimo"]["href"]
                if atteso and (not uguali or trovato != atteso):
                    esito = "ERRORE"
                    if not uguali:
                        trovato += "\n" + r["ultimo"]["href"]
                else:
                    esito = "OK" if atteso else "SENZA EXCEL"
            percorso.append([len(percorso) + 1, v["concessionaria"],
                             "Richiedi informazioni" if cod[0] == "i" else "Presenta un reclamo",
                             cod, arg, luoghi, atteso, trovato, esito, v["file"]])

    dest = []
    # facoltativo: pagine aperte con un browser vero, {"url", "status"}
    browser = {b["url"]: b["status"] for b in righe("browser.jsonl")}
    for d in righe("destinazioni.jsonl"):
        usato = sorted({v["concessionaria"] for v in voci if d["url"] in v["attesi"].values()})
        if d["status"] == 403 and browser.get(d["url"]) == 200:
            esito, nota = "OK", "Il sito blocca le richieste automatiche (403), ma la pagina si apre con un browser"
        elif d["status"] == 403:
            esito, nota = "DA VERIFICARE", "Il sito blocca le richieste automatiche: aprire il link a mano"
        elif d["status"] >= 500:
            esito, nota = "DA VERIFICARE", "Il server non ha risposto correttamente durante il test"
        elif d["status"] >= 400:
            esito, nota = "ERRORE", "Pagina non trovata o rifiutata"
        elif not d["ancoraOk"]:
            esito, nota = "ERRORE", "La pagina si apre ma la sezione indicata dopo # non esiste"
        else:
            esito, nota = "OK", None
        dest.append([d["url"], ", ".join(usato), d["status"], esito, nota])

    wb = Workbook()
    ws = wb.active
    ws.title = "Riepilogo"
    n, m = len(percorso) + 1, len(dest) + 1
    ws["A1"] = "Flowais – controllo dei link per concessionaria"
    ws["A1"].font = Font(name=FONT, size=16, bold=True, color=BLU)
    ws["A2"] = ("Percorso provato: sezione → argomento → ricerca concessionaria → Seleziona → link finale, "
                "confrontato con gli Excel. Nessun modulo è stato inviato.")
    ws["A2"].font = Font(name=FONT, size=10, color="555555")
    conti = [("Percorsi provati", f"=COUNTA('Test percorso'!A2:A{n})-COUNTIF('Test percorso'!I2:I{n},\"NON ESEGUITO\")"),
             ("Link uguali all'Excel", f"=COUNTIF('Test percorso'!I2:I{n},\"OK\")"),
             ("Link diversi dall'Excel", f"=COUNTIF('Test percorso'!I2:I{n},\"ERRORE\")"),
             ("Percorsi senza Excel di riferimento", f"=COUNTIF('Test percorso'!I2:I{n},\"SENZA EXCEL\")"),
             ("Pagine di destinazione funzionanti", f"=COUNTIF('Pagine destinazione'!D2:D{m},\"OK\")"),
             ("Pagine di destinazione da verificare o in errore",
              f"=COUNTA('Pagine destinazione'!A2:A{m})-COUNTIF('Pagine destinazione'!D2:D{m},\"OK\")")]
    for i, (t, f) in enumerate(conti, 4):
        ws.cell(i, 1, t).font = Font(name=FONT, size=11)
        x = ws.cell(i, 2, f)
        x.font = Font(name=FONT, size=12, bold=True)
        x.alignment = Alignment(horizontal="center")
        for c in (1, 2):
            ws.cell(i, c).fill = PatternFill("solid", fgColor=CHIARO)
    esiti = {(p[1], p[3]): p[8] for p in percorso}
    matrice = [[v["concessionaria"]] + [esiti[(v["concessionaria"], c)] for c in ARGOMENTI] for v in voci]
    tabella(ws, ["Concessionaria"] + [f"{c} {'Info' if c[0] == 'i' else 'Reclamo'}\n{a}" for c, a in ARGOMENTI.items()],
            matrice, [48] + [17] * 8, riga0=12)
    ws.row_dimensions[12].height = 48
    area = f"B13:I{12 + len(matrice)}"
    for r in ws[area]:
        for x in r:
            x.alignment = Alignment(horizontal="center")
    for testo, (sf, tx) in COLORI.items():
        ws.conditional_formatting.add(area, CellIsRule(operator="equal", formula=[f'"{testo}"'],
                                      fill=PatternFill("solid", bgColor=sf), font=Font(bold=True, color=tx)))
    ws.freeze_panes = None

    ws = wb.create_sheet("Da correggere")
    tabella(ws, ["N.", "Gravità", "Concessionaria", "Problema", "Come l'ho visto", "Cosa fare"],
            [[i, x["gravita"], x["concessionaria"], x["problema"], x["prova"], x["azione"]] for i, x in enumerate(note, 1)],
            [6, 12, 30, 55, 60, 50])
    tabella(wb.create_sheet("Test percorso"),
            ["N.", "Concessionaria", "Sezione", "Codice", "Argomento", "Luoghi selezionati (primo e ultimo in elenco)",
             "Link atteso (Excel)", "Link trovato sul portale", "Esito", "File Excel"],
            percorso, [6, 32, 22, 9, 26, 48, 58, 58, 16, 46], col_esito=9, col_link=(7, 8))
    tabella(wb.create_sheet("Pagine destinazione"),
            ["Link", "Usato da", "Risposta HTTP", "Esito", "Nota"],
            dest, [80, 40, 12, 18, 50], col_esito=4, col_link=(1,))
    wb.save(sys.argv[1])
    print({e: sum(p[8] == e for p in percorso) for e in COLORI}, len(dest))


if __name__ == "__main__":
    main()
