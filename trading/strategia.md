# La mia strategia: "Canale rialzista" (v2, dal libro di Cardona)

**Idea in una frase (dal libro):** *"la tendenza è mia amica e non vado mai contro di lei"*.
Compro solo azioni o ETF in **tendenza al rialzo**, nella **zona economica** (parte bassa del canale),
e vendo nella **zona cara** (parte alta del canale). Rischio e guadagno li misuro **prima** di entrare.

- **Grafico:** **giornaliero** (1 candela = 1 giorno), come nel libro. Uno sguardo veloce la sera, 10 minuti.
- **Medie mobili (dal libro):** **20, 40, 100 e 200** giorni.
- **Rischio:** 1% del fondo trading per operazione (0,5% nelle prime 10 operazioni vere).
- Riassunto del libro: [appunti/libro-cardona.md](appunti/libro-cardona.md)

> Una strategia sola, sempre uguale. Si cambia solo dopo almeno 20 operazioni annotate nel diario.

---

## Le 5 regole

### 1. FILTRO: la tendenza deve essere al rialzo (le 5 chiavi del libro)
Altrimenti **non si guarda nemmeno il resto**:
- [ ] I prezzi nel tempo vanno in **ordine crescente** (massimi e minimi sempre più alti)
- [ ] Il prezzo è **sopra le medie mobili 20, 40, 100 e 200** (almeno sopra 100 e 200)
- [ ] Si vede un **canale rialzista**: posso tracciare una linea sotto i minimi e una parallela sopra i massimi

### 2. SETUP: il prezzo è nella "zona economica"
- Il prezzo scende fino alla **linea inferiore del canale** (le frecce verdi del Grafico 20 del libro).
- Meglio ancora se lì vicino c'è anche una **media mobile** (20 o 40): due supporti insieme.

### 3. SEGNALE: il prezzo rimbalza sulla linea
Aspetto un segno che i compratori sono tornati, per esempio:
- **Martello** sulla linea inferiore, oppure
- **Engulfing rialzista**, oppure
- una candela verde che chiude chiaramente sopra la candela precedente.

*(Da completare con il capitolo "Entrada perfecta" del libro.)*

### 4. ENTRATA E RISCHIO: misuro prima di comprare
- **Entrata:** poco sopra il massimo della candela segnale.
- **Stop loss:** poco sotto la linea inferiore del canale / il minimo della candela segnale.
- **Obiettivo:** la **linea superiore del canale** (la "zona cara").
- **Rapporto recompensa/riesgo** = (obiettivo − entrata) ÷ (entrata − stop).
  - Il libro mostra un esempio a **6,5 : 1**.
  - La mia regola minima: **almeno 2 : 1**, altrimenti **non entro**.

### 5. USCITA: disciplina (dal libro)
| | Cosa faccio |
|---|---|
| **Arriva all'obiettivo** (parte alta del canale) | **Vendo.** *"L'investitore disciplinato vende quando ha raggiunto l'obiettivo"* |
| **Tocca lo stop** | **Vendo, senza discutere.** *"Meglio perdere una parte che perdere tutto"* |
| **Arriva a metà strada** verso l'obiettivo | sposto lo stop al **prezzo di entrata** (da lì non posso più perdere) |
| **Il canale si rompe** (chiusura netta sotto la linea inferiore e sotto la media 100) | esco: la tendenza è cambiata |

---

## L'esempio del libro, adattato al tuo fondo

Il libro: SPY (ETF sull'S&P 500) a luglio 2013, entrata **157 $**, stop **155 $** (rischio 2 $),
obiettivo **170 $** (recompensa 13 $) → **6,5 : 1**. Compra **1.000** quote (157.000 $!) e guadagna 13.000 $.

Lo stesso trade con **il tuo** fondo da 1.000 € e rischio 1% (10 €):

| Passo | Valore |
|---|---|
| Rischio per quota | 157 − 155 = **2** |
| Quote (position-sizer: 10 ÷ 2) | **5 quote** → circa **785** investiti |
| Se scatta lo stop | perdi circa **10** (+ 2 € di commissioni) |
| Se arriva a 170 | guadagni circa **65** (5 × 13) → **+6,5% del fondo** |

Stessa strategia, stesso rapporto 6,5 : 1, ma **con un rischio che puoi sostenere**.

> ⚠️ **SPY non si compra su Trade Republic** (le regole UE vietano gli ETF americani ai piccoli investitori).
> L'equivalente è un **ETF S&P 500 UCITS** (es. iShares Core S&P 500 o Vanguard S&P 500).

---

## Cosa NON fare (errori tipici dei principianti)
- ❌ Andare **contro la tendenza**: comprare un titolo **sotto la media a 200** perché "è sceso tanto, è un affare".
- ❌ Comprare a metà canale o vicino alla parte alta (zona cara): il rapporto recompensa/riesgo è troppo basso.
- ❌ Entrare sul martello **senza aspettare la conferma**.
- ❌ **Spostare lo stop più in basso** quando il prezzo ci si avvicina.
- ❌ Comprare di più di un titolo che sta perdendo per "mediare".
- ❌ Aprire più di **3 operazioni** insieme o mettere più del **30%** in titoli AI.
- ⚠️ **Impiccato (hanging man)** dopo un forte rialzo su un titolo che hai già: non vendere subito,
  ma **alza lo stop** sotto il minimo di quella candela.

---

## La routine
**Ogni sera (10 minuti):** controllo le operazioni aperte (obiettivo, stop, pareggio).

**Nel weekend (30 minuti):**
1. **Watchlist:** per ogni titolo controllo la regola 1 (tendenza). Chi non la passa → salto.
2. **Chi passa:** traccio o aggiorno il canale. Il prezzo è vicino alla linea inferiore?
3. **Se sì:** preparo entrata, stop, obiettivo, rapporto R/R e quote con `position-sizer`.
5. **Diario:** annoto tutto **prima** di sapere come va a finire.

---

## Il piano in 3 fasi (+ fase 0)

### Fase 0: Il libro · ⏳ quasi finita
- [x] Finisco di leggere *Crea tu propia riqueza* (Alejandro Cardona) ✅
- [x] Mando a Claude il capitolo sulla tendenza ✅
- [x] Claude adatta la strategia al libro (v2 "Canale rialzista") ✅
- [ ] Mando il capitolo **"Entrada perfecta"**, la parte sul **Money Management in Options** e gli appunti del corso
- [ ] Inizio a versare nel fondo trading

### Fase 1: Imparare a leggere (settimane 1-4) · nessuna operazione
- [ ] Imposto uCharts: candele, **giornaliero**, medie **20/40/100/200**, volume, strumento linee per i canali
- [ ] Analizzo con Claude i grafici delle 5 aziende della watchlist e compilo le schede
- [ ] Trovo nel passato di ogni grafico **almeno 2 esempi** di canale rialzista con rimbalzo sulla linea inferiore (vinti o persi)

### Fase 2: Demo con dati reali (settimane 5-16) · soldi finti
- [ ] Applico la strategia con il simulatore di uCharts, capitale finto 1.000 €
- [ ] Ogni weekend mando a Claude **screenshot dei grafici reali e i dati** (prezzi, ordini, risultati)
- [ ] Insieme decidiamo entrate, stop e uscite come se fosse vero, e aggiorniamo il diario
- [ ] Almeno **10 operazioni** nel diario simulato
- [ ] Rispetto lo stop in **tutte**
- [ ] Calcolo: percentuale di vincite e guadagno medio / perdita media

**Passo alla fase 3 solo se:** ho rispettato le regole sempre e il risultato totale non è negativo.

### Fase 3: Soldi veri (dalla settimana 17) · fondo da 1.000 €
- [ ] Prime **10 operazioni con rischio 0,5%** (5 €)
- [ ] Poi passo all'**1%** se il diario va bene
- [ ] Ogni 10 operazioni: revisione con Claude del diario

### Più avanti: le opzioni (call/put)
Solo dopo **almeno 6 mesi** di fase 3 con risultati positivi.
Si inizia con strategie a rischio limitato (es. **protective put** per proteggere un'azione che hai già),
mai con knock-out.

---

## Checklist rapida (da tenere aperta mentre guardi il grafico)

```
TITOLO: __________   DATA: __________
[ ] 1. Tendenza al rialzo: massimi e minimi crescenti
[ ] 2. Prezzo sopra MA 20 / 40 / 100 / 200 (almeno 100 e 200)
[ ] 3. Canale rialzista tracciato (linea sotto + linea sopra)
[ ] 4. Prezzo vicino alla linea INFERIORE (zona economica)
[ ] 5. Segnale di rimbalzo (martello / engulfing / chiusura forte)
       Entrata:                                  ______
       Stop (sotto la linea inferiore):          ______
       Obiettivo (linea superiore):              ______
       Recompensa / riesgo  (min. 2 : 1):        ______
       Quote (position-sizer, rischio 1%):       ______
[ ] Operazioni aperte < 3 e AI < 30% del fondo
```
