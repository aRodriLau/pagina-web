#!/usr/bin/env python3
"""Piano operazione per la strategia "Canale rialzista" (libro di Cardona + regole di rischio).

Calcola quote, rischio in euro (commissioni comprese), rapporto recompensa/riesgo e
verifica la checklist della strategia. Stampa un verdetto: ENTRA / NON ENTRARE.
Solo libreria standard.
"""
import argparse
import math
import sys


def si_no(v):
    v = str(v).strip().lower()
    if v in ("s", "si", "sì", "y", "yes", "true", "1"):
        return True
    if v in ("n", "no", "false", "0"):
        return False
    raise argparse.ArgumentTypeError(f"usa si/no, non '{v}'")


def main(argv=None):
    p = argparse.ArgumentParser(description="Piano operazione - strategia Canale rialzista")
    p.add_argument("--titolo", required=True)
    p.add_argument("--capitale", type=float, required=True, help="fondo trading in euro")
    p.add_argument("--entrata", type=float, required=True)
    p.add_argument("--stop", type=float, required=True)
    p.add_argument("--obiettivo", type=float, required=True, help="linea superiore del canale")
    p.add_argument("--rischio-pct", type=float, default=1.0, help="percentuale del fondo a rischio (0.5 per le prime 10 reali)")
    p.add_argument("--commissione", type=float, default=1.0, help="commissione per ordine (Trade Republic: 1 euro)")
    p.add_argument("--frazioni", action="store_true", help="permetti frazioni di azione")
    p.add_argument("--tendenza", type=si_no, required=True, help="regola 1: massimi/minimi crescenti, prezzo sopra PM100 e PM200, canale")
    p.add_argument("--zona", type=si_no, required=True, help="regola 2: linea inferiore del canale e/o PM100")
    p.add_argument("--pattern", type=si_no, required=True, help="3a: pattern rialzista (martello, engulfing...)")
    p.add_argument("--conferma", type=si_no, required=True, help="3b: candela verde di conferma")
    p.add_argument("--macd", type=si_no, default=False, help="3c: MACD incrocia verso l'alto")
    p.add_argument("--orario", type=si_no, default=False, help="3d: conferma su grafico orario")
    p.add_argument("--trimestrale-vicina", type=si_no, default=False, help="trimestrale entro 5 giorni di borsa")
    p.add_argument("--aperte", type=int, default=0, help="operazioni gia aperte")
    p.add_argument("--quota-ai-pct", type=float, default=0.0, help="percentuale del fondo gia in titoli AI")
    p.add_argument("--titolo-ai", type=si_no, default=False, help="questo titolo e AI/semiconduttori")
    a = p.parse_args(argv)

    blocchi, avvisi = [], []
    if a.stop >= a.entrata:
        print("ERRORE: lo stop deve essere sotto l'entrata.")
        return 2
    if a.obiettivo <= a.entrata:
        print("ERRORE: l'obiettivo deve essere sopra l'entrata.")
        return 2

    # Checklist strategia
    if not a.tendenza:
        blocchi.append("Regola 1: tendenza NON rialzista (mai contro la tendenza)")
    if not a.zona:
        blocchi.append("Regola 2: prezzo NON nella zona economica (linea inferiore / PM100)")
    if not a.pattern:
        blocchi.append("Regola 3a: manca il pattern rialzista")
    if not a.conferma:
        blocchi.append("Regola 3b: manca la candela verde di conferma (obbligatoria)")
    if not (a.macd or a.orario):
        blocchi.append("Regola 3c/3d: serve almeno una conferma tra MACD e grafico orario")
    if a.trimestrale_vicina:
        blocchi.append("Trimestrale vicina: niente operazioni nuove nei giorni prima")
    if a.aperte >= 3:
        blocchi.append("Gia 3 operazioni aperte (massimo 3)")

    # Numeri
    rischio_az = a.entrata - a.stop
    rr = (a.obiettivo - a.entrata) / rischio_az
    budget = a.capitale * a.rischio_pct / 100.0
    budget_netto = budget - 2 * a.commissione  # acquisto + vendita
    if budget_netto <= 0:
        blocchi.append(f"Le commissioni ({2*a.commissione:.2f} EUR) superano il rischio consentito ({budget:.2f} EUR): fondo troppo piccolo")
        quote = 0
    else:
        q = budget_netto / rischio_az
        quote = math.floor(q * 10000) / 10000 if a.frazioni else math.floor(q)
    # limite: non investire piu del capitale
    if quote * a.entrata > a.capitale:
        quote = math.floor(a.capitale / a.entrata * (10000 if a.frazioni else 1)) / (10000 if a.frazioni else 1)
        avvisi.append("Quote ridotte: l'investimento superava il fondo")
    if quote <= 0 and not any("commissioni" in b for b in blocchi):
        blocchi.append("Con questo stop non si puo comprare nemmeno 1 azione intera (prova --frazioni o uno stop piu vicino)")

    investito = quote * a.entrata
    perdita = quote * rischio_az + 2 * a.commissione if quote else 0.0
    guadagno = quote * (a.obiettivo - a.entrata) - 2 * a.commissione if quote else 0.0
    if rr < 2:
        blocchi.append(f"Recompensa/riesgo {rr:.2f} : 1 sotto il minimo 2 : 1")
    if quote and 2 * a.commissione > 0.2 * perdita:
        avvisi.append("Le commissioni pesano piu del 20% del rischio")
    if a.titolo_ai and a.capitale > 0:
        nuova = a.quota_ai_pct + investito / a.capitale * 100
        if nuova > 30:
            blocchi.append(f"Titoli AI al {nuova:.0f}% del fondo (massimo 30%)")

    pareggio = a.entrata + (a.obiettivo - a.entrata) / 2

    verdetto = "NON ENTRARE" if blocchi else "ENTRA (secondo le regole)"
    print(f"# Piano operazione: {a.titolo}\n")
    print(f"**Verdetto: {verdetto}**\n")
    if blocchi:
        print("Motivi:")
        for b in blocchi:
            print(f"- ❌ {b}")
        print()
    if avvisi:
        print("Avvisi:")
        for w in avvisi:
            print(f"- ⚠️ {w}")
        print()
    print("| Voce | Valore |\n|---|---|")
    print(f"| Fondo | {a.capitale:.2f} EUR |")
    print(f"| Rischio massimo ({a.rischio_pct:g}%) | {budget:.2f} EUR (commissioni comprese) |")
    print(f"| Entrata | {a.entrata:.2f} |")
    print(f"| Stop loss | {a.stop:.2f} (rischio per azione {rischio_az:.2f}) |")
    print(f"| Obiettivo (linea superiore) | {a.obiettivo:.2f} |")
    print(f"| Recompensa / riesgo | {rr:.2f} : 1 |")
    print(f"| Quote | {quote:g} |")
    print(f"| Investimento | {investito:.2f} EUR |")
    print(f"| Se scatta lo stop | -{perdita:.2f} EUR |")
    print(f"| Se arriva all'obiettivo | +{guadagno:.2f} EUR |")
    print(f"| Stop a pareggio quando arriva a | {pareggio:.2f} |")
    print("| Uscita per tempo | dopo 5 settimane senza obiettivo |")
    print("\nPromemoria: allarme di prezzo su stop e obiettivo; annotare nel diario PRIMA di sapere come finisce.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
