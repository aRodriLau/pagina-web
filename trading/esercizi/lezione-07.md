# Esercizi · Lezione 7 (opzioni, le basi)

Lezione: [07-opzioni-base.md](../lezioni/07-opzioni-base.md) · solo teoria, le opzioni si simulano su carta durante la demo.

## Domande di verifica
| # | Domanda | Tua risposta | Correzione |
|---|---|---|---|
| 1 | Call strike 100 $, premio 5 $. A scadenza l'azione vale 98 $: quanto perdi per azione? | "Compro dove costa di meno, lo strike è la soglia, perderei il 2% per azione" | 🟡 Giusto che **non eserciti** (sul mercato costa 98 $, meno dello strike) e che lo strike è la soglia. Ma la perdita è **tutto il premio: 5 $ per azione** (= 500 $ per contratto, −100% di quello che hai pagato). I 2 $ tra 98 e 100 non contano: la call scade senza valore. Per guadagnare, a scadenza l'azione doveva superare **105 $** (strike + premio = punto di pareggio) |
| 2 | Perché chi vende una call senza avere le azioni rischia moltissimo? | (esempio TV) "Se costa 200 guadagno 95, ma se non ce l'ha sono fregato" | 🟡 Il conto del **compratore** è giusto: 200 − 100 − 5 = **+95**. Ma il compratore non è "fregato": il venditore è **obbligato** a consegnare (e la borsa lo garantisce). Senza azioni deve comprarle a 200 e darle a 100: perde 100 − 5 di premio = **−95**. A 300 perde 195, a 500 perde 395: **perdita senza limite**, mentre il guadagno massimo è il premio (5). Per questo noi non vendiamo mai call "scoperte" |
| 3 | Perché con 1.000 € e rischio 1% le opzioni oggi non sono adatte? | "Il rischio dell'1% è il massimo che si può accettare" | 🟡 Giusto il principio, manca il collegamento: 1% = **10 €** (8 € tolte le commissioni). Un contratto = 100 azioni, quindi costa **centinaia o migliaia di $** (es. call su Visa ≈ 1.500-2.000 $). Il premio è la perdita massima e con le opzioni perderlo tutto è frequente → si rischierebbe 150-200 volte il limite |

**Domande di verifica: 3/3 fatte** (tutte 🟡: concetti giusti, conti da completare). Si ripassano facendo le call simulate su carta durante la demo.
