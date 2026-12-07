# Esercizi · Lezione 3 (entrada perfecta)

Lezione: [03-entrada-perfecta.md](../lezioni/03-entrada-perfecta.md)

## Come si fa (backtest "a occhio")
Si guarda il **passato** del grafico, come se fosse oggi, coprendo con la mano quello che viene dopo.
1. uCharts → titolo → grafico **giornaliero**, ultimi 2 anni, medie 20/40/100/200.
2. Aggiungi l'indicatore **MACD (12, 26, 9)**: compare in un riquadro sotto il grafico.
3. Scorri il grafico **verso sinistra** e cerca i momenti in cui il prezzo è sceso alla **zona economica** (linea bassa del canale o 🟢 PM 100) **sopra la 🟣 PM 200**.
4. Lì cerca un **martello**, seguito il giorno dopo da una **candela verde**: quello è il "giorno d'ingresso". Annota la data.
5. Guarda **sotto**, nel MACD, nello stesso giorno: le due linee si incrociano verso l'alto?
6. Ora segui il prezzo **verso destra** e conta le candele (= giorni di borsa):
   - arriva alla **linea alta** del canale? → ✅ vincente
   - scende **sotto il minimo del martello** (lo stop)? → ❌ perdente
   - dopo 5 settimane (≈ 25 candele) non è successo nessuno dei due? → ⏱️ uscita a tempo

## Tabella
| Titolo | Data martello | Data candela verde | MACD conferma? | Esito (✅ alto canale / ❌ stop / ⏱️ tempo) | Giorni | Perché è andata così |
|---|---|---|---|---|---|---|
| MSFT | metà settembre 2026 (da confermare col dito) | | da guardare | ✅ probabile: sale fino a metà ottobre | ≈ 15-20 | Rimbalzo sulla 🟡 PM 20, medie in ordine, sopra PM 200 |
| MSFT | fine novembre 2026 (tocco PM 100) | | da guardare | ❌ rompe sotto la PM 100 a inizio dicembre | pochi | Da capire: medie che si stavano girando? massimi decrescenti da novembre? |
| MSFT | fine giugno 2026 (minimo) | — | — | 🚫 non valida | — | Prezzo **sotto la PM 200** → la strategia non compra |

Obiettivo: almeno 2 situazioni per titolo della [watchlist](../watchlist.md), almeno 1 finita male.
