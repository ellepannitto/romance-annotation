# `vocative` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/vocative.html)

## UD General Definition

**`vocative`** — *vocative* ([UD General ↗](https://universaldependencies.org/u/dep/vocative.html))

> The *vocative* relation is used to mark a dialogue participant addressed in a text (common in conversations, dialogue, emails, newsgroup postings, etc.). The relation links the addressee's name to its host sentence. A vocative commonly co-occurs with a null subject, as in the first example below. If the nominal is clearly vocative in intent, the preference is to use the vocative relation.

**Documented in 5/14 curated varieties**: [`es`](/languages/es/dep/vocative), [`fr`](/languages/fr/dep/vocative), [`it`](/languages/it/dep/vocative), [`pt`](/languages/pt/dep/vocative), [`fro`](/languages/fro/dep/vocative)

No dedicated `dep/vocative.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | vocative | 61 | 2 | [`es/dep/vocative`](/languages/es/dep/vocative) |
| **French** | `fr` | Tier 1 | vocative | 76 | 2 | [`fr/dep/vocative`](/languages/fr/dep/vocative) |
| **Italian** | `it` | Tier 1 | vocative | 144 | 4 | [`it/dep/vocative`](/languages/it/dep/vocative) |
| **Portuguese** | `pt` | Tier 1 | vocative | 97 | 2 | [`pt/dep/vocative`](/languages/pt/dep/vocative) |
| **Old French** | `fro` | Tier 3 | vocative | 187 | 1 | [`fro/dep/vocative`](/languages/fro/dep/vocative) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/vocative.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/vocative.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 53 words</summary>

*Shortdef: vocative* · [Open original page](/languages/es/dep/vocative)

**vocative: vocative**

The *vocative* relation is used to mark dialogue participant addressed in text
(common in emails and newsgroup postings). The relation links the addressee's
name to its host sentence.

```sdparse
No me digas , hombre
vocative(digas, hombre)
```

```sdparse
Señor , podemos entender
vocative(entender, Señor)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 69 words</summary>

*Shortdef: vocative* · [Open original page](/languages/fr/dep/vocative)

The `vocative` relation is used to mark a dialogue participant addressed in text (common in conversations, emails and newsgroup postings). The relation links the addressee's name to its host sentence.

```sdparse
Les gars , faites attention ! \n Guys , be careful !
vocative(faites, gars)
```

```sdparse
David , comment ça va ? \n David, how 's it going ?
vocative(va, David)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 135 words</summary>

*Shortdef: vocative* · [Open original page](/languages/it/dep/vocative)

The <code>vocative</code> relation is used to mark a dialogue participant addressed in a text (common in conversations, dialogue, emails, newsgroup postings, etc.). 
The relation links the addressee’s name to its host sentence.

```sdparse
Carissimi , ho ricevuto con grande piacere la vostra lettera 
vocative(ricevuto, Carissimi)
```
```sdparse
Signor presidente , onorevoli colleghi , buon anno e buon nuovo millennio .
vocative(anno, Signor)
vocative(anno, colleghi)
```

If the nominal is clearly vocative in intent, it is preferable to use the <code>vocative</code> relation.

```sdparse
Cittadini truffati da le piramidi , sostenete ci ancora e andate a protestare contro il Governo .
vocative(sostenete, Cittadini)
```

A <code>vocative</code> commonly co-occurs with a null subject.

```sdparse
" Chirac , ricorda ti Hiroshima "
vocative(ricorda, Chirac)
```

The specialization [vocative:mention](vocative-mention) is used for Twitter @-mentions.

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 90 words</summary>

*Shortdef: vocative* · [Open original page](/languages/pt/dep/vocative)

The *vocative* relation is used to mark a dialogue participant
addressed in a text (common in conversations, dialogue, emails,
newsgroup postings, etc.).  The relation links the addressee's name to
its host sentence. A vocative commonly co-occurs with a null subject,
as in the first example below.  If the nominal is clearly vocative in
intent, the preference is to use the vocative relation.

```sdparse
Senhor , fale!
vocative(fale, Senhor)
```

```sdparse
Sr. Oliveira , o seu filme é o meu favorito .
vocative(favorito, Oliveira)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 176 words</summary>

*Shortdef: vocative* · [Open original page](/languages/fro/dep/vocative)

The `vocative` relation is used to mark a dialogue participant addressed.

```conllu
**visual-style 12 1 vocative	color:blue**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 12	bgColor:blue**
**visual-style 12	fgColor:white**
1	Seignurs	_	NOUN	NOMcom	_	12	vocative	_	_
2	barons	_	NOUN	NOMcom	_	1	appos	_	_
3	dist	_	VERB	VERcjg	_	12	parataxis	_	_
4	li	_	DET	DETdef	_	5	det	_	_
5	emperere	_	NOUN	NOMcom	_	3	nsubj	_	_
6	Carles	_	PROPN	NOMpro	_	5	appos	_	_
7	Li	_	DET	DETdef	_	8	det	_	_
8	reis	_	NOUN	NOMcom	_	12	nsubj	_	_
9	Marsilie	_	PROPN	NOMpro	_	8	appos	_	_
10	m'	_	PRON	PROper	_	12	iobj	_	_
11	ad	_	VERB	VERcjg	_	12	aux	_	_
12	tramis	_	VERB	VERppe	_	0	root	_	_
13	ses	_	DET	DETpos	_	14	det	_	_
14	messages	_	NOUN	NOMcom	_	12	obj	_	_

```

</details>

</details>
