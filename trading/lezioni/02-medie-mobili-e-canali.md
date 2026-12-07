# Lezione 2 · Medie mobili e canali

**Obiettivo:** capire dove il prezzo è "economico" e dove è "caro".

## 1. La media mobile

**Stessa cosa, nomi diversi:**
| Spagnolo (libro) | Italiano | Inglese (uCharts) |
|---|---|---|
| PM 20 · Promedio Móvil de 20 | MM 20 · Media Mobile a 20 | MA 20 · Moving Average 20 (o SMA 20) |

Il numero = **quanti giorni** (sul grafico giornaliero) entrano nella media.

**Esempio a mano (PM 5, cioè 5 giorni):** chiusure 10, 11, 12, 11, 13 → (10+11+12+11+13) ÷ 5 = **11,4**.
Domani entra il nuovo giorno ed esce il più vecchio, e la media si ricalcola: per questo "si muove".
È la **media dei prezzi di chiusura** degli ultimi N giorni, ricalcolata ogni giorno.
Sul grafico è una linea morbida che "segue" il prezzo.
- **MA 20 e 40:** veloci, seguono il breve periodo.
- **MA 100:** per il libro è il **supporto più preciso** sul giornaliero.
- **MA 200:** il lungo periodo. Prezzo sotto la 200 = per noi **niente acquisti**.

**Medie in ordine o rovesciate:**

![Medie in ordine e medie rovesciate](img/medie-ordine.svg)

*Medie in ordine = forza, si cercano acquisti quando il prezzo torna verso le medie. Medie rovesciate = debolezza, niente acquisti. Se il prezzo è molto lontano sopra le medie non si vende: si aspetta che torni verso di loro.*

> ⚠️ **Medie in ordine NON vuol dire "compro subito" né "so che salirà".** È il **semaforo verde**: dice che *finora* il titolo è salito e che *posso cercare* un acquisto. Per comprare servono anche: zona economica, pattern rialzista, candela verde di conferma, stop e rapporto rischio/rendimento ≥ 2:1 (vedi [strategia](../strategia.md)).

**Cosa guardare:**
- Prezzo **sopra** tutte le medie, medie in ordine 20 > 40 > 100 > 200 e inclinate in su = tendenza rialzista sana.
- Quando il prezzo scende **verso** una media e rimbalza, quella media fa da **supporto**.

![Prezzo che rimbalza sulla media mobile](img/medie-supporto.svg)

*La media fa da "pavimento": il prezzo scende, la tocca e riparte. Ogni rimbalzo è un'occasione nella zona economica.*

**I tuoi colori su uCharts:** 🟡 PM 20 · 🔴 PM 40 · 🟢 PM 100 · 🟣 PM 200.

## 2. Il canale rialzista
1. Trova almeno **2 minimi crescenti** e uniscili con una linea → **linea inferiore** (supporto).
2. Traccia una **parallela** che tocchi i massimi → **linea superiore** (resistenza).
3. Più volte il prezzo tocca le linee e rimbalza, più il canale è affidabile.

![Canale rialzista con zona economica e zona cara](img/canale.svg)

| Zona | Dove | Cosa si fa |
|---|---|---|
| **Zona economica** | vicino alla linea inferiore (meglio se c'è anche la MA 100) | si cerca l'acquisto |
| **Metà canale** | in mezzo | si aspetta |
| **Zona cara** | vicino alla linea superiore | si vende (obiettivo) |

> 💡 **La zona economica NON si misura rispetto al prezzo di ieri** o a quello di qualche giorno fa, ma rispetto al **canale**.
> Esempio: linea inferiore a 400 €, linea superiore a 440 € → zona economica ≈ 400–410 € (il quarto più basso), zona cara ≈ 430–440 €.
> Se ieri era a 438 € e oggi a 434 €, il prezzo è sceso **ma è ancora in zona cara**.

**Il canale si rompe** quando il prezzo chiude nettamente sotto la linea inferiore **e** sotto la MA 100:
la tendenza può essere cambiata → si esce.

![Falsa rottura e rottura vera del canale](img/canale-rotto.svg)

- Conta la **chiusura** della candela, non l'ombra: un'ombra che buca la linea e poi il prezzo chiude sopra è una **falsa rottura**.
- **Nettamente** = non di pochi centesimi: corpo della candela tutto sotto, meglio se per 2-3 giorni di fila.
- Se il prezzo arriva fino al tuo **stop**, sei già fuori comunque: lo stop è la rete di sicurezza.

## 3. Ogni azienda ha il suo carattere
Il libro ha osservato che l'**SPY** rispetta la MA 100. Non è detto che valga per tutti:
un titolo più nervoso (Nvidia) può rimbalzare sulla 40, uno più lento (Microsoft) sulla 100 o sulla 200.
**Lo scopriamo guardando il passato di ogni grafico.**

## ✏️ Esercizio
Microsoft, giornaliero, ultimi 1-2 anni, medie 20/40/100/200:
1. Traccia il canale (linea inferiore + parallela superiore). Quante volte è stato toccato?
2. Su quale media il prezzo è rimbalzato più spesso?
3. Oggi il prezzo è in zona economica, a metà o in zona cara?

## ❓ Domande di verifica
1. Cosa significa che le medie sono "in ordine"?
2. Perché è meglio comprare quando linea del canale e MA 100 coincidono?
3. Quando consideri rotto un canale?
