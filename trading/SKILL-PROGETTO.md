# 🛠️ Le nostre skill: il progetto

**Obiettivo:** trasformare il nostro metodo (libro + strategia + regole di rischio) in skill di Claude che lo applicano
**sempre allo stesso modo**, in italiano, in euro, per Trade Republic.

> Le skill non prevedono il futuro e non decidono al posto tuo. Fanno una cosa preziosa:
> applicano **le tue regole** ogni volta, senza emozioni, e tengono traccia di tutto.

Ispirazione: la struttura di [jakeschincariol/trader-skill](https://github.com/jakeschincariol/trader-skill)
(una skill per compito, script semplici in Python, nessun ordine senza il tuo sì). Il contenuto è **nostro**.

## Le skill

| # | Skill | Cosa fa | Stato |
|---|---|---|---|
| 1 | `canale-rialzista` | checklist della strategia + quote, rischio in € (commissioni comprese), R/R, verdetto ENTRA / NON ENTRARE | ✅ v1 |
| 2 | `diario-trading` | apre/chiude operazioni, statistiche (vinte, R medio, **regole rispettate**), rigenera il diario | ✅ v1 |
| 3 | `coach-percorso` | sa a che passo sei, ti fa le domande di verifica, corregge gli esercizi, aggiorna PERCORSO.md | 🔜 |
| 4 | `scheda-azienda` | compila la scheda di un'azienda: ricavi, utile, margine, ROE, P/E, trimestrali | 🔜 |
| 5 | `eventi-mercato` | prima di entrare controlla trimestrali, inflazione (CPI), Fed/BCE | 🔜 |
| 6 | `revisione-settimanale` | ogni weekend: watchlist, operazioni aperte, diario, prossimo studio | 🔜 |
| 7 | `opzioni-protezione` | (fase 4) protective put sulle azioni che hai, sopra `options-strategy-advisor` | ⏸️ più avanti |

Skill di supporto già installate: `position-sizer`, `technical-analyst`, `options-strategy-advisor` (tradermonty).

## Come si usano
Basta parlare normalmente con Claude nel progetto:
- *"ecco il grafico di ASML, posso entrare?"* → `canale-rialzista`
- *"apro in demo MSFT a 480, stop 465, obiettivo 520, 1 azione"* → `diario-trading`
- *"come sta andando la demo?"* → `diario-trading` (statistiche)

## Limiti (onesti)
- I **dati di prezzo** li fornisci tu (screenshot e numeri da uCharts / Trade Republic): da questa sessione cloud
  i siti di dati finanziari sono bloccati. Su Claude Desktop, in locale, potremo valutare una fonte dati.
- Le skill controllano le regole che **dichiari** (es. "c'è il martello?"): la lettura del grafico resta da verificare.
