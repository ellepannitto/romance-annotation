# `parataxis:parenth` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)

## UD General Definition

*Language-specific subtype of universal relation **`parataxis`** (parataxis) — not defined as a separate universal page in UD General ([`parataxis` in UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)).*

> The parataxis relation (from Greek for "place side by side") is a
> relation between a word (often the main predicate of a sentence) and other
> elements, such as a sentential parenthetical or a clause after a “:” or
> a “;”, placed side by side without any explicit
> coordination, subordination, or argument relation with the head word. Parataxis is a discourse-like equivalent of coordination, and so usually obeys an iconic ordering. Hence it is normal for the first part of a sentence to be the head and the second part to be the parataxis dependent, regardless of the headedness properties of the language.  But things do get more complicated, such as cases of parentheticals, which appear medially.

**Documented in 2/14 curated varieties**: [`fr`](/languages/fr/dep/parataxis-parenth), [`it`](/languages/it/dep/parataxis-parenth)

No dedicated `dep/parataxis-parenth.md` page in: `ca`, `es`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | parataxis parenthesical | 96 | 2 | [`fr/dep/parataxis-parenth`](/languages/fr/dep/parataxis-parenth) |
| **Italian** | `it` | Tier 1 | parenthetical | 234 | 1 | [`it/dep/parataxis-parenth`](/languages/it/dep/parataxis-parenth) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/parataxis-parenth.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/parataxis-parenth.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 90 words</summary>

*Shortdef: parataxis parenthesical* · [Open original page](/languages/fr/dep/parataxis-parenth)

Only in **UD_French-Spoken**, the `parataxis:parenth` relation is used for parenthetical clauses.
They could constitute autonomous sentences but they are inserted within another illocutary unit.

```sdparse
Les enfants ont le droit d'avoir du temps libre ( voir ci-dessous ) \n Children have a right to free time ( see below )
parataxis:parenth(ont, voir)
```

```sdparse
alors que heinze c'est quand même assez extraordinaire hein c'est le patron de la défense \n wheras Heinze it's quite extraordinary he's the boss of defense
parataxis:parenth(patron, extraordinaire)
```

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 227 words</summary>

*Shortdef: parenthetical* · [Open original page](/languages/it/dep/parataxis-parenth)

The specialization is used in KIParla, a corpus of spoken Italian, for parenthetical clauses inserted inside another clause, which comment on or qualify it and after which the main clause continues. The parenthetical is attached to the head of the clause it interrupts. It differs from [parataxis:insert](parataxis-insert), which is used for an inserted reporting clause (*dicono*, *sai*), and from [parataxis:restart](parataxis-restart), where the speaker abandons the main construction.

```conllu
**text = il colloquio consiste così come descritto sul programma nella analisi**
1	il	il	DET	_	_	2	det	_	_
2	colloquio	colloquio	NOUN	_	_	3	nsubj	_	_
3	consiste	consistere	VERB	_	_	0	root	_	_
4	così	così	ADV	_	_	6	advmod	_	_
5	come	come	SCONJ	_	_	6	mark	_	_
6	descritto	descrivere	VERB	_	_	3	parataxis:parenth	_	_
7-8	sul	_	_	_	_	_	_	_	_
7	su	su	ADP	_	_	9	case	_	_
8	il	il	DET	_	_	9	det	_	_
9	programma	programma	NOUN	_	_	6	obl	_	_
10-11	nella	_	_	_	_	_	_	_	_
10	in	in	ADP	_	_	12	case	_	_
11	la	il	DET	_	_	12	det	_	_
12	analisi	analisi	NOUN	_	_	3	obl	_	_
```

</details>

</details>
