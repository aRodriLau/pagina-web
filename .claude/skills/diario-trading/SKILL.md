---
name: diario-trading
description: Gestisce il diario di trading dell'utente (demo e reale) in trading/diario/operazioni.csv e rigenera trading/diario-simulato.md con le statistiche. Usala quando l'utente apre, chiude o racconta un'operazione, chiede come sta andando, chiede statistiche (percentuale vinte, risultato, R medio) o una revisione delle sue operazioni.
---

# Diario di trading

## Regole
- Un'operazione si registra **prima** di sapere come finisce (entrata, stop, obiettivo, motivo).
- Non inventare numeri: se mancano entrata, stop, obiettivo, quote o prezzo di uscita, chiedili.
- `tipo`: `demo` (fase 2, uCharts) o `reale` (fase 3). Controlla la fase in `trading/PERCORSO.md`.
- Alla chiusura chiedi sempre: **"hai rispettato tutte le regole?"** (si/no). È la statistica più importante.
- Il file Markdown è generato: non modificarlo a mano, usa lo script.

## Comandi (dalla radice del progetto)
```bash
# aprire (quote e stop di solito arrivano dalla skill canale-rialzista)
python3 .claude/skills/diario-trading/scripts/diario.py apri --titolo MSFT --tipo demo \
  --segnale "martello su PM100 + verde + MACD" --entrata 102 --stop 96 --obiettivo 118 --quote 1

# chiudere
python3 .claude/skills/diario-trading/scripts/diario.py chiudi --id 1 --uscita 110 --regole si --note "pareggio"

# statistiche / rigenerare il Markdown
python3 .claude/skills/diario-trading/scripts/diario.py stats
python3 .claude/skills/diario-trading/scripts/diario.py md
```
Commissioni: 1 € per ordine (Trade Republic), quindi 2 € per operazione; cambiabili con `--commissione`.
`R` = risultato diviso il rischio iniziale (1 R = hai guadagnato quanto rischiavi).

## Revisione (ogni 5 operazioni)
Leggi il CSV e commenta: percentuale vinte, media vinte e perse, R medio, regole rispettate, errori ricorrenti
(entrate senza conferma, stop spostati, uscite anticipate). Proponi **una sola** correzione alla volta e,
se l'utente è d'accordo, aggiornala in `trading/strategia.md`.
Esame per la fase 3: almeno 10 demo chiuse, regole al 100%, risultato ≥ 0, fondo reale ≥ 1.000 €.
