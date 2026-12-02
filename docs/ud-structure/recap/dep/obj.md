# `obj` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/obj.html)

## UD General Definition

**`obj`** — *object* ([UD General ↗](https://universaldependencies.org/u/dep/obj.html))

> The object of a verb is the second most core argument of a verb after the subject.
> Typically, it is the noun phrase that denotes the entity acted upon or which undergoes a change of state or motion (the proto-patient).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q17-dom-and-nominal-case">17. Differential Object Marking (DOM) &amp; nominal Case</a></li></ul></div>

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/obj), [`fr`](/languages/fr/dep/obj), [`it`](/languages/it/dep/obj), [`pt`](/languages/pt/dep/obj), [`ro`](/languages/ro/dep/obj), [`fro`](/languages/fro/dep/obj)

No dedicated `dep/obj.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | direct object | 38 | 1 | [`es/dep/obj`](/languages/es/dep/obj) |
| **French** | `fr` | Tier 1 | direct object | 142 | 5 | [`fr/dep/obj`](/languages/fr/dep/obj) |
| **Italian** | `it` | Tier 1 | direct object | 148 | 3 | [`it/dep/obj`](/languages/it/dep/obj) |
| **Portuguese** | `pt` | Tier 1 | direct object | 255 | 4 | [`pt/dep/obj`](/languages/pt/dep/obj) |
| **Romanian** | `ro` | Tier 1 | direct object | 153 | 4 | [`ro/dep/obj`](/languages/ro/dep/obj) |
| **Old French** | `fro` | Tier 3 | object | 370 | 3 | [`fro/dep/obj`](/languages/fro/dep/obj) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/obj.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/obj.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 33 words</summary>

*Shortdef: direct object* · [Open original page](/languages/es/dep/obj)

This document is a stub for the language-specific documentation
for `obj`.


```sdparse
Hoy comeremos pescado . \n We will eat fish today .
obj(comeremos, pescado)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 133 words</summary>

*Shortdef: direct object* · [Open original page](/languages/fr/dep/obj)

A direct object is a nominal which is the (accusative) object of the verbal predicate.

```sdparse
Il mange un sandwich . \n He eats a sandwich .
obj(mange, sandwich)
```

The `obj` relation is also used for a reflexive pronoun in pronominal verb when the pronoun is a direct object of the verb.

```sdparse
Il se lave . \n He washes himself .
obj(lave, se)
```

When the pronoun is a part of a fixed verbal expression that is syntactically regular, we can analyze it with `obj`:

```sdparse
se douter \n to suspect
obj(douter, se)
```

```sdparse
se souvenir \n to remember
obj(souvenir, se)
```

```sdparse
on voit une jeune fille habillée en noir \n we see a young girl dressed in black
obj(voit, fille)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 141 words</summary>

*Shortdef: direct object* · [Open original page](/languages/it/dep/obj)

The direct object of a verb is the second most core argument of a verb after the subject. Typically, it is the noun phrase that denotes the entity acted upon or which undergoes a change of state or motion (the proto-patient). 
A direct object is a nominal which is the (accusative) object of the verbal predicate.

```sdparse
Stravince le elezioni del 1990 . 
obj(Stravince, elezioni)
```


The <code>obj</code> relation is also used to mark real reflexive constructions where the clitic pronoun is a direct object of the verb.

```sdparse
Mi ami ? 
obj(ami, Mi)
```


<code>obj</code> is also used in those cases where the direct object has no independent semantic value but it creates a unique semantic element together with the verb.

```sdparse
Hanno fatto fuoco prima su mio marito . 
obj(fatto, fuoco)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 173 words</summary>

*Shortdef: direct object* · [Open original page](/languages/pt/dep/obj)

The direct object of a verb is the second most core argument of a verb after the subject.
Typically, it is the noun phrase that denotes the entity acted upon or which undergoes a change of state or motion (the proto-patient).

```sdparse
Euller fez mais duas jogadas .
obj(fez, jogadas)
```

In general, if there is just one object, it should be labeled `obj`,
regardless of the morphological case or semantic role that it bears. If there are two or more
objects, one of them should be `obj` and the others should be
[`iobj`](https://universaldependencies.org/languages/pt/dep/iobj). In such cases it is necessary to decide what is the most
directly affected object _(patient)._ The one exception is when there is a clausal complement.
Then the clausal complement is regarded as a “clausal direct object” and an object nominal will be an iobj.
```sdparse
não te dizem nada
iobj(dizem, te)
obj(dizem, nada)
```

Note that oblique pronouns are tagged as `iobj`.

```sdparse
faltou lhes inteligência
nsubj(faltou, inteligência)
iobj(faltou, lhes)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 145 words</summary>

*Shortdef: direct object* · [Open original page](/languages/ro/dep/obj)

The direct object of a verb is the noun phrase that denotes the entity acted upon.

```sdparse
Citesc o carte . \n Read-I a book .
obj(Citesc, carte)
```

```sdparse
O văd . \n Her see-I .
obj(văd, O)
```

When the direct object is doubled by a pronoun, this is marked as `expl`.

```sdparse
O văd pe Mara . \n Her see-I PE Mara .
obj(văd, Mara)
expl(văd, O)
```

Romanian allows for the occurrence of two Accusative objects with some (uses of certain) verbs: the [+Animate] object (the direct object in traditional grammar terms) is anlysed here as `iobj`, while the other Accusative object (the secondary object in traditional grammar terms) is `obj`:

```sdparse
Bunica i-a învățat pe copii o poezie . \n Grandmother-the them-has taught PE children a poem .
obj(învățat, poezie)
iobj(învățat, copii)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 347 words</summary>

*Shortdef: object* · [Open original page](/languages/fro/dep/obj)

The object (`obj`) of a verb is the second most core argument of a verb before or after the subject. This argument is nominal (noun or pronoun).
(See [`ccomp`](https://universaldependencies.org/languages/fro/dep/ccomp) for when the object is clausal.)

```conllu
**visual-style 4 2 obj	color:blue**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	La	_	DET	DETdef	_	2	det	_	_
2	main	_	NOUN	NOMcom	_	4	obj	_	_
3	destre	_	ADJ	ADJqua	_	2	amod	_	_
4	leva	_	VERB	VERcjg	_	0	root	_	_
5	adonques	_	ADV	ADVgen	_	4	advmod	_	_
6	La	_	DET	DETdef	_	7	det	_	_
7	dame	_	NOUN	NOMcom	_	4	nsubj	_	_

```

```conllu
**visual-style 9 2 obj	color:blue**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
**visual-style 9	bgColor:blue**
**visual-style 9	fgColor:white**
1	Se	_	ADV	ADVgen	_	9	advmod	_	_
2	l'	_	PRON	PROper	_	9	obj	_	_
3	eut	_	VERB	VERcjg	_	9	aux	_	_
4	en	_	ADP	PRE	_	6	case	_	_
5	l'	_	DET	DETdef	_	6	det	_	_
6	angle	_	NOUN	NOMcom	_	9	obl	_	_
7	a	_	ADP	PRE	_	8	case	_	_
8	force	_	NOUN	NOMcom	_	9	obl	_	_
9	mis	_	VERB	VERppe	_	0	root	_	_

```


Note that sometimes, a contraction (or portmanteau words) is produced by joining together object pronouns with adverbs of negation.


```conllu
**visual-style 7 6 obj	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	Que	_	CCONJ	CONcoo	_	7	cc:nc	_	_
2	ja	_	ADV	ADVgen	_	7	advmod	_	_
3	par	_	ADP	PRE	_	4	case	_	_
4	moi	_	PRON	PROper	_	7	obl	_	_
5	nus	_	PRON	PROind	_	7	nsubj	_	_
6	nel	_	PRON	ADVneg.PROper	_	7	obj	_	_
7	savra	_	VERB	VERcjg	_	0	root	_	_

```

</details>

</details>
