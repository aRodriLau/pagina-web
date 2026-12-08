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

## Domanda 3 · Perché il caso di fine novembre è andato male?
- **Risposta:** "perché si avvicina alla PM 200".
- **Correzione:** 🟡 È una **conseguenza**: lo vedi solo dopo. I segnali che c'erano **prima** di entrare:
  1. **Massimi decrescenti** da inizio novembre (picco ≈ 3 nov, poi massimi sempre più bassi) → mini tendenza ribassista.
  2. Il prezzo aveva già **rotto la 🟡 PM 20 e la 🔴 PM 40** prima di arrivare sulla 🟢 PM 100.
  3. La 🟡 stava **girando verso il basso** verso la 🔴 → medie non più in ordine.
- **Regola imparata:** se arriva alla zona economica con massimi decrescenti e medie veloci rotte, il rimbalzo è debole. Si aspetta che rompa la **linea ribassista** (anche sul grafico orario) prima di entrare.
- **E se fossi entrato?** Lo stop sotto il minimo del martello ti avrebbe fatto uscire a inizio dicembre con una perdita piccola (1%). Per questo lo stop è obbligatorio.

## Domande di verifica
| # | Domanda | Tua risposta | Correzione |
|---|---|---|---|
| 1 | Qual è l'unico segnale obbligatorio dopo il martello? | Una vela verde per avere un segnale forte di compra | ✅ Giusto: la **candela verde di conferma** il giorno dopo. Meglio se chiude **sopra il corpo del martello**. È obbligatoria ma non basta da sola: servono anche zona economica, tendenza e almeno una conferma extra (MACD o grafico orario). |
| 2 | Cos'è una linea ribassista oraria e perché aiuta? | La linea che unisce i massimi, ci fa da tetto | 🟡 Giusta la prima metà. Manca il **perché aiuta**: quando il prezzo **rompe il tetto verso l'alto**, la discesa è finita → è il momento preciso per entrare. Si usa il grafico **a 1 ora** perché mostra la rottura **prima** del giornaliero (per il libro è il "dato più esatto"). |
| 3 | Il MACD incrocia verso l'alto ma il prezzo è sotto la PM 200: compri? | No: i compratori provano a prendere il controllo ma siamo ancora sotto, non è momento né di comprare né di vendere, bisogna aspettare | ✅ Giusto. Sotto la PM 200 la tendenza grande è ribassista → **niente acquisti**. Il MACD è solo una **conferma**: non può mai sostituire la regola principale. Si aspetta che il prezzo torni sopra la PM 200 e che le medie si rimettano in ordine. |

**Domande di verifica: 3/3 ✅** (la 2 con un'aggiunta)

## Caso B · settembre 2026, visto da vicino (screenshot 10 ago – 21 set)
- **Tua analisi:** vincente perché le medie si sono rimesse in ordine, poi ha superato la PM 20 con una candela verde.
- **Correzione:** ✅ Giusto. Dettagli:
  - verso **metà settembre** la 🟢 PM 100 passa **sopra** la 🟣 PM 200 → ordine completo 🟡 > 🔴 > 🟢 > 🟣;
  - da fine agosto il prezzo va **di lato appoggiato alla 🟡 PM 20**: candele piccole, nessuna discesa forte (diverso da novembre);
  - **≈ 14 set**: candela verde grande che chiude sopra la gialla; **≈ 16 set**: candela con ombra lunga sotto (simile a martello); **≈ 21 set**: verde che richiude sopra la gialla → possibile ingresso.
  - Onestà: non è un martello + verde "da libro" perfetto, è più un **rimbalzo sulla PM 20** in un trend sano. Va bene lo stesso come esempio, ma lo segniamo così.
- **Manca ancora:** il MACD in quei giorni (aggiungere l'indicatore).

## Linea ribassista di novembre (screenshot 9 nov – 7 dic 2026)
- **Tuo lavoro:** linea superiore sui massimi + parallela sotto → **canale ribassista**. Dubbio: "trovo solo il massimo del 19, non un altro".
- **Correzione:** ✅ La linea è giusta. I due massimi sono già toccati: **≈ 10 novembre** e **≈ 19 novembre** (il picco del 3 nov è fuori dallo schermo, a sinistra). I massimi successivi (≈ 23 e 30 nov) restano **sotto** la linea → altri massimi decrescenti.
- **Cosa mostra:** dopo il tocco della 🟢 PM 100 (24-25 nov) il prezzo **non ha mai rotto il tetto** → secondo la entrada perfecta non si entrava. Conferma perché il caso C è andato male.
- **Bonus domanda 4:** la 🟡 PM 20 passa sotto la 🔴 PM 40 intorno al **19-20 novembre**; oggi sta per passare sotto la 🟢 PM 100.
- **Oggi (7 dic):** il prezzo è sul **pavimento del canale ribassista** e appena sopra la 🟣 PM 200. Da guardare: tiene la PM 200 o la rompe? Per entrare servirebbe prima la rottura del tetto.

## Confusione da chiarire: MACD ≠ incrocio PM 100 / PM 200
- **Tua idea:** "il MACD è l'incrocio di PM 200 e PM 100; il 13-14 set si mettono in ordine, prima la PM 100 era sotto = segnale che potrebbe scendere".
- **Correzione:**
  - ✅ L'osservazione sulle medie è giusta: verso il 14 set la 🟢 PM 100 passa sopra la 🟣 PM 200 → ordine completo. Prima, con la 100 sotto la 200, la tendenza era meno solida.
  - ❌ Ma quello è un **incrocio di medie mobili sul grafico del prezzo**, non il MACD.
  - Il **MACD è un indicatore a parte**: si aggiunge dal menu indicatori e compare in un **riquadro separato sotto il grafico**, con una linea blu, una arancione e delle barrette. Negli screenshot finora **non c'è ancora**.

## 8 dic 2026 · MSFT rimbalza sulla PM 200 (screenshot schermata intera)
- Prezzo **472 $** (+2,95% in giornata, candela **non ancora chiusa**). Minimo del 4 dic ≈ **449 $**, proprio sulla 🟣 PM 200 (≈ 447 $).
- Checklist strategia, oggi:
  - 🟣 sopra PM 200: ✅ (ha tenuto)
  - medie in ordine: ❌ (🟡 sotto 🔴, 🟡 ≈ 🟢)
  - zona economica: 🟡 sul pavimento del canale ribassista + PM 200, ma non dentro un canale rialzista
  - candela verde di conferma: ⏳ si giudica **alla chiusura**
  - tetto (linea ribassista) rotto: ❌ (tetto ≈ 485 $, PM 100 ≈ 497 $)
- **Decisione: aspettare.** Primo segnale serio = chiusura sopra il tetto (~485 $), poi sopra la PM 100 (~497 $).
- MACD: ancora da aggiungere (nessun pulsante "Indicatori" visibile nella barra destra; provare l'ingranaggio accanto a "MA 200").

## EMA 12 / EMA 26 su uCharts (al posto del MACD) · metà ott – 8 dic 2026
- Colori: 🟠 EMA 12 (veloce) · 🩷 EMA 26 (lenta).
- **Ottobre – inizio novembre:** 🟠 sopra 🩷 → "MACD sopra lo zero", spinta rialzista.
- **≈ 19-20 novembre:** 🟠 passa **sotto** 🩷 (stesso giorno della grande candela rossa) → "MACD sotto lo zero".
- **Caso C (24-25 nov, tocco PM 100):** 🟠 sotto 🩷 e in discesa → **nessuna conferma** → altro motivo per cui era da evitare. ✅ conferma l'analisi.
- **Oggi 8 dic:** 🟠 ancora molto sotto 🩷, sta appena smettendo di scendere → nessuna conferma. Serviranno diversi giorni di salita per un incrocio verso l'alto.
- Settembre (caso B) non è nello screenshot: da verificare scorrendo a sinistra.
