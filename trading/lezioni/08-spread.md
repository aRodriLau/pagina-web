# Lezione 8 · Gli spread (solo studio)

> ⚠️ **Fase 4 del percorso**, come la Lezione 7. Si studia ora e si **simula su carta** durante la demo.
> Prerequisito: [Lezione 7 · Opzioni, le basi](07-opzioni-base.md) (call, put, strike, premio, contratto = 100 azioni).

**Obiettivo:** capire lo strumento del libro per fare opzioni spendendo meno e sapendo **dall'inizio** quanto si può perdere.

## 1. Cos'è uno spread
Si fanno **due operazioni insieme**, sulla stessa azione e con la stessa scadenza:
1. **compri** una call (il diritto di comprare a 100 $)
2. **vendi** una call più in alto (ti impegni a consegnare a 110 $)

La call venduta ti fa **incassare un premio**, che abbassa il costo. Non è "scoperta" (Lezione 7, domanda 2):
se l'azione sale molto, la call comprata copre quella venduta. **Il rischio resta limitato.**

## 2. Il disegno
![Call semplice e spread rialzista](img/opzioni-spread.svg)

Esempio (numeri didattici, per azione):
| | Prezzo |
|---|---|
| Compro call strike 100 | paga 5 $ |
| Vendo call strike 110 | incassa 2 $ |
| **Costo dello spread** | **3 $** (300 $ per contratto) |

| A scadenza l'azione vale | Call semplice | Spread 100/110 |
|---|---|---|
| 95 $ | −5 $ | **−3 $** (perdita massima) |
| 103 $ | −2 $ | **0 $** (pareggio = 100 + 3) |
| 110 $ | +5 $ | **+7 $** (guadagno massimo) |
| 125 $ | +20 $ | **+7 $** (non sale più) |

**Lo scambio:** spendi e rischi **meno**, ma il guadagno ha un **tetto**.
Qui R/R = 7 ÷ 3 ≈ **2,3 : 1**, sopra il nostro minimo di 2 : 1.

## 3. Perché si sposa con il canale rialzista
Nella nostra strategia **all'obiettivo vendiamo comunque** (Lezione 4: "obiettivo raggiunto = vendo").
Quindi il tetto dello spread **non ci toglie niente**:

| Strategia | Spread |
|---|---|
| Entrata in zona economica, dopo martello + verde | **compri** la call con strike vicino al prezzo di entrata |
| Obiettivo = linea alta del canale | **vendi** la call con strike vicino all'obiettivo |
| Durata massima 5 settimane | scadenza di **2-3 mesi** (il tempo fa perdere valore) |
| Stop sotto il minimo del martello | se l'**azione** rompe lo stop, si **chiude lo spread** |

## 4. Lo spread ribassista (con le put)
Specchio del precedente: **compri** una put strike 100 e **vendi** una put strike 90.
Guadagni se il prezzo **scende**, con perdita e guadagno massimi già noti.
La nostra strategia compra solo in tendenza rialzista, quindi per ora **non lo usiamo**: è nel libro, lo conosciamo.

## 5. La put come assicurazione (protective put)
Hai 100 azioni e compri **una put**: se il titolo crolla, la put guadagna e compensa.
È un'assicurazione: costa il premio, e se non serve lo perdi (come l'assicurazione dell'auto quando non fai incidenti).
Serve avere **100 azioni**, quindi più capitale.

## 6. Attenzioni pratiche
- **4 commissioni** invece di 2: due opzioni per aprire, due per chiudere.
- **Chiudi prima della scadenza** se la call venduta è "dentro" (azione sopra 110 $): con le opzioni americane chi ha comprato quella call può chiederti le azioni anche prima.
- **Mai vicino alla trimestrale:** stessa regola delle azioni.
- **Quanto costa davvero:** su un titolo da 50-100 $, uno spread di 2-3 mesi costa in genere **100-400 $ per contratto** (ordine di grandezza). Con il rischio dell'1% servirebbe un fondo di **10.000-40.000 €**.

## ❓ Domande di verifica
1. Compri call strike 50 (paghi 4 $) e vendi call strike 60 (incassi 1,5 $). Quanto costa lo spread? Qual è la perdita massima e quale il guadagno massimo, per azione?
2. Perché la call venduta in uno spread **non** è pericolosa come quella venduta "scoperta"?
3. Su Visa la zona economica è 420 $ e la linea alta del canale 450 $. Quali strike sceglieresti per lo spread?
