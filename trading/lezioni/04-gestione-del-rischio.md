# Lezione 4 · Gestione del rischio (la più importante)

**Obiettivo:** sopravvivere alle perdite. Chi resta nel mercato abbastanza a lungo, impara e vince.

## 1. Le leggi del libro
1. Sul conto di trading **solo soldi che sei disposto a perdere**.
2. **Mai a debito.** Mai soldi di amici o familiari.
3. Mai cifre che, se perse, ti fanno stare male.
4. **Iniziare piccolo**, crescere solo dopo risultati positivi.
5. **Disciplina:** vendi all'obiettivo, esegui sempre lo stop.

## 2. La regola dell'1%
In ogni operazione puoi perdere al massimo l'**1% del fondo** (0,5% all'inizio).
Con 1.000 € → massimo **10 €** a operazione.

**Perché?** Anche 10 perdite di fila (succede!) ti lasciano circa il 90% del fondo.
Con il 10% a operazione, 10 perdite di fila ti lasciano circa il **35%**.

| Perdita | Per tornare in pari serve |
|---|---|
| −10% | +11% |
| −25% | +33% |
| −50% | **+100%** |

## 3. Quante quote comprare
```
quote = rischio in € ÷ (entrata − stop)
```
La formula ha **due parti**: prima si fa la parentesi, poi la divisione.

| Passo | Cosa calcoli | Esempio (fondo 1.000 €, entrata 80 €, stop 76 €) |
|---|---|---|
| 1 | **Rischio in €** = fondo × 1% | 1.000 × 1% = **10 €** (quanto posso perdere in tutto) |
| 2 | **(entrata − stop)** | 80 − 76 = **4 €** (quanto perdo su 1 quota) |
| 3 | **Quote** = passo 1 ÷ passo 2 | 10 ÷ 4 = 2,5 → per difetto **2 quote** |

Altro esempio: entrata 50 €, stop 47 € → 10 ÷ 3 = 3,3 → **3 quote**.
Con le commissioni Trade Republic (1 € + 1 €) togli 2 € dal rischio prima di dividere: (10 − 2) ÷ 3 = 2,6 → **2 quote**.
Lo calcola la skill `position-sizer`: chiedi *"position-sizer: fondo 1000, entrata 50, stop 47, rischio 1%"*.

## 4. Il rapporto recompensa / riesgo (R/R)
```
R/R = (obiettivo − entrata) ÷ (entrata − stop)
```
- Minimo **2 : 1**. Il libro mostra un 6,5 : 1.
- Con R/R 2 : 1 basta **vincere 1 volta su 3** per non perdere soldi (prima delle commissioni).

## 5. Limiti del fondo
- Massimo **3 operazioni aperte** insieme.
- Massimo **30%** del fondo in titoli AI/semiconduttori (si muovono insieme).
- Se il fondo scende del **10%** → stop di un mese, si ripassa il diario.

## 6. Le emozioni
| Emozione | Errore tipico | Rimedio |
|---|---|---|
| Paura | vendere prima dello stop o non entrare | il piano è scritto prima: si segue |
| Speranza | spostare lo stop più in basso | **mai**. Lo stop si alza, non si abbassa |
| Avidità | non vendere all'obiettivo | il libro: si vende all'obiettivo |
| Rabbia dopo una perdita | "rifarsi" subito con un'operazione grande | dopo 2 perdite di fila, stop per quel giorno |

## ✏️ Esercizio
Per i 10 esempi trovati nella Lezione 3: calcola con `position-sizer` quote, rischio in € e R/R.
Quanti avevano R/R almeno 2 : 1?

## ❓ Domande di verifica
1. Fondo 1.000 €, entrata 80 €, stop 76 €, rischio 1%: quante quote?
2. Perché perdere il 50% è così grave?
3. Cosa fai se il prezzo si avvicina allo stop e "senti" che risalirà?
