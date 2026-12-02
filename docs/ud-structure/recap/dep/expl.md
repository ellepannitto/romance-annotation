# `expl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/expl.html)

## UD General Definition

**`expl`** — *expletive* ([UD General ↗](https://universaldependencies.org/u/dep/expl.html))

> This relation captures expletive or pleonastic nominals. These are nominals that appear in an argument position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate. The main predicate of the clause (the verb or predicate adjective or noun) is the governor. In English, this is the case for some uses of *it* and *there*: the existential *there*, and *it* when used in extraposition constructions.  (Note that both *it* and *there* also have non-expletive uses.)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a></li></ul></div>

**Documented in 6/14 curated varieties**: [`fr`](/languages/fr/dep/expl), [`it`](/languages/it/dep/expl), [`pt`](/languages/pt/dep/expl), [`ro`](/languages/ro/dep/expl), [`lij`](/languages/lij/dep/expl), [`fro`](/languages/fro/dep/expl)

No dedicated `dep/expl.md` page in: `ca`, `es`, `gl`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | expletive | 177 | 1 | [`fr/dep/expl`](/languages/fr/dep/expl) |
| **Italian** | `it` | Tier 1 | expletive | 230 | 6 | [`it/dep/expl`](/languages/it/dep/expl) |
| **Portuguese** | `pt` | Tier 1 | expletive | 225 | 4 | [`pt/dep/expl`](/languages/pt/dep/expl) |
| **Romanian** | `ro` | Tier 1 | expletive | 116 | 4 | [`ro/dep/expl`](/languages/ro/dep/expl) |
| **Ligurian** | `lij` | Tier 2 | expletive | 278 | 2 | [`lij/dep/expl`](/languages/lij/dep/expl) |
| **Old French** | `fro` | Tier 3 | expletive | 260 | 2 | [`fro/dep/expl`](/languages/fro/dep/expl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/expl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/expl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 171 words</summary>

*Shortdef: expletive* · [Open original page](/languages/fr/dep/expl)

Note that in version 2.7, expletives are not annotated consistently in the French treebanks.

The table below describes the usage of `expl` and its sub relations across French treebanks:

|                      |        UD_French-GSD |    UD_French-Sequoia |        UD_French-FQB |        UD_French-PUD |     UD_French-ParTUT |        UD_French-FTB |     UD_French-Spoken |
|----------------------|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|
|                 expl |      **===========** |      **===========** |      **===========** |      **===========** | [212](http://match.grew.fr/?corpus=UD_French-ParTUT@2.7&relation=expl) [0.74%] | [4112](http://match.grew.fr/?corpus=UD_French-FTB@2.7&relation=expl) [0.72%] |      **===========** |
|            expl:comp |      **===========** | [286](http://match.grew.fr/?corpus=UD_French-Sequoia@2.7&relation=expl:comp) [0.41%] | [176](http://match.grew.fr/?corpus=UD_French-FQB@2.7&relation=expl:comp) [0.73%] | [28](http://match.grew.fr/?corpus=UD_French-PUD@2.7&relation=expl:comp) [0.11%] |      **===========** |      **===========** |      **===========** |
|            expl:pass | [760](http://match.grew.fr/?corpus=UD_French-GSD@2.7&relation=expl:pass) [0.19%] | [57](http://match.grew.fr/?corpus=UD_French-Sequoia@2.7&relation=expl:pass) [0.08%] |      **===========** |      **===========** |      **===========** |      **===========** |      **===========** |
|            expl:subj | [898](http://match.grew.fr/?corpus=UD_French-GSD@2.7&relation=expl:subj) [0.22%] | [241](http://match.grew.fr/?corpus=UD_French-Sequoia@2.7&relation=expl:subj) [0.34%] | [331](http://match.grew.fr/?corpus=UD_French-FQB@2.7&relation=expl:subj) [1.37%] | [83](http://match.grew.fr/?corpus=UD_French-PUD@2.7&relation=expl:subj) [0.34%] |      **===========** |      **===========** | [366](http://match.grew.fr/?corpus=UD_French-Spoken@2.7&relation=expl:subj) [1.04%] |

Only **UD_French-ParTUT** and **UD_French-FTB** use the `expl` relations without subtype.

```sdparse
Je me permets de soulever un dernier point \n I would like to raise one last point
expl(permets,me)
```

Other treebanks use the subtypes: [`expl:comp`](https://universaldependencies.org/languages/fr/dep/expl-comp), [`expl:pass`](https://universaldependencies.org/languages/fr/dep/expl-pass) and [`expl:subj`](https://universaldependencies.org/languages/fr/dep/expl-subj).

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 219 words</summary>

*Shortdef: expletive* · [Open original page](/languages/it/dep/expl)

This relation captures expletive or pleonastic nominals. These are nominals that appear in an argument position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate.
The main predicate of the clause (the verb or predicate adjective) is the governor. 
In Italian, this relation is used only with clitic pronouns in the following cases:

* Pronouns in pronominal verbs which do not have a semantic role, such as *si* in *vergognarsi*.

```sdparse
Allora mi sono innervosita .
expl(innervosita, mi)
```
```sdparse
Dove si trova Hebron ?
expl(trova, si)
```

* For verbs which are true reflexives.

```sdparse
E si massacrano ancora .
expl(massacrano, si)
```
```sdparse
Si erano slegati tra loro .
expl(slegati, Si)
```

* Existential construction with verb to be (*c'è*, *ci sono*).

```sdparse
In armeria ci sono 300 armature .
expl(sono, ci)
```
```sdparse
C' è gente nuova da ieri in pista .
expl(è, C')
```

**NB** Whenever possible, clitic pronouns are assigned a label that reflect their grammatical function. For this reason, if the pronoun appears in a reflexive construction of a transitive or intransitive active verb, than it's treated as <code>obj</code> or <code>iobj</code>. 

In Italian clitics also appears in passive and impersonal constructions.
For that, see the subclasses [expl:pass](expl-pass) and [expl:impers](expl-impers).

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 216 words</summary>

*Shortdef: expletive* · [Open original page](/languages/pt/dep/expl)

There is no `expl` in Portuguese.
This relation captures expletive or pleonastic nominals. These are nominals that appear in an argument
position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate.
The main predicate of the clause (the verb or predicate adjective or noun) is the governor. In English,
this is the case for some uses of *it* and *there*: the existential *there*, and *it* when used in
extraposition constructions. (Note that both *it* and *there* also have non-expletive uses.)



```sdparse
There is a ghost in the room
expl(is, There)
```


```sdparse
It is clear that we should decline .
expl(clear, It)
```

Some languages, as Portuguese, do not have expletives of the English sort, including most languages
with free pro-drop (the ability to use zero anaphora rather than overt pronouns). In languages with
expletives of this sort, they can be positioned where normally a core argument appears: the subject
and direct object (and even indirect object) slots, as in the examples below.



```sdparse
ROOT há um processo de conglomerização de empresas
root(ROOT, há)
dobj(há, processo)
```

```sdparse
Caso não haja fila , o período de uso pode ser maior .
mark(haja, caso)
obj(haja, fila)
advmod(haja, não)
advcl(maior, haja)
nsubj(maior, período)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 107 words</summary>

*Shortdef: expletive* · [Open original page](/languages/ro/dep/expl)

Romanian does not have expletives of the English sort.
However, we use the `expl` label for the following situations:

- clitic doubling:

```sdparse
O văd pe Mara . \n Her see-I PE Mara .
dobj(văd, Mara)
expl(văd, O)
```

- non-referential use of pronouns:

```sdparse
Am apucat - o la stânga . \n Have-I turned-her to left .
expl(apucat, o)
```

- expletive negation:

```sdparse
Cine nu știe că Pământul se învârtește în jurul Soarelui ? \n Who not knows that Earth-the SE spins around Sun-the ?
expl(știe, nu)
```

- possession:

```sdparse
Mi- am vândut mașina .
expl:poss(vândut, Mi-)
```

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 271 words</summary>

*Shortdef: expletive* · [Open original page](/languages/lij/dep/expl)

The `expl` relation is used for a pronominal clitic that does not have a separate syntactic role.

Ligurian subject clitics include _ti_ in the second person singular and _o/a_ in the third person singular; some other varieties spoken outside of Genoa also use third-person plural _i_. When a nominal or clausal subject fills the subject role for the same predicate, it takes the appropriate subject relation, including any subtype, and its doubling clitic takes `expl`. An argumental clitic that fills the subject role itself takes [`nsubj`](https://universaldependencies.org/u/dep/nsubj.html) or the appropriate subtype; nonreferential clitics take `expl`.

```conllu
1	o	o	DET	_	_	2	det	_	Gloss=the
2	parrego	parrego	NOUN	_	_	4	nsubj	_	Gloss=priest
3	o	o	PRON	_	_	4	expl	_	Gloss=he
4	cianzeiva	cianze	VERB	_	_	0	root	_	Gloss=was-crying

```

In _o î ciamma_ “he calls them”, _o_ is [`nsubj`](https://universaldependencies.org/u/dep/nsubj.html). In dislocation, the clitic retains its argument relation and the detached nominal takes [`dislocated`](https://universaldependencies.org/u/dep/dislocated.html).

Plain `expl` is also used for a non-reflexive clitic with no separate syntactic role, such as existential or presentational _ghe_ or _ne_ when it forms part of a lexicalised verb without an independent meaning. A clitic with its own syntactic role instead takes the corresponding relation, such as [`obj`](https://universaldependencies.org/u/dep/obj.html), [`iobj`](https://universaldependencies.org/languages/lij/dep/iobj), or [`obl`](https://universaldependencies.org/u/dep/obl.html).

```conllu
1	se	se	PRON	_	_	3	expl:pv	_	_
2	ne	ne	PRON	_	_	3	expl	_	_
3	van	anâ	VERB	_	_	0	root	_	Gloss=they-leave

```

The subtypes distinguish reflexive clitics in pronominal verbs and intensive uses ([`expl:pv`](https://universaldependencies.org/languages/lij/dep/expl-pv)), passive or middle _se_ ([`expl:pass`](https://universaldependencies.org/languages/lij/dep/expl-pass)), and impersonal _se_ ([`expl:impers`](https://universaldependencies.org/languages/lij/dep/expl-impers)).

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 243 words</summary>

*Shortdef: expletive* · [Open original page](/languages/fro/dep/expl)

`expl` are nominals that appear in an argument position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate. The main predicate of the clause (the verb or predicate adjective or noun) is the governor.

```conllu
**visual-style 7 5 expl	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	Si	_	ADV	ADVgen	_	2	advmod	_	_
2	feroiz	_	VERB	VERcjg	_	0	root	_	_
3	dame	_	NOUN	NOMcom	_	2	vocative	_	_
4	s'	_	SCONJ	CONsub	_	7	mark	_	_
5	il	_	PRON	PROimp	_	7	expl	_	_
6	vos	_	PRON	PROper	_	7	iobj	_	_
7	siet	_	VERB	VERcjg	_	2	advcl	_	_

```


In Old French, the expletive relation is also used for reflexive pronouns attached to inherently reflexive verbs:

```conllu
**visual-style 4 3 expl	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Car	_	CCONJ	CONcoo	_	4	cc:nc	_	_
2	bien	_	ADV	ADVgen	_	4	advmod	_	_
3	s'	_	PRON	PROper	_	4	expl	_	_
4	esforcera	_	VERB	VERcjg	_	0	root	_	_
5	s'	_	SCONJ	CONsub	_	7	mark	_	_
6	il	_	PRON	PROper	_	7	nsubj	_	_
7	vialt	_	VERB	VERcjg	_	4	advcl	_	_

```

</details>

</details>
