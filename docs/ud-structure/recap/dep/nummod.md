# `nummod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/nummod.html)

## UD General Definition

**`nummod`** — *numeric modifier* ([UD General ↗](https://universaldependencies.org/u/dep/nummod.html))

> A numeric modifier of a noun is any [number](https://universaldependencies.org/u/pos/NUM.html) phrase
> that serves to modify the meaning of the noun with a quantity.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/nummod), [`fr`](/languages/fr/dep/nummod), [`it`](/languages/it/dep/nummod), [`pt`](/languages/pt/dep/nummod), [`ro`](/languages/ro/dep/nummod), [`fro`](/languages/fro/dep/nummod)

No dedicated `dep/nummod.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | numeric modifier | 56 | 2 | [`es/dep/nummod`](/languages/es/dep/nummod) |
| **French** | `fr` | Tier 1 | numeric modifier | 145 | 5 | [`fr/dep/nummod`](/languages/fr/dep/nummod) |
| **Italian** | `it` | Tier 1 | numeric modifier | 166 | 4 | [`it/dep/nummod`](/languages/it/dep/nummod) |
| **Portuguese** | `pt` | Tier 1 | numeric modifier | 104 | 4 | [`pt/dep/nummod`](/languages/pt/dep/nummod) |
| **Romanian** | `ro` | Tier 1 | numeric modifier | 152 | 3 | [`ro/dep/nummod`](/languages/ro/dep/nummod) |
| **Old French** | `fro` | Tier 3 | numeric modifier | 100 | 1 | [`fro/dep/nummod`](/languages/fro/dep/nummod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nummod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nummod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 50 words</summary>

*Shortdef: numeric modifier* · [Open original page](/languages/es/dep/nummod)

A numeric modifier of a noun is any number phrase that serves to modify the meaning of the noun with a quantity.

```sdparse
hay dos espacios \n There are two spaces
nummod(espacios, dos)
```
```sdparse
15 años \n 15 years
nummod(años, 15)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 136 words</summary>

*Shortdef: numeric modifier* · [Open original page](/languages/fr/dep/nummod)

A numeric modifier of a noun is any number phrase that serves to
modify the meaning of the noun with a quantity.

```sdparse
Sam mangea 3 bonbons \n Sam ate 3 candies
nummod(bonbons, 3)
```

```sdparse
Il perdit presque 13 pourcent  \n He lost almost 13 percent
nummod(pourcent, 13)
```

Dates are annotated as follows:

```sdparse
Elle est née le 12 décembre 2011  \n She was born on December 12 2011
nmod(née, 12)
nmod(12,décembre)
nmod(décembre, 2011)
det(12, le)
```

Here are some examples from **UD_French-Spoken**:

```sdparse
et j'ai dit je gagne trois cents francs par mois /n and I said I earn three hundreds francs a month
nummod(francs,trois)
nummod(trois,cents)
```

```sdparse
je suis né à Alger en 1943 \n I was born in Algiers in 1943
nummod(né,1943)
case(1943,en)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 158 words</summary>

*Shortdef: numeric modifier* · [Open original page](/languages/it/dep/nummod)

A numeric modifier of a noun is any number phrase that serves to modify the meaning of the noun with a quantity, both when the number is written in letters and in digits. 
In Italian this relation is only attested for POS <code>NUM</code> elements, so please do not use it with indefinite quantifiers, which are <code>DET</code> elements. 

```sdparse
Corriere Sport da pagina 23 a pagina 26 .
nummod(pagina-4, 23)
nummod(pagina-7, 26)
```
```sdparse
Due ragazze e un uomo .
nummod(ragazze, Due)
nmod(uomo, un)
```

Please note that, in dates, years should be marked as <code>nmod</code>, while the day is a numeric modifier. The month is the head.

```sdparse
Feb 26 , 2014 .
nummod(Feb, 26)
nmod(Feb, 2014)
```

There are very few cases where <code>nummod</code> is used to mark indices of lists.

```sdparse
a ) trasporti ad hoc \n b ) emanazioni di norme nazionali
nummod(trasporti, a)
nummod(emanazioni , b)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 96 words</summary>

*Shortdef: numeric modifier* · [Open original page](/languages/pt/dep/nummod)

A numeric modifier of a noun is any [number](u-pos/NUM) phrase that
serves to modify the meaning of the noun with a quantity.

```sdparse
a realização de mais 30 episódios
nummod(episódios, 30)
```

```sdparse
dois árbitros resolveram contar todos os podres
nummod(árbitros, dois)
```

```sdparse
ele aluga o imóvel por US$ 1.000
nummod(US$, 1.000)
```

Note that indefinite quantifiers such as _poucos_, _muitos_ are
tagged `u-pos/DET` rather than `u-pos/NUM`.  Therefore their
relation to the quantified noun is not `nummod` but [`det`](https://universaldependencies.org/languages/pt/dep/det):

```sdparse
Há muitos servidores da Internet
det(servidores, muitos)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 145 words</summary>

*Shortdef: numeric modifier* · [Open original page](/languages/ro/dep/nummod)

A numeric modifier of a noun is any number phrase that serves to modify the meaning of the noun with a quantity.

When analysing dates, only the day is marked as a nummod for the month, whereas the year is an nmod for the month:

```sdparse
3 august 1957
nummod(august, 3)
nmod(august, 1957)
```

Regarding the analysis of years, we show two ways in which they are analysed: (i) in strings such as 'În anul 2000 am absolvit facultatea.' (In year-the 2000 have-I graduated faculty-the.), the year is an nummod for 'anul'; (ii) in strings such as 'În 2000 am absolvit facultatea' (In 2000 have-I graduated faculty-the.), the year is an nmod for the verb.


```sdparse
În anul 2000 am absolvit facultatea .
nummod(anul, 2000)
nmod(absolvit, anul)
```


```sdparse
În 2000 am absolvit facultatea .
nmod(absolvit, 2000)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 90 words</summary>

*Shortdef: numeric modifier* · [Open original page](/languages/fro/dep/nummod)

A numeric modifier of a noun, or `nummod`, is any number phrase that serves to modify the meaning of the noun with a quantity.

```conllu
**visual-style 4 3 nummod	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Einsi	_	ADV	ADVgen	_	2	advmod	_	_
2	chevauchierent	_	VERB	VERcjg	_	0	root	_	_
3	.viii.	_	DET	DETcar	_	4	nummod	_	_
4	jorz	_	NOUN	NOMcom	_	2	obl	_	_

```

</details>

</details>
