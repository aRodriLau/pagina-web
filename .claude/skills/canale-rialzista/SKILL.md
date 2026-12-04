---
name: canale-rialzista
description: Applica la strategia personale "Canale rialzista" (libro "Crea tu propia riqueza" di Alejandro Cardona + regole di rischio dell'1%) a un titolo. Usala quando l'utente manda uno screenshot di un grafico o dei prezzi e chiede se entrare, come impostare un'operazione, dove mettere stop e obiettivo, quante azioni comprare, o di controllare la checklist della strategia. Lavora in italiano, in euro, per Trade Republic.
---

# Strategia "Canale rialzista"

La strategia completa è in `trading/strategia.md`. **Leggila sempre prima di rispondere**: è la fonte delle regole
e può essere stata aggiornata. Il riassunto del libro è in `trading/appunti/libro-cardona.md`,
i pattern di candele in `trading/lezioni/06-pattern-candele.md`.

## Principi
- Le decisioni le prende l'utente. Tu applichi **le sue regole**, in modo coerente, e spieghi il perché.
- Mai contro la tendenza. Mai inventare prezzi: se un numero non si legge, chiedilo.
- Uno screenshot non mostra tutto: dichiara cosa vedi e cosa no (date, scala dei prezzi, colori delle medie).
- Medie dell'utente su uCharts: 🟡 PM20 · 🔴 PM40 · 🟢 PM100 · 🟣 PM200. Grafico giornaliero.
- L'utente è in formazione: spiega in italiano semplice, con i termini del libro (zona economica, zona cara,
  recompensa/riesgo) e collega a lezione e pattern.

## Procedura
1. **Leggi il grafico** e compila la checklist:
   - Regola 1, tendenza: massimi/minimi crescenti, prezzo sopra PM100 e PM200, canale tracciabile
   - Regola 2, zona: linea inferiore del canale e/o PM100
   - Regola 3: a) pattern rialzista, b) candela verde di conferma (obbligatoria), c) MACD, d) conferma oraria
   - Eventi: trimestrale nei prossimi 5 giorni di borsa?
2. **Chiedi i numeri mancanti**: entrata (sopra il massimo della conferma), stop (sotto il minimo del pattern),
   obiettivo (linea superiore del canale), fondo, operazioni aperte.
3. **Esegui lo script**:
   ```bash
   python3 .claude/skills/canale-rialzista/scripts/piano_operazione.py \
     --titolo MSFT --capitale 1000 --entrata 102 --stop 96 --obiettivo 118 \
     --tendenza si --zona si --pattern si --conferma si --macd si --orario no
   ```
   Opzioni: `--rischio-pct 0.5` (prime 10 operazioni reali), `--frazioni`, `--trimestrale-vicina si`,
   `--aperte N`, `--titolo-ai si --quota-ai-pct X`, `--commissione 1`.
4. **Presenta** il verdetto dello script, spiega ogni ❌ e ⚠️, e se ENTRA ricorda:
   allarmi su stop/obiettivo, annotazione nel diario con la skill `diario-trading`.
5. Se l'utente vuole entrare **contro** il verdetto, non impedirlo ma ricordagli quale regola sta violando
   e chiedigli di scriverlo nel diario.

## Fase del percorso
Controlla in `trading/PERCORSO.md` in che fase è l'utente. In fase 0-1 le operazioni sono **solo esercizi**;
in fase 2 **demo**; soldi veri solo in fase 3 (rischio 0,5% per le prime 10).
