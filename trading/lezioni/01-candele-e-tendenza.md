# Lezione 1 · Candele e tendenza

**Obiettivo:** guardare un grafico e capire in 10 secondi chi comanda: compratori o venditori.

## 1. Com'è fatta una candela
![anatomia di una candela](img/anatomia.svg)
- **Verde** (o bianca): chiude **sopra** l'apertura → hanno vinto i compratori.
- **Rossa** (o nera): chiude **sotto** l'apertura → hanno vinto i venditori.
- **Corpo lungo** = una parte ha vinto con forza. **Corpo piccolo** = indecisione.
- **Ombra lunga** = il prezzo ci è andato, ma è stato respinto.

Su grafico giornaliero 1 candela = 1 giorno; su orario = 1 ora.

### ⚠️ Il colore dipende SOLO dalla candela stessa
- Verde/rossa confronta **apertura e chiusura dello stesso giorno**, **non** il giorno prima.
- Una candela **rossa** può stare **più in alto** della verde precedente: vuol dire che quel giorno
  ha aperto in alto (gap) ed è scesa durante la giornata.
- Per sapere se il titolo è salito **rispetto a ieri** si confrontano le **chiusure** (è la % che mostra Trade Republic).
- Parole giuste: **apertura** (open) e **chiusura** (close). "Entrata" è il prezzo a cui **tu** compri.

## 2. Le candele della nostra strategia
| Candela | Disegno | Forma | Dove conta | Significato |
|---|---|---|---|---|
| **Martello** | ![martello](img/martello.svg) | corpo piccolo in alto, ombra sotto lunga almeno 2× il corpo, quasi niente ombra sopra | **dopo una discesa**, sulla parte bassa del canale | i venditori hanno spinto giù, i compratori hanno riportato su → possibile rimbalzo |
| **Impiccato** | ![impiccato](img/impiccato.svg) | **identica** al martello | **dopo una salita**, nella parte alta | i compratori iniziano a cedere → attenzione, alza lo stop |
| **Engulfing rialzista** | ![engulfing-rialzista](img/engulfing-rialzista.svg) | candela verde che copre tutto il corpo della rossa prima | dopo una discesa | i compratori hanno preso il controllo |
| **Shooting star** | ![stella-cadente](img/stella-cadente.svg) | corpo piccolo in basso, ombra lunga sopra | dopo una salita | il prezzo è stato respinto in alto → possibile discesa |

**Regola d'oro:** una candela da sola non basta. Serve la **conferma** (la candela verde dopo il martello).

## 3. La tendenza (dal libro)
*"La tendenza è mia amica e non vado mai contro di lei."*
- **Rialzista:** massimi e minimi sempre **più alti** → l'unica in cui compriamo.
- **Ribassista:** massimi e minimi sempre **più bassi** → si sta fuori.
- **Laterale:** prezzo che oscilla in orizzontale → si sta fuori (per ora).

## ✏️ Esercizio
Su uCharts, Microsoft, grafico **giornaliero**, ultimo anno:
1. Trova **3 martelli**: dopo quanti giorni il prezzo era più alto? Fai screenshot.
2. Trova **3 impiccati**: dopo il segnale il prezzo è sceso?
3. La tendenza dell'ultimo anno è rialzista, ribassista o laterale? Perché?

Mandami gli screenshot: li correggiamo insieme.

## ❓ Domande di verifica
1. Martello e impiccato hanno la stessa forma: cosa li distingue?
2. Perché non si compra subito sul martello?
3. In quale tendenza la nostra strategia compra?
