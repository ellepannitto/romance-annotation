# `parataxis:insert` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)

## UD General Definition

*Language-specific subtype of universal relation **`parataxis`** (parataxis) — not defined as a separate universal page in UD General ([`parataxis` in UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)).*

> The parataxis relation (from Greek for "place side by side") is a
> relation between a word (often the main predicate of a sentence) and other
> elements, such as a sentential parenthetical or a clause after a “:” or
> a “;”, placed side by side without any explicit
> coordination, subordination, or argument relation with the head word. Parataxis is a discourse-like equivalent of coordination, and so usually obeys an iconic ordering. Hence it is normal for the first part of a sentence to be the head and the second part to be the parataxis dependent, regardless of the headedness properties of the language.  But things do get more complicated, such as cases of parentheticals, which appear medially.

**Documented in 2/14 curated varieties**: [`fr`](/languages/fr/dep/parataxis-insert), [`it`](/languages/it/dep/parataxis-insert)

No dedicated `dep/parataxis-insert.md` page in: `ca`, `es`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | parataxis insert | 132 | 2 | [`fr/dep/parataxis-insert`](/languages/fr/dep/parataxis-insert) |
| **Italian** | `it` | Tier 1 | paratactic insert | 387 | 3 | [`it/dep/parataxis-insert`](/languages/it/dep/parataxis-insert) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/parataxis-insert.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/parataxis-insert.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 126 words</summary>

*Shortdef: parataxis insert* · [Open original page](/languages/fr/dep/parataxis-insert)

This relation is used only in **UD_French-Spoken**: the `parataxis:insert` relation is used for parenthetical clauses which could not be considered as independent sentences, since they are not saturated.
In French such clauses can usually be found in formal writings (news, tales etc.). They are also typically caracterized by an inversion of the subject.

N.B.: When the parenthetical clause is saturated, the [`parataxis:parenth`](https://universaldependencies.org/languages/fr/dep/parataxis-parenth) relation is more appropriate.

```sdparse
Demain, déclara gravement Mathilde, il faudra partir dès l'aube. \n Tommorow, Mathilde declared gravely, we must leave at dawn.
parataxis:insert(faudra, déclara)
```

```sdparse
vraiment dit Job la vie de l'homme sur Terre est une corvée \n truely, said Job, man's life on earth is nothing more than pressed service
parataxis:insert(corvée, dit)
```

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 378 words</summary>

*Shortdef: paratactic insert* · [Open original page](/languages/it/dep/parataxis-insert)

The specialization is used in the PoSTWITA, a tweet corpus, for parenthetical clauses that cannot be considered independent from the governing predicate

```sdparse
Monti è sempre più forte temo
parataxis:insert(forte, temo)
```

In KIParlaForest it is also used for a short reporting clause that is inserted into, or added after, the clause whose content it reports or comments on. The inserted clause consists of a verb of saying or knowing (*dicono* "they say", *sai* "you know"); it is not an argument of the verb and does not introduce the content, so it is not [`ccomp`](https://universaldependencies.org/languages/it/dep/ccomp) or [ccomp:reported](ccomp-reported). The inserted verb is attached to the head of the clause it refers to.

```conllu
**text = non lo so sai**
1	non	non	ADV	_	_	3	advmod	_	_
2	lo	lo	PRON	_	_	3	obj	_	_
3	so	sapere	VERB	_	_	0	root	_	_
4	sai	sapere	VERB	_	_	3	parataxis:insert	_	_
```

In the following example the first *dicono* is the root and governs the reported content; the second one, at the end, repeats the reporting after the long reported stretch and is attached to *piange*.

```conllu
**text = che poi dicono che quando viene giù piange perché non vuol lasciare dicono**
1	che	che	SCONJ	_	_	3	mark	_	_
2	poi	poi	ADV	_	_	3	advmod	_	_
3	dicono	dire	VERB	_	_	0	root	_	_
4	che	che	SCONJ	_	_	6	mark	_	_
5	quando	quando	SCONJ	_	_	6	mark	_	_
6	viene	venire	VERB	_	_	3	ccomp	_	_
7	giù	giù	ADV	_	_	6	advmod	_	_
8	piange	piangere	VERB	_	_	3	xcomp	_	_
9	perché	perché	SCONJ	_	_	12	mark	_	_
10	non	non	ADV	_	_	12	advmod	_	_
11	vuol	volere	AUX	_	_	12	aux	_	_
12	lasciare	lasciare	VERB	_	_	8	advcl	_	_
13	dicono	dire	VERB	_	_	8	parataxis:insert	_	_
```

It differs from [parataxis:parenth](parataxis-parenth), which marks a parenthetical clause with content of its own (*così come descritto sul programma*), and from [parataxis:restart](parataxis-restart), where the speaker abandons a construction and restarts it.

</details>

</details>
