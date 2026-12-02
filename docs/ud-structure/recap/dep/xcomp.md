# `xcomp` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/xcomp.html)

## UD General Definition

**`xcomp`** — *open clausal complement* ([UD General ↗](https://universaldependencies.org/u/dep/xcomp.html))

> An open clausal complement (`xcomp`) of a verb or an adjective is (i) a core argument of the verb, (ii) which is without its own subject and (iii) for which the 
> reference of the subject is necessarily determined by an argument
> external to the `xcomp`. The third requirement is often referred to as *obligatory control*.
> An `xcomp` can also be described as a predicative complement. The subject of the `xcomp` is normally, but not always, controlled by the object of the next higher
> clause, if there is one, or else by the subject of the next higher
> clause.
> These clauses tend to be non-finite in many languages,
> but they can be finite as well. The name `xcomp` is
> borrowed from Lexical-Functional Grammar (see Joan Bresnan, 2001, _Lexical-Functional Syntax_, chapter on “Predication Relations”).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q14-xcomp-vs-advcl">14. Subordination: xcomp vs. advcl, advcl:pred, and acl:inf</a></li></ul></div>

**Documented in 5/14 curated varieties**: [`es`](/languages/es/dep/xcomp), [`fr`](/languages/fr/dep/xcomp), [`it`](/languages/it/dep/xcomp), [`pt`](/languages/pt/dep/xcomp), [`fro`](/languages/fro/dep/xcomp)

No dedicated `dep/xcomp.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | open clausal complement | 40 | 1 | [`es/dep/xcomp`](/languages/es/dep/xcomp) |
| **French** | `fr` | Tier 1 | open clausal complement | 210 | 5 | [`fr/dep/xcomp`](/languages/fr/dep/xcomp) |
| **Italian** | `it` | Tier 1 | open clausal complement | 363 | 9 | [`it/dep/xcomp`](/languages/it/dep/xcomp) |
| **Portuguese** | `pt` | Tier 1 | open clausal complement | 613 | 10 | [`pt/dep/xcomp`](/languages/pt/dep/xcomp) |
| **Old French** | `fro` | Tier 3 | open clausal complement | 308 | 3 | [`fro/dep/xcomp`](/languages/fro/dep/xcomp) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/xcomp.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/xcomp.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 36 words</summary>

*Shortdef: open clausal complement* · [Open original page](/languages/es/dep/xcomp)

This document is a stub for the language-specific documentation
for `xcomp`.

```sdparse
Quiero comprar un ordenador . \n I want to buy a computer  .
xcomp(Quiero, comprar)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 202 words</summary>

*Shortdef: open clausal complement* · [Open original page](/languages/fr/dep/xcomp)

An open clausal complement (`xcomp`) of a verb or an adjective is a predicative or clausal complement without its own subject.
The reference of the subject is necessarily determined by an argument external to the `xcomp` (normally by the object of the next higher clause, if there is one, or else by the subject of the next higher clause).
These complements are always non-finite, and they are complements (arguments of the higher verb or adjective) rather than adjuncts/modifiers.
The name `xcomp` is borrowed from Lexical-Functional Grammar.

```sdparse
Il dit que tu aimes nager \n He says that you like to swim
xcomp(aimes, nager)
```

```sdparse
Je compte y retourner \n I am planning to go back there
xcomp(compte, retourner)
```

```sdparse
Je le considère comme un ami \n I consider him as a friend
xcomp(considère, ami)
```

Here are examples from **UD_French-Spoken**:

```sdparse
j' aimerais enseigner dans un établissement public \n I'd like to teach in a public school
xcomp(aimerais, enseigner)
```

```sdparse
on pourrait imaginer des mélanges \n we could imagine some mixes
xcomp(pourrait, imaginer)
```

N.B.: For causative constructions (_Marie fait repeindre les murs à Jean-Pierre._ etc.) see the [specific syntax](http://universaldependencies.org/fr/specific-syntax.html) page.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 351 words</summary>

*Shortdef: open clausal complement* · [Open original page](/languages/it/dep/xcomp)

An open clausal complement (<code>xcomp</code>) of a verb, or an adjective, is a predicative or clausal complement without its own subject. The reference of the subject is necessarily determined by an argument external to the <code>xcomp</code> (usually by the object, if there is one, or else by the subject of the next higher clause). This reference is often referred to as **obligatory control**, that is there should be no available interpretation where the subject of the lower clause may be distinct from the specified role of the upper clause (in case the subject may or must be distinct from the subject of the higher clause, <code>ccomp</code> should be used). 
The predicates of these clauses appear always as a non finite verbs or participle, and they are  core complements (arguments of the higher verb or adjective) rather than adjuncts/modifiers.

```sdparse
Evitate di parlare/VERB tra voi 
xcomp(Evitate, parlare)
```
```sdparse
Sapeva di essere umile/ADJ .
xcomp(Sapeva, umile)
cop(umile, essere)
```
```sdparse
Abbiamo cercato di presentare/VERB una interpretazione diversa .
xcomp(cercato, presentare)
```
```sdparse
Quale ditta è accusata di aver sfruttato/VERB il lavoro minorile ?
xcomp(accusata, sfruttato)
```

The <code>xcomp</code> relation is also used in constructions that are known as *secondary predicates* or *predicatives*.

```sdparse
Il sindaco rende nota la consegna .
xcomp(rende, nota)
```
```sdparse
Lo smog risulta nocivo a la salute .
xcomp(risulta, nocivo)
```
```sdparse
Ogni fosso si presume comune .
xcomp(presume, comune)
```
```sdparse
Il caso è diventato un' emergenza .
xcomp(diventato, emergenza)
```

**NB** <code>xcomp</code> can be used only when the element is a core argument of a clausal predicate. If the element is not a core argument <code>acl</code> should be used. Consider the example below, where we have a case of double predication (*Sono stati ritrovati.* They were found. *Erano sani e salvi.* They were safe and sound). But *sani e salvi* is not a core argument of *ritrovare*: leaving it out will neither affect grammaticality nor significantly alter the meaning of the verb.

```sdparse
Sono stati ritrovati sani e salvi cinque americani
acl(ritrovati, sani)
cc(salvi, e)
conj(sani, salvi)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 599 words</summary>

*Shortdef: open clausal complement* · [Open original page](/languages/pt/dep/xcomp)

An open clausal complement (`xcomp`) of a verb or an adjective is a
predicative or clausal complement without its own subject. The
reference of the subject is necessarily determined by an argument
external to the xcomp (normally by the object of the next higher
clause, if there is one, or else by the subject of the next higher
clause). This is often referred to as *obligatory control*.
These clauses tend to be non-finite in many languages,
but they can be finite as well. The name `xcomp` is
borrowed from Lexical-Functional Grammar.

```sdparse
Dois árbitros resolveram contar todos os podres.
xcomp(resolveram, contar)
```

```sdparse
Os três continentes mais obstinados em cortar o reinado de Havelange.
xcomp(obstinados, cortar)
```

```sdparse
Volpi foi dos mais influentes pintores do país.
xcomp(foi, pintores)
```

```sdparse
Disse que não conseguia vislumbrar artifícios fraudulentos.
xcomp(conseguia, vislumbrar)
ccomp(Disse, conseguia)
```

```sdparse
Mas me considero um piloto rápido.
xcomp(considero, piloto)
```

```sdparse
Nós esperamos que eles mudem de idéia.
xcomp(esperamos, mudem)
```

Note that the above condition “without its own subject” does not mean
that a clause is an `xcomp` just because its subject is not _overt._
The subject must be necessarily inherited from a fixed position in the
higher clause. That is, there should be no available interpretation
where the subject of the lower clause may be distinct from the
specified role of the upper clause. In cases where the missing subject
may or must be distinct from a fixed role in the higher clause,
`ccomp` should be used instead, as below.  This includes cases of
arbitrary subjects and anaphoric control.

```sdparse
O chefe disse para começar a cavar.
ccomp(disse, começar)
```

Pro-drop languages, as Portuguese, have clauses where the subject is
not present as a separate word, yet it is inherently present (and
often deducible from the form of the verb) and it does not depend on
arguments from a higher clause.

```sdparse
O tomate foi projetado para manter o sabor
advcl(projetado, manter)
```

```sdparse
Os empresários abriram mão de posições históricas , eventualmente visando sua proteção , para construir e defender idéias
nsubj(abriram, empresários)
advcl(abriram, visando)
advcl(abriram, construir)
conj(construir, defender)
```

**Secondary Predicates**

The `xcomp` relation is also used in constructions that are known as
_secondary predicates_ or _predicatives_.  Examples:

- _Ela declarou o bolo lindo._
- _Ela declarou o bolo um sucesso._

We could paraphrase the sentence using a subordinate clause: _Ela
declarou que o bolo estava lindo._ There are two predicates mixed in
one clause: 1. ela declarou algo, and 2. o bolo estava lindo (segundo
ela).  The secondary predicate will be attached to the main predicate
as an `xcomp`:

```sdparse
Ela declarou o bolo lindo .
nsubj(declarou, Ela)
obj(declarou, bolo)
xcomp(declarou, lindo)
nsubj(lindo, bolo)
```

In the enhanced representation, there is an additional subject link
showing the secondary predication (_bolo_ is the subject of _lindo_.

Remember that `xcomp` is used for core arguments of clausal predicates
so it will not be used for other instances of secondary predication.
For instance, in _Ela entrou na sala triste_ we also have a double
predication (ela entrou na sala; ela estava triste).  But _triste_ is
not a core argument of _entrar:_ leaving it out will neither affect
grammaticality nor significantly alter the meaning of the verb.  On
the other hand, leaving out _lindo_ in _ela declarou o bolo lindo_
will either render the sentence ungrammatical or lead to a different
interpretation of _declarou._

The result is that in _Ela entrou na sala triste,_ _triste_ will
depend on _Ela_ and the relation will be [`acl`](https://universaldependencies.org/languages/pt/dep/acl) instead of `xcomp`.

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 287 words</summary>

*Shortdef: open clausal complement* · [Open original page](/languages/fro/dep/xcomp)

An open clausal complement (`xcomp`) of a verb or an adjective is a predicative or clausal complement without its own subject. The reference of the subject is necessarily determined by an argument external to the xcomp

```conllu
**visual-style 3 4 xcomp	color:blue**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	Devers	_	ADP	PRE	_	2	case	_	_
2	Ardene	_	PROPN	NOMpro	_	3	obl	_	_
3	vit	_	VERB	VERcjg	_	0	root	_	_
4	venir	_	VERB	VERinf	_	3	xcomp	_	_
5	uns	_	DET	DETndf	_	6	det	_	_
6	leuparz	_	NOUN	NOMcom	_	3	obj	_	_

```

```conllu
**visual-style 3 5 xcomp	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	En	_	ADP	PRE	_	2	case	_	_
2	France	_	PROPN	NOMpro	_	3	obl	_	_
3	irat	_	VERB	VERcjg	_	0	root	_	_
4	Carlemagne	_	PROPN	NOMpro	_	5	obj	_	_
5	querant	_	VERB	VERppa	_	3	xcomp	_	_

```

The xcomp relation is also used in constructions that are known as secondary predicates or predicatives.

```conllu
**visual-style 2 3 xcomp	color:blue**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	Sin	_	PRON	ADVgen.PROper	_	2	advmod	_	_
2	getat	_	VERB	VERcjg	_	0	root	_	_
3	mort	_	VERB	VERppe	_	2	xcomp	_	_
4	Malpalin	_	PROPN	NOMpro	_	2	obj	_	_
5	de	_	ADP	PRE	_	4	flat	_	_
6	Nerbone	_	PROPN	NOMpro	_	4	flat	_	_

```

</details>

</details>
