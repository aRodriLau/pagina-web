# Lezione 7 · Le opzioni: le basi (solo studio)

> ⚠️ **Fase 4 del percorso.** Si studia ora, si usa **dopo** demo (≥ 10 operazioni) e prime operazioni reali.
> Le opzioni possono far perdere **tutto** il capitale investito in poche settimane.

**Obiettivo:** capire cosa sono call e put, quanto si può perdere, e perché per ora non si usano.

## 1. Cos'è un'opzione
Un **contratto** che ti dà il **diritto** (non l'obbligo) di comprare o vendere un'azione
a un **prezzo fisso** (strike) **entro una data** (scadenza). Per avere questo diritto paghi un **premio**.

| Parola | Significato | Esempio |
|---|---|---|
| **Call** | diritto di **comprare** → guadagni se il prezzo **sale** | |
| **Put** | diritto di **vendere** → guadagni se il prezzo **scende** | |
| **Strike** | il prezzo fisso del contratto | 100 $ |
| **Scadenza** | fino a quando vale | 3 mesi |
| **Premio** | quanto paghi l'opzione | 5 $ per azione |
| **Contratto** | 1 opzione USA = **100 azioni** | premio 5 $ × 100 = **500 $** |

**Esempio di casa:** la **call** è come la **caparra** su una casa: paghi poco oggi per bloccare il prezzo;
se la casa vale di più, ci guadagni; se vale meno, perdi solo la caparra.
La **put** è come un'**assicurazione**: paghi un premio, e se il valore crolla sei coperto.

## 2. Il disegno del guadagno (a scadenza)
![Comprare call e put](img/opzioni-payoff.svg)

- Chi **compra** un'opzione può perdere **al massimo il premio**.
- Ma lo perde **spesso**: se a scadenza il prezzo non ha superato lo strike, l'opzione vale **zero**.

## 3. La leva (perché piace e perché è pericolosa)
Azione a 100 $. Sale a 110 $ (+10%).
| | Investi | Valore finale | Risultato |
|---|---|---|---|
| Compri 5 azioni | 500 $ | 550 $ | **+10%** |
| Compri 1 call strike 100 (premio 5 $) | 500 $ | 10 $ × 100 = 1.000 $ | **+100%** |

Ma se l'azione **resta a 100 $**: le azioni valgono ancora 500 $ (0%), la call vale **0 $ (−100%)**.

## 4. Il tempo gioca contro chi compra
Ogni giorno che passa, l'opzione perde un po' di valore (**theta**, "decadimento temporale"),
anche se il prezzo dell'azione non si muove. Non basta avere ragione: bisogna avere ragione **in fretta**.

## 5. E lo stop sulle opzioni?
| Chi | Perdita massima | Stop |
|---|---|---|
| **Compra** call/put | il **premio** pagato | il premio è già lo "stop". Regola pratica: si vende se l'opzione perde il **50%** del premio, oppure se il **titolo** rompe lo stop del grafico |
| **Vende** call/put "scoperta" | **illimitata** (call) o enorme (put) | ⛔ per noi **mai** |

**Regola del rischio:** il premio **intero** conta come rischio → con fondo 1.000 € e rischio 1% = 10 €
di premio massimo. Un solo contratto su MSFT costa centinaia/migliaia di $ → **oggi è fuori portata**.

## 6. Dove si comprano
- **Trade Republic non vende opzioni di borsa** "vere". Offre **derivati di banche** (warrant, turbo/knock-out):
  simili ma **diversi** (emittente, spread, knock-out che azzera tutto). Da studiare a parte prima di toccarli.
- Opzioni vere: broker come Interactive Brokers, Fineco, Directa (verificare costi e requisiti).

## 7. Le due strategie "sensate" che vedremo più avanti
| Strategia | Cosa fai | A cosa serve |
|---|---|---|
| **Covered call** | hai 100 azioni e **vendi** una call | incassi un premio extra, rinunci ai guadagni sopra lo strike |
| **Protective put** | hai 100 azioni e **compri** una put | assicurazione contro un crollo |

Entrambe richiedono **100 azioni** del titolo → servono più capitali e più esperienza.
Lo strumento per simularle: la skill `options-strategy-advisor`.

## ❓ Domande di verifica
1. Compri una call strike 100 $, premio 5 $. A scadenza l'azione vale 98 $. Quanto perdi (per azione)?
2. Perché chi **vende** una call senza avere le azioni rischia moltissimo?
3. Perché con un fondo di 1.000 € e rischio 1% le opzioni oggi non sono adatte?
