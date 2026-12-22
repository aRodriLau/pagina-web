# Esercizi · Lezione 8 (gli spread)

Lezione: [08-spread.md](../lezioni/08-spread.md) · solo teoria e simulazione su carta.

## Domande di verifica
| # | Domanda | Tua risposta | Correzione |
|---|---|---|---|
| 1 | Compro call 50 (pago 4 $), vendo call 60 (incasso 1,5 $): costo, perdita e guadagno massimi? | "Guadagno −4 + 10" | 🟡 Giusto il metodo (spesa di oggi + distanza 50→60 = 10 $), ma manca l'**incasso** della call venduta. Oggi: −4 + 1,5 = **−2,5 $**. Caso peggiore (sotto 50 $): **−2,5 $**. Caso migliore (da 60 $ in su): −2,5 + 10 = **+7,5 $** (750 $ per contratto). Pareggio a 52,5 $. R/R = 7,5 ÷ 2,5 = **3 : 1** |
| 2 | Perché la call venduta nello spread non è pericolosa come quella scoperta? | "Dal negozio" (la TV la prendo con la mia prenotazione) | ✅ Giusto: la call comprata a 100 ti dà sempre la TV/azione a 100, qualunque sia il prezzo. La consegni all'amico a 110 → la perdita è coperta, il rischio resta limitato al costo iniziale |
| 3 | Visa: zona economica 420 $, linea alta del canale 450 $. Quali strike? | ⏳ (per domani) | |

## 🏋️ Allenamento extra (da fare il 18 dic 2026)
Schema da usare sempre: **1) saldo di oggi** (pago − incasso) · **2) caso peggiore** · **3) caso migliore** (distanza tra gli strike − saldo di oggi). Un contratto = × 100.

**Call semplice**
1. Compri una call strike **80**, premio **3 $**. A scadenza l'azione vale **78 $**, **83 $**, **90 $**: quanto guadagni o perdi per azione nei tre casi?

**Spread rialzista**
2. Compri call **80** (paghi **3 $**) e vendi call **90** (incassi **1 $**). Saldo di oggi? Perdita massima e guadagno massimo, per azione e per contratto? A che prezzo vai in pareggio?
3. Stesso spread: a scadenza l'azione vale **75 $**, **85 $**, **95 $**. Totale nei tre casi?
4. R/R dello spread della domanda 2: rispetta il nostro minimo di 2 : 1?
5. Due spread sulla stessa azione: **A)** 100/110 costa **4 $** · **B)** 100/105 costa **1,5 $**. Calcola guadagno massimo e R/R di tutti e due. Quale sceglieresti?
6. Il tuo rischio massimo per operazione è **300 $**. Uno spread costa **2,5 $**: quanti contratti puoi comprare? E se costasse **3,5 $**?
7. Spread 100/110 che costa 3 $. L'azione arriva a **130 $**. Quanto guadagni? Perché con la nostra strategia non ci dispiace?

**Spread ribassista (put)**
8. Compri put **100** (paghi **5 $**) e vendi put **90** (incassi **2 $**). Saldo di oggi? Totale se a scadenza l'azione vale **85 $**? E se vale **105 $**?

**Vero o falso**
9. a) Nello spread posso perdere più di quanto ho speso all'inizio · b) La call venduta abbassa il costo · c) Se l'azione sale tantissimo, lo spread guadagna più della call semplice · d) Se l'azione rompe lo stop, chiudo lo spread

<details>
<summary>✅ Soluzioni (aprile solo dopo aver risposto!)</summary>

1. 78 $ → **−3 $** (la call scade a zero) · 83 $ → 3 − 3 = **0 $** (pareggio) · 90 $ → 10 − 3 = **+7 $**
2. Oggi −3 + 1 = **−2 $** · perdita massima **−2 $** (−200 $ a contratto) · guadagno massimo 10 − 2 = **+8 $** (+800 $) · pareggio **82 $**
3. 75 $ → **−2 $** · 85 $ → 5 − 2 = **+3 $** · 95 $ → 10 − 2 = **+8 $** (il massimo, oltre 90 non sale più)
4. 8 ÷ 2 = **4 : 1** ✅
5. A: 10 − 4 = +6 $, R/R 6 ÷ 4 = **1,5 : 1** ❌ · B: 5 − 1,5 = +3,5 $, R/R 3,5 ÷ 1,5 ≈ **2,3 : 1** ✅ → **B** (guadagna meno in assoluto, ma il rapporto è migliore)
6. 2,5 $ × 100 = 250 $ ≤ 300 $ → **1 contratto** · 3,5 $ × 100 = 350 $ > 300 $ → **0 contratti** (non si fa)
7. **+7 $** (il tetto: 10 − 3). Non ci dispiace perché all'obiettivo (linea alta del canale) **vendiamo comunque**
8. Oggi −5 + 2 = **−3 $** · a 85 $: la put 100 vale 15, la put 90 venduta costa 5 → +10 − 3 = **+7 $** (massimo) · a 105 $: tutte e due scadono a zero → **−3 $**
9. a) **Falso** · b) **Vero** · c) **Falso** (ha il tetto) · d) **Vero**
</details>

## Risposte all'allenamento (22 dic 2026)
| # | Tua risposta | Correzione |
|---|---|---|
| 1 | 78 $ → "perdo 2, non pago i 3 perché è sotto lo strike" · 80 $ → pareggio · 90 $ → +7 | 🟡 90 $ ✅. 78 $ ❌: i 3 $ di premio li hai **già pagati oggi**, sotto lo strike la call scade a zero → **−3 $** (non −2: la distanza 78→80 non conta). Pareggio ❌: non a 80 ma a **83 $** (strike + premio); a 80 $ sei ancora a **−3 $**. Stesso errore della TV: dimenticare il premio pagato all'inizio |
| 2 | "Non capisco, secondo me guadagno solo 7" | 🟡 7 = 10 − 3: hai tolto il premio pagato ma non hai aggiunto l'**incasso** della call venduta. Oggi −3 + 1 = **−2 $**. Massimo: 10 − 2 = **+8 $** (+800 $ a contratto). Perdita massima **−2 $** (−200 $). Pareggio **82 $** (80 + 2) |
| 3 | 75 $ → −3 · 85 $ → +3 · 95 $ → +13 · "devo considerare anche l'euro della promessa?" | 🟡 **Sì, sempre**: saldo di oggi −3 + 1 = −2. 85 $ ✅ (+5 − 2 = **+3**). 75 $ → **−2** (non −3). 95 $ → **+8**, non +13: sopra 90 l'amico esercita e ti paga 90, non 95 → incassi solo 10 (il tetto) − 2 = +8 |
| 4 | "Va bene, è 4" | ✅ 8 ÷ 2 = **4 : 1**, il doppio del nostro minimo (prima spiegato cosa vuol dire 2 : 1: per ogni 1 € rischiato almeno 2 di guadagno possibile) |
| 5 | "La B viene 3,3, conviene" | 🟡 Scelta giusta (B), conto da correggere: 3,3 = 5 ÷ 1,5 usa la **distanza** invece del guadagno massimo. Guadagno massimo = 5 − 1,5 = **3,5 $** → R/R 3,5 ÷ 1,5 ≈ **2,3 : 1** ✅ (A = 1,5 : 1 ❌) |
