# 📅 Routine quotidiana

Poco ma **ogni giorno**: la costanza conta più delle ore.

## ☀️ Mattina, 10 minuti: cosa succede nel mondo
- [ ] Come hanno chiuso ieri **S&P 500** e **Nasdaq 100**? (verde/rosso, quanto)
- [ ] Ci sono notizie sulle aziende della watchlist? (Grok va benissimo per questo)
- [ ] Ci sono eventi oggi? Trimestrali (risultati delle aziende), dati sull'inflazione, decisioni sui tassi (Fed, BCE)
- [ ] Scrivo **una frase** nel quaderno: "oggi il mercato è ______ perché ______"

## 🌙 Sera, 15 minuti: i grafici (dopo la chiusura USA o la mattina dopo)
- [ ] **Operazioni demo aperte:** obiettivo raggiunto? Stop toccato? Devo portare lo stop a pareggio?
- [ ] **Watchlist:** per ogni titolo, in quale zona del canale è? (economica / metà / cara)
- [ ] Qualcuno è in **zona economica**? → controllo martello, candela verde, MACD (checklist in [strategia.md](strategia.md))
- [ ] Se c'è un segnale completo → preparo l'operazione demo e la scrivo nel [diario](diario-simulato.md)

## 📆 Weekend, 30-45 minuti: ripasso e studio
- [ ] Aggiorno i canali sulla watchlist
- [ ] Rileggo le operazioni della settimana: ho seguito le regole?
- [ ] Studio la lezione della settimana ([PERCORSO.md](PERCORSO.md))
- [ ] Mando a Claude screenshot e domande → aggiorniamo schede e diario

## 🗓️ Eventi da conoscere
| Evento | Quando | Perché conta |
|---|---|---|
| **Trimestrali** (earnings) | 4 volte l'anno per ogni azienda | il prezzo può saltare del 5-20% in un giorno |
| **Dati inflazione USA (CPI)** | una volta al mese | muovono tutto il mercato |
| **Riunioni Fed / BCE** | circa ogni 6 settimane | decisioni sui tassi di interesse |

**Regola:** non aprire un'operazione nuova **pochi giorni prima della trimestrale** di quell'azienda:
un salto improvviso può superare lo stop.

## Ora del mercato (ora italiana)
| Borsa | Apertura | Chiusura |
|---|---|---|
| Milano, Amsterdam, Francoforte | 09:00 | 17:30 |
| New York (Nasdaq, NYSE) | 15:30 | 22:00 |

Trade Republic permette di comprare anche fuori da questi orari, ma con prezzi meno precisi.
Meglio operare **durante** l'orario della borsa principale del titolo.

---

## 🔎 Come controllare un prezzo (es. il minimo del martello)
**Leggere il prezzo di una candela (uCharts):** tocca o passa sopra la candela → in alto compaiono
**O** (apertura), **H** (massimo), **L** (minimo), **C** (chiusura). Il minimo del martello è la **L**.

**Il prezzo di adesso:** l'etichetta colorata sulla **scala dei prezzi a destra** del grafico
(oppure la pagina del titolo su Trade Republic).

**Il controllo ogni sera:** la **L** (minimo) della candela di oggi è sotto la **L** del martello?
- No → il segnale è ancora valido, si aspetta la conferma.
- Sì → segnale **annullato**, si cancella l'ordine.

**Non stare a guardare tutto il giorno:** metti un **allarme di prezzo** poco sotto il minimo del martello
(su Trade Republic: pagina del titolo → icona della campanella / avviso di prezzo; su uCharts se disponibile).
Ti arriva una notifica solo se il prezzo ci scende.
