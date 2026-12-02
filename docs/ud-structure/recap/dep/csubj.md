# `csubj` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/csubj.html)

## UD General Definition

**`csubj`** — *clausal subject* ([UD General ↗](https://universaldependencies.org/u/dep/csubj.html))

> A clausal subject is a clausal syntactic subject of a clause, i.e.,
> the subject is itself a clause. The governor of this relation might
> not always be a verb: when the verb is a copular verb, the root of the
> clause is the complement of the copular verb. The dependent is the main lexical verb or other 
> predicate of the subject clause.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/csubj), [`fr`](/languages/fr/dep/csubj), [`it`](/languages/it/dep/csubj), [`pt`](/languages/pt/dep/csubj), [`ro`](/languages/ro/dep/csubj), [`fro`](/languages/fro/dep/csubj)

No dedicated `dep/csubj.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | clausal subject | 76 | 1 | [`es/dep/csubj`](/languages/es/dep/csubj) |
| **French** | `fr` | Tier 1 | clausal subject | 98 | 2 | [`fr/dep/csubj`](/languages/fr/dep/csubj) |
| **Italian** | `it` | Tier 1 | clausal subject | 164 | 3 | [`it/dep/csubj`](/languages/it/dep/csubj) |
| **Portuguese** | `pt` | Tier 1 | clausal subject | 114 | 3 | [`pt/dep/csubj`](/languages/pt/dep/csubj) |
| **Romanian** | `ro` | Tier 1 | clausal subject | 69 | 2 | [`ro/dep/csubj`](/languages/ro/dep/csubj) |
| **Old French** | `fro` | Tier 3 | clausal subject | 199 | 1 | [`fro/dep/csubj`](/languages/fro/dep/csubj) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/csubj.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/csubj.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 71 words</summary>

*Shortdef: clausal subject* · [Open original page](/languages/es/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e., the subject is itself a clause. The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb.

```sdparse
Le gusta comer tarde . \n He\/she likes to eat late .
csubj(gusta, comer)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 92 words</summary>

*Shortdef: clausal subject* · [Open original page](/languages/fr/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e., the subject is itself a clause.
The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb.

```sdparse
Qu' il vienne m' embête . \n His coming bothers me.
csubj(embête, vienne)
```

```sdparse
créer des choses qui durent m'a paru être essentiel \n creating things that last seemed essential to me
csubj(paru, créer)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 157 words</summary>

*Shortdef: clausal subject* · [Open original page](/languages/it/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e., the subject is itself a clause. The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb. The dependent is the main lexical verb or other predicate of the subject clause. 

Examples:

```sdparse
È ora che il divario con l' uomo venga salvato
csubj(ora, salvato)
aux(salvato, venga)
```

```sdparse
È stato facile ricostruire le telefonate
csubj(facile, ricostruire)
aux(facile, È)
cop(facile, stato)
```

```sdparse
Sbarcare a l' aeroporto di Kinshasa è una vera e propria avventura
csubj(avventura, Sbarcare)
cop(avventura, è)
```

**NB** Note that when the clause is the subject of a passive clause (or more generally, any voice where the proto-agent argument does not become the subject of the clause), it should be tagged with the specialized subtype [`csubj:pass`](https://universaldependencies.org/languages/it/dep/csubj-pass).

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 107 words</summary>

*Shortdef: clausal subject* · [Open original page](/languages/pt/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e.,
the subject is itself a clause.

```sdparse
Ir a uma feira livre serve de aula para os principiantes.
csubj(serve, Ir)
```

The governor of this relation might not always be a verb: when the
verb is a copular verb, the root of the clause is the complement of
the copular verb. The dependent is the main lexical verb or other
predicate of the subject clause.

```sdparse
É um equívoco reduzir a liberalização comercial ao neoliberalismo.
csubj(equívoco, reduzir)
```

```sdparse
é necessário alertar toda a sociedade.
csubj(necessário, alertar)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 63 words</summary>

*Shortdef: clausal subject* · [Open original page](/languages/ro/dep/csubj)

A clausal subject is a clausal syntactic subject of a clause, i.e., the subject is itself a clause.

```sdparse
Cine aleargă după doi iepuri nu prinde nici_unul . \n Who runs after two rabbits not catches none .
csubj(prinde, aleargă)
```

```sdparse
A greși e omenesc . \n To err is human .
csubj(omenesc, greși)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 189 words</summary>

*Shortdef: clausal subject* · [Open original page](/languages/fro/dep/csubj)

A clausal subject (`csubj`) is a clausal syntactic subject of a clause, i.e., the subject is itself a clause. 
The governor of this relation might not always be a verb: when the verb is a copular verb, the root of the clause is the complement of the copular verb. The dependent is the main lexical verb or other predicate of the subject clause. 

```conllu
**visual-style 10 7 csubj	color:blue**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
**visual-style 10	bgColor:blue**
**visual-style 10	fgColor:white**
1	Ki	_	PRON	PROrel	_	7	nsubj	_	_
2	or	_	ADV	ADVgen	_	7	advmod	_	_
3	ne	_	ADV	ADVneg	_	7	advmod	_	_
4	voelt	_	VERB	VERcjg	_	7	aux	_	_
5	a	_	ADP	PRE	_	6	case	_	_
6	mei	_	PRON	PROper	_	7	iobj	_	_
7	venir	_	VERB	VERinf	_	10	csubj	_	_
8	s'	_	PRON	PROper	_	10	expl	_	_
9	en	_	ADV	PROadv	_	10	obl	_	_
10	alt	_	VERB	VERcjg	_	0	root	_	_

```

</details>

</details>
