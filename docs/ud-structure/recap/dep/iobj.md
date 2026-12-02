# `iobj` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/iobj.html)

## UD General Definition

**`iobj`** — *indirect object* ([UD General ↗](https://universaldependencies.org/u/dep/iobj.html))

| | WARNING |
|-----------|--------|
| ⚠️ | The traditional term "indirect object", associated with morphosyntactic encoding of certain types of arguments (especially datives/recipients) in a clause, has a wide range of interpretations across languages and linguistic frameworks. In UD, universal-level relations do not distinguish arguments and adjuncts; rather, the distinction is between [core arguments and oblique modifiers](/u/overview/syntax.html#core-arguments-vs-oblique-modifiers). `iobj` must only be used for core arguments, never for obliques, as described below. The naming of this relation may be changed in the next major revision of the UD guidelines. |

In UD, the indirect object of a verb is any nominal phrase that is a core
argument of the verb but is not its subject or (direct) [object](obj).
The prototypical example is the recipient of ditransitive verbs of
exchange:

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q02-iobj-vs-obl-arg">02. Indirect objects: iobj vs. obl:arg &amp; nominal iobj</a></li></ul></div>

**Documented in 7/14 curated varieties**: [`es`](/languages/es/dep/iobj), [`fr`](/languages/fr/dep/iobj), [`it`](/languages/it/dep/iobj), [`pt`](/languages/pt/dep/iobj), [`ro`](/languages/ro/dep/iobj), [`lij`](/languages/lij/dep/iobj), [`fro`](/languages/fro/dep/iobj)

No dedicated `dep/iobj.md` page in: `ca`, `gl`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | indirect object | 264 | 1 | [`es/dep/iobj`](/languages/es/dep/iobj) |
| **French** | `fr` | Tier 1 | indirect object | 204 | 5 | [`fr/dep/iobj`](/languages/fr/dep/iobj) |
| **Italian** | `it` | Tier 1 | indirect object | 87 | 2 | [`it/dep/iobj`](/languages/it/dep/iobj) |
| **Portuguese** | `pt` | Tier 1 | indirect object | 311 | 6 | [`pt/dep/iobj`](/languages/pt/dep/iobj) |
| **Romanian** | `ro` | Tier 1 | indirect object | 160 | 4 | [`ro/dep/iobj`](/languages/ro/dep/iobj) |
| **Ligurian** | `lij` | Tier 2 | indirect object | 137 | 2 | [`lij/dep/iobj`](/languages/lij/dep/iobj) |
| **Old French** | `fro` | Tier 3 | indirect object | 213 | 2 | [`fro/dep/iobj`](/languages/fro/dep/iobj) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/iobj.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/iobj.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (7 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 258 words</summary>

*Shortdef: indirect object* · [Open original page](/languages/es/dep/iobj)

UD reserves the relation `iobj` for the indirect object. However, this term is misleading, as the UD notion of
indirect object is not compatible with what is traditionally understood as indirect object in the Spanish grammar.
In UD the relation can be used only for core arguments. In Spanish, the recipient or beneficiary roles are
encoded either as a prepositional phrase with the preposition _a_ “to”, or as a dative pronoun. Both of these
strategies are oblique markings. Consequently, the corresponding nominals are not core arguments; they are oblique
dependents. To distinguish them from temporal and local adjuncts, we label them [`obl:arg`](https://universaldependencies.org/u/dep/obl.html).

While the relation `iobj` has no use in Spanish, it can occur in the Spanish data in case of code switching with
a language that has indirect objects, such as English:

```conllu
**text = la canción "Give 'em hell, kid"**
**text_en = the song "Give 'em hell, kid"**
1	la	el	DET	_	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	canción	canción	NOUN	_	Gender=Fem|Number=Sing	0	root	_	Gloss=song
3	"	"	PUNCT	_	_	4	punct	_	SpaceAfter=No
4	Give	give	VERB	_	Foreign=Yes|Mood=Imp|VerbForm=Fin	2	appos	_	Lang=en
5	'	'	PUNCT	_	_	6	punct	_	SpaceAfter=No
6	em	they	PRON	_	Case=Acc|Foreign=Yes|Number=Plur|Person=3|PronType=Prs	4	iobj	_	Lang=en
7	hell	hell	NOUN	_	Foreign=Yes|Number=Sing	4	obj	_	Lang=en|SpaceAfter=No
8	,	,	PUNCT	_	_	9	punct	_	_
9	kid	kid	NOUN	_	Foreign=Yes|Number=Sing	4	vocative	_	Lang=en|SpaceAfter=No
10	"	"	PUNCT	_	_	4	punct	_	_

```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 195 words</summary>

*Shortdef: indirect object* · [Open original page](/languages/fr/dep/iobj)

An indirect object is a nominal which corresponds to a dative object.

```sdparse
Il m' envoie une lettre . \n He sends me a letter .
iobj(envoie, m')
```

The `iobj` relation is also used for pronouns in prononimal verbs which are indirect objects:

```sdparse
Il se parle tout haut. \n He speaks to himself out loud .
iobj(parle, se)
```

**UD_French-Spoken** also uses the `iobj` relation for a nominal which corresponds to a dative objects i.e. a nominal that is a core argument of the verb but is not its subject or (direct) object.

```sdparse
Nous vous conseillons ce charmant petit restaurant. \n We recommend you this lovely restaurant.
iobj(conseillons, vous)
```

In French treebank, when the indirect object is realized with a preposition, it gets analyzed with the [`obl`](https://universaldependencies.org/languages/fr/dep/obl) relation:

```sdparse
Il envoie la lettre à la présidente . \n He sends the letter to the president .
obl(envoie, présidente)
case(présidente, à)
```

However **UD_French-Spoken** does not and uses an [`obl:arg`](https://universaldependencies.org/languages/fr/dep/obl-arg) relation instead:

```sdparse
Il envoie la lettre à la présidente . \n He sends the letter to the president .
obl:comp(envoie, présidente)
case(présidente, à)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 81 words</summary>

*Shortdef: indirect object* · [Open original page](/languages/it/dep/iobj)

The indirect object of a verb is a pronominal complement which corresponds to a dative object. In Italian the <code>iobj</code> only appears as clitic pronoun because when the indirect object is realized as a prepositional phrase, it is labeled as <code>obl</code> (ex. *Dare a qualcuno qualcosa*, give something to someone).

```sdparse
Lui le regalò un porcellino salvadanaio .
iobj(regalò, le)
```
```sdparse
Mi pare che siano proposte serie e condivisibili .
iobj(pare, Mi)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 301 words</summary>

*Shortdef: indirect object* · [Open original page](/languages/pt/dep/iobj)

The indirect object of a verb is any nominal phrase that is a core
argument of the verb but is not its subject or [direct object](obj).
The prototypical example is the recipient of ditransitive verbs of
exchange:

```sdparse
Ela me deu um aumento
iobj(deu, me)
```

In general, if there is just one object, it should be labeled
[`obj`](https://universaldependencies.org/languages/pt/dep/obj), regardless of the morphological case or semantic role. For example, in Portuguese, _ensinar_ can take either the subject matter or the recipient as the only object, and in both cases it would be analyzed ad the [`obj`](https://universaldependencies.org/languages/pt/dep/obj):

```sdparse
Ela ensina lógica
obj(ensina, lógica)
```

```sdparse
Ela ensina os alunos do primeiro ano
obj(ensina, alunos)
```

```sdparse
Ela ensina lógica a os alunos do primeiro ano
dobj(ensina, lógica)
iobj(ensina, alunos)
```


This is consistent with the analysis of Huddleston and Pullum (2002) “The Cambridge Grammar of the English Language”,
chapter 4 section 4 (p. 251).  As they note, it is no different to the same semantic role being sometimes the subject
and sometimes the object in intransitive/transitive alternations. The one exception is when there is a clausal complement.
Then the clausal complement is regarded as a “clausal direct object” and an object nominal will be an iobj, parallel to
the simple ditransitive case:

```sdparse
Ela disse a os estudante que eles precisam estudar esta noite
iobj(disse, estudantes)
ccomp(told, precisam)
```

```sdparse
Ela disse o plano a os estudantes
iobj(disse, estudantes)
obj(disse, plano)
```

If there are two or
more objects, one of them should be [`obj`](https://universaldependencies.org/languages/pt/dep/obj) and the others should be
`iobj`. In such cases it is necessary to decide what is the
most directly affected object _(patient)._ In Portuguese, usually `iobj` comes with a preposition (_a, de, em_) or in olibque case (_me, se, lhe_).

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 153 words</summary>

*Shortdef: indirect object* · [Open original page](/languages/ro/dep/iobj)

The indirect object of a verb is any nominal phrase that is a core argument of the verb, usually expressing the recipient, the addressee or beneficiary of the predicate:

```sdparse
Îi dau Marei un trandafir . \n Her give-I Mara-Dat a rose .
iobj(dau, Marei)
```

```sdparse
Acesta este un concurs deschis elevilor din clasele a patra. \n This is a contest opened pupils-to-the from grades the fourth .
iobj(deschis, elevilor)
```

```sdparse
Conjunctura nu -mi este favorabilă . \n Conjuncture-the not -me-to is favourable .
iobj(favorabilă, -mi)
```

We also analyse as `iobj` the [+Animate] object (the direct object in traditional grammar terms) of verbs with two Accusative objects, whereas the other object (the secondary object in traditional grammar terms) is `obj`:

```sdparse
Bunica i-a învățat pe copii o poezie . \n Grandmother-the them-has taught PE children a poem .
obj(învățat, poezie)
iobj(învățat, copii)
```

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 131 words</summary>

*Shortdef: indirect object* · [Open original page](/languages/lij/dep/iobj)

The `iobj` relation is reserved for dative clitic arguments in Ligurian.

```conllu
1	ghe	ghe	PRON	_	_	2	iobj	_	Gloss=to-her
2	daggo	dâ	VERB	_	_	0	root	_	Gloss=I-give
3	quarcösa	quarcösa	PRON	_	_	2	obj	_	Gloss=something

```

A recipient expressed by a full prepositional phrase, by contrast, takes [`obl:arg`](https://universaldependencies.org/languages/lij/dep/obl-arg). The scope of `iobj` is therefore narrower than the traditional notion of indirect object (_complemento di termine_).

```conllu
1	daggo	dâ	VERB	_	_	0	root	_	Gloss=I-give
2	quarcösa	quarcösa	PRON	_	_	1	obj	_	Gloss=something
3	à	à	ADP	_	_	5	case	_	Gloss=to
4	mæ	mæ	DET	_	_	5	det	_	Gloss=my
5	moæ	moæ	NOUN	_	_	1	obl:arg	_	Gloss=mother

```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 197 words</summary>

*Shortdef: indirect object* · [Open original page](/languages/fro/dep/iobj)

The indirect object (`iobj`) of a verb is any nominal phrase that is a core argument of the verb but is not its subject or direct object. 

```conllu
**visual-style 5 4 iobj	color:blue**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
1	De	_	ADP	PRE	_	2	case	_	_
2	Sarraguce	_	PROPN	NOMpro	_	7	nmod	_	_
3	ci	_	ADV	ADVgen	_	5	advmod	_	_
4	vos	_	PRON	PROper	_	5	iobj	_	_
5	aport	_	VERB	VERcjg	_	0	root	_	_
6	les	_	DET	DETdef	_	7	det	_	_
7	clefs	_	NOUN	NOMcom	_	5	obj	_	_

```


For nominal dependents of verbs, adjectives, and adverbs, it gets analyzed with the `obl` relation:

```conllu
**visual-style 2 4 obl	color:blue**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
1	Il	_	PRON	PROper	_	2	nsubj	_	_
2	dist	_	VERB	VERcjg	_	0	root	_	_
3	al	_	ADP	PRE.DETdef	_	4	case	_	_
4	rei	_	NOUN	NOMcom	_	2	obl	_	_

```

</details>

</details>
