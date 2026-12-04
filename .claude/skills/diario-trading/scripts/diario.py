#!/usr/bin/env python3
"""Diario di trading: apre/chiude operazioni in un CSV, calcola statistiche e rigenera il diario in Markdown.
Solo libreria standard.

Esempi:
  diario.py apri --titolo MSFT --tipo demo --segnale "martello su PM100 + conferma" --entrata 102 --stop 96 --obiettivo 118 --quote 1
  diario.py chiudi --id 1 --uscita 110 --regole si --note "uscito a pareggio"
  diario.py stats
"""
import argparse
import csv
import datetime as dt
import os
import sys

CAMPI = ["id", "tipo", "data_apertura", "titolo", "segnale", "entrata", "stop", "obiettivo", "quote",
         "commissioni", "rischio_eur", "data_chiusura", "uscita", "risultato_eur", "R", "regole", "note"]


def percorsi(base):
    return os.path.join(base, "trading", "diario", "operazioni.csv"), os.path.join(base, "trading", "diario-simulato.md")


def leggi(csv_path):
    if not os.path.exists(csv_path):
        return []
    with open(csv_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def scrivi(csv_path, righe):
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPI)
        w.writeheader()
        w.writerows(righe)


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def statistiche(righe, tipo=None):
    chiuse = [r for r in righe if r["data_chiusura"] and (tipo is None or r["tipo"] == tipo)]
    aperte = [r for r in righe if not r["data_chiusura"] and (tipo is None or r["tipo"] == tipo)]
    vinte = [r for r in chiuse if num(r["risultato_eur"]) > 0]
    perse = [r for r in chiuse if num(r["risultato_eur"]) <= 0]
    tot = sum(num(r["risultato_eur"]) for r in chiuse)
    media_v = sum(num(r["risultato_eur"]) for r in vinte) / len(vinte) if vinte else 0
    media_p = sum(num(r["risultato_eur"]) for r in perse) / len(perse) if perse else 0
    rs = [num(r["R"]) for r in chiuse if num(r["R"]) is not None]
    regole_ok = [r for r in chiuse if r["regole"] == "si"]
    return {
        "chiuse": len(chiuse), "aperte": len(aperte), "vinte": len(vinte), "perse": len(perse),
        "pct_vinte": (len(vinte) / len(chiuse) * 100) if chiuse else 0,
        "totale": tot, "media_vinte": media_v, "media_perse": media_p,
        "R_medio": (sum(rs) / len(rs)) if rs else 0,
        "regole_pct": (len(regole_ok) / len(chiuse) * 100) if chiuse else 0,
    }


def testo_stats(s, etichetta):
    return (f"**{etichetta}:** {s['chiuse']} chiuse ({s['vinte']} vinte, {s['perse']} perse, "
            f"{s['pct_vinte']:.0f}% vinte) · aperte {s['aperte']} · risultato {s['totale']:+.2f} EUR · "
            f"media vinte {s['media_vinte']:+.2f} · media perse {s['media_perse']:+.2f} · "
            f"R medio {s['R_medio']:+.2f} · regole rispettate {s['regole_pct']:.0f}%")


def rigenera_md(md_path, righe):
    out = ["# Diario di trading", "",
           "*Generato dalla skill `diario-trading` da `trading/diario/operazioni.csv`. Non modificare a mano: chiedi a Claude.*", "",
           "Ogni operazione si scrive **prima** di sapere come va a finire.", "",
           "## Statistiche", "",
           testo_stats(statistiche(righe, "demo"), "Demo"), "",
           testo_stats(statistiche(righe, "reale"), "Reale"), "",
           "## Operazioni", "",
           "| # | Tipo | Data | Titolo | Segnale | Entrata | Stop | Obiettivo | Quote | Rischio € | Chiusura | Uscita | Risultato € | R | Regole | Note |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in righe:
        out.append("| " + " | ".join([r["id"], r["tipo"], r["data_apertura"], r["titolo"], r["segnale"], r["entrata"], r["stop"],
                                         r["obiettivo"], r["quote"], r["rischio_eur"], r["data_chiusura"] or "aperta",
                                         r["uscita"], r["risultato_eur"], r["R"], r["regole"], r["note"]]) + " |")
    if not righe:
        out.append("| | | | | | | | | | | | | | | | |")
    out += ["", "## Passaggio alla fase 3 (tutti sì)",
            "- [ ] Almeno 10 operazioni demo chiuse", "- [ ] Regole rispettate nel 100% dei casi",
            "- [ ] Risultato demo totale ≥ 0", "- [ ] Fondo trading reale ≥ 1.000 €", ""]
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def main(argv=None):
    p = argparse.ArgumentParser(description="Diario di trading")
    p.add_argument("--base", default=".", help="cartella del progetto (default: corrente)")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("apri")
    a.add_argument("--titolo", required=True)
    a.add_argument("--tipo", choices=["demo", "reale"], default="demo")
    a.add_argument("--segnale", required=True)
    a.add_argument("--entrata", type=float, required=True)
    a.add_argument("--stop", type=float, required=True)
    a.add_argument("--obiettivo", type=float, required=True)
    a.add_argument("--quote", type=float, required=True)
    a.add_argument("--commissione", type=float, default=1.0)
    a.add_argument("--data", default=dt.date.today().isoformat())
    a.add_argument("--note", default="")
    c = sub.add_parser("chiudi")
    c.add_argument("--id", required=True)
    c.add_argument("--uscita", type=float, required=True)
    c.add_argument("--regole", choices=["si", "no"], required=True, help="ho rispettato tutte le regole?")
    c.add_argument("--data", default=dt.date.today().isoformat())
    c.add_argument("--note", default="")
    sub.add_parser("stats")
    sub.add_parser("md")
    args = p.parse_args(argv)

    csv_path, md_path = percorsi(args.base)
    righe = leggi(csv_path)

    if args.cmd == "apri":
        if args.stop >= args.entrata:
            print("ERRORE: lo stop deve essere sotto l'entrata.")
            return 2
        nuovo_id = str(max([int(r["id"]) for r in righe] + [0]) + 1)
        comm = 2 * args.commissione
        rischio = args.quote * (args.entrata - args.stop) + comm
        righe.append({"id": nuovo_id, "tipo": args.tipo, "data_apertura": args.data, "titolo": args.titolo,
                      "segnale": args.segnale.replace("|", "/"), "entrata": f"{args.entrata:g}", "stop": f"{args.stop:g}",
                      "obiettivo": f"{args.obiettivo:g}", "quote": f"{args.quote:g}", "commissioni": f"{comm:.2f}",
                      "rischio_eur": f"{rischio:.2f}", "data_chiusura": "", "uscita": "", "risultato_eur": "",
                      "R": "", "regole": "", "note": args.note.replace("|", "/")})
        print(f"Aperta operazione #{nuovo_id} {args.titolo} ({args.tipo}): rischio {rischio:.2f} EUR")
    elif args.cmd == "chiudi":
        r = next((r for r in righe if r["id"] == str(args.id)), None)
        if r is None or r["data_chiusura"]:
            print(f"ERRORE: operazione #{args.id} non trovata o gia chiusa.")
            return 2
        entrata, stop, quote, comm = num(r["entrata"]), num(r["stop"]), num(r["quote"]), num(r["commissioni"])
        risultato = quote * (args.uscita - entrata) - comm
        unita_r = quote * (entrata - stop) + comm
        r.update({"data_chiusura": args.data, "uscita": f"{args.uscita:g}", "risultato_eur": f"{risultato:.2f}",
                  "R": f"{risultato / unita_r:.2f}", "regole": args.regole,
                  "note": (r["note"] + " " + args.note).strip().replace("|", "/")})
        print(f"Chiusa operazione #{args.id}: {risultato:+.2f} EUR ({risultato / unita_r:+.2f} R)")
    if args.cmd in ("apri", "chiudi"):
        scrivi(csv_path, righe)
    if args.cmd in ("apri", "chiudi", "md"):
        rigenera_md(md_path, righe)
    print(testo_stats(statistiche(righe, "demo"), "Demo"))
    print(testo_stats(statistiche(righe, "reale"), "Reale"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
