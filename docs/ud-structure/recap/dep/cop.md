# `cop` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/cop.html)

## UD General Definition

**`cop`** — *copula* ([UD General ↗](https://universaldependencies.org/u/dep/cop.html))

> A `cop` (copula) is the relation of a function word used to link a subject to a [nonverbal predicate](/u/overview/simple-syntax.html#nonverbal-clauses), including the expression of identity predication (e.g. sentences like "Kim is the President").
> It is often a verb but nonverbal (pronominal) copulas are also frequent in the world's languages.
> Verbal copulas are tagged `AUX`, not `VERB`. Pronominal copulas are tagged `PRON` or `DET`.
>
> The `cop` relation
> should only be used for pure copulas that add at most TAME categories to the meaning of the predicate,
> which means that most languages have at most one copula, and only when the nonverbal predicate is treated
> as the head of the clause.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q05-copula-constructions">05. Copula constructions (cop lemma inventory)</a></li></ul></div>

**Documented in 7/14 curated varieties**: [`es`](/languages/es/dep/cop), [`fr`](/languages/fr/dep/cop), [`it`](/languages/it/dep/cop), [`pt`](/languages/pt/dep/cop), [`ro`](/languages/ro/dep/cop), [`lij`](/languages/lij/dep/cop), [`fro`](/languages/fro/dep/cop)

No dedicated `dep/cop.md` page in: `ca`, `gl`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | copula | 54 | 2 | [`es/dep/cop`](/languages/es/dep/cop) |
| **French** | `fr` | Tier 1 | copula | 93 | 2 | [`fr/dep/cop`](/languages/fr/dep/cop) |
| **Italian** | `it` | Tier 1 | copula | 417 | 12 | [`it/dep/cop`](/languages/it/dep/cop) |
| **Portuguese** | `pt` | Tier 1 | copula | 567 | 10 | [`pt/dep/cop`](/languages/pt/dep/cop) |
| **Romanian** | `ro` | Tier 1 | copula | 168 | 4 | [`ro/dep/cop`](/languages/ro/dep/cop) |
| **Ligurian** | `lij` | Tier 2 | copula | 177 | 2 | [`lij/dep/cop`](/languages/lij/dep/cop) |
| **Old French** | `fro` | Tier 3 | copula | 117 | 1 | [`fro/dep/cop`](/languages/fro/dep/cop) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/cop.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/cop.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (7 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 47 words</summary>

*Shortdef: copula* · [Open original page](/languages/es/dep/cop)

This document is a stub for the language-specific documentation
for `cop`.

```sdparse
Juan es una buena persona . \n Juan is a good person .
cop(es, persona)
```

```sdparse
Juan es alto . \n Juan is tall .
cop(es, alto)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 86 words</summary>

*Shortdef: copula* · [Open original page](/languages/fr/dep/cop)

A copula is the relation between the complement of a copular verb and the copular verb.
Copular heads are avoided when possible.
In French, only the verb _être_ appears as a copula.
For more on the `cop` relation, see the universal dependency description (`u-dep/cop`)

```sdparse
Bill est un homme honnête \n Bill is an honest man
cop(homme, est)
nsubj(homme, Bill)
amod(homme, honnête)
det(homme, un)
```

```sdparse
c' est une jeune fille pauvre \n it's a poor girl
cop(fille,est)
nsubj(fille,c')
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 400 words</summary>

*Shortdef: copula* · [Open original page](/languages/it/dep/cop)

A copula is the relation between the complement of a copular verb and the copular verb *essere* (in Italian this is the only verb that can be a copula). The copula be is not treated as the head of a clause, but rather as the dependent of a lexical predicate, as exemplified below, which can be an adjective, a noun or a pronoun. 

```sdparse
I cinque sarebbero tutti immigrati clandestini
nsubj(immigrati, cinque)
cop(immigrati, sarebbero)
```
```sdparse
Per questo sono ambiziosi
cop(ambiziosi, sono)
```
```sdparse
Secondo l' Onu sono 200 mila le persone
nsubj(mila, persone)
compound(mila, 200)
cop(mila, sono)
```

In predicative wh-constructions, the fronted wh-word is the head, and the copula is another <code>cop</code>.

```sdparse
Qual è la capitale della Nuova Zelanda ?
nsubj(Qual, capitale)
cop(Qual, è)
```

If the copula comes together with other verbal auxiliaries (e.g. because of the tense), they are taken as dependents of the lexical predicate:

```sdparse
Non venne mai chiarito quale formazione era stata responsabile
det(formazione, quale)
nsubj(responsabile, formazione)
aux(responsabile, era)
cop(responsabile, stata)
```

The verb *essere* is not always marked as copula, but can also be the main verb of the clause. This analysis is generally adopted when:

* the verb *essere* is used in presentational or existential constructions where it has an existential or locative meaning;

```sdparse
ROOT Vi sono migliaia di casi di questo genere
root(ROOT, sono)
expl(sono, Vi)
nsubj(sono, migliaia)
```
```sdparse
ROOT In armeria ci sono 300 armature
root(ROOT, sono)
expl(sono, ci)
nsubj(sono, armeria)
```
```sdparse
ROOT Il Presidente è in il mirino dei suoi attacchi
root(ROOT, è)
nsubj(è, Presidente)
nmod(è, mirino)
```

* the predicate is a prepositional phrase, in which case the nominal part of the prepositional phrase is the head of a [`nmod`](https://universaldependencies.org/languages/it/dep/nmod) relation, with a few exception in case of idiomatic forms, such as *in forma* (in shape).

```sdparse
ROOT La scultura è di il pachistano Hamad Butt
root(ROOT, è)
nsubj(è, scultura)
case(Hamad, di)
det(Hamad, il)
nmod(è, Hamad)
amod(Hamad, pachistano)
flat:name(Hamad, Butt)
```
```sdparse
ROOT Oggi è in grado di dir ci qualcosa
root(ROOT, è)
nmod(è, grado)
case(grado, in)
acl(grado, dir)
mark(dir, di)
iobj(dir, ci)
```
```sdparse
Per essere in forma
cop(forma, essere)
case(forma, in)
```

* the complement of the verb *essere* is a subordinate clause

```sdparse
ROOT La verità è che la spesa sanitaria sta esplodendo
root(ROOT, è)
nsubj(è, verità)
ccomp(è, esplodendo)
nsubj(esplodendo, spesa)
mark(esplodendo, che)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 478 words</summary>

*Shortdef: copula* · [Open original page](/languages/pt/dep/cop)

A copula is the relation between the complement of a copular verb and
the copular verb *to be* (only). In Portuguese, `cop` covers verb 'ser' and 'estar'. We normally take a copula as a dependent of its
complement (_predicativo do sujeito_) .

```sdparse
Nigéria é campeã
nsubj(campeã, Nigéria)
cop(campeã, é)
```

```sdparse
As 15 pessoas são membros da Peta
nsubj(membros, pessoas)
cop(membros, são)
```

The copula *ser/estar* is not treated as the head of a clause, but rather the dependent of a lexical predicate, as exemplified above.

Such an analysis is motivated by the fact that many languages
often or always lack an overt copula in such constructions, as in Russian and Greek.

In informal Portuguese or specific textual genres (as news headlines and conversation), this may also arise.

```sdparse
E-mail grátis se você tem wifi
nsubj(grátis, E-mail)
```

This analysis is adopted also when the predicate is a prepositional phrase, in which case the nominal part of the prepositional phrase is the head of the clause.

```sdparse
Susan está em forma
nsubj(forma, Susan)
cop(forma, é)
case(forma, em)
```

If the copula is accompanied by other verbal auxiliaries for tense, aspect, etc., then they are also given a flat structure, and taken as dependents of the lexical predicate:

```sdparse
a nossa opção estratégica tem sido a mais correcta
nsubj(correta, opção)
cop(correta, sido)
aux(correta, tem)
```

The motivation for this choice is that this structure is parallel to the flat structure which we give to auxiliary verbs accompanying verbs.
In particular, in languages such as English and Portuguese, it is often very difficult to decide whether to regard a participle as a verb or an adjective.
Perhaps the following sentence is such a case:

```sdparse
os aparelhos estão a ser equipados com um sistema de iluminação
nsubj(equipados, aparelhos)
cop(equipados, estão)
aux(equipados, ser)
```

While a part of speech has to be decided in such cases, it would be unfortunate if the choice of part of speech also changed the dependency structure.

Finally, `ccomp` is used with copulas. Only in this case, the structure is different, and we take the form of *be* as a head:

```sdparse
O importante é manter a calma.
ccomp(é, manter)
nsubj(é, importante)
```

```sdparse
O problema é que ele nunca tentou.
ccomp(é, tentou)
nsubj(é, problema)
```

If we took the main verb as the head, it would have two subjects, which would be unworkable. Examples like the above *could* be analyzed reversed with the initial noun phrase as the predicate, but in addition to this seeming undesirable, it would fail to be a solution if there were a clause on both sides of *be*, such as in: _Não tentar resolver um problema é reconhecer a derrota_.

Note that it is possible to have `cop` constructions without subject.

```sdparse
É muito engraçado .
cop(engraçado, é)
advmod(engraçado, muito)
punct(engraçado, .)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 159 words</summary>

*Shortdef: copula* · [Open original page](/languages/ro/dep/cop)

A copula is the relation between the complement of a copular verb and the copular verb `a fi` (only). (We normally take a copula as a dependent of its complement.)

```sdparse
Maria este fericită . \n Maria is happy .
cop(fericită, este)
```

All other copula verbs are heads of clauses and their complements are in `xcomp` relation to them:

```sdparse
Maria a devenit designer . \n Mary has become designer .
xcomp(devenit, designer)
```

When the copula verb has auxiliaries, they are also dependents of the lexical predicate:

```sdparse
Maria va fi campioană . \n Mary will be champion .
cop(campioană, fi)
aux(campioană, va)
```

When the complement of the copula verb `a fi` is a clause, the copula is the head, and the subordinate clause is in `ccomp` relation with it:

```sdparse
ROOT Noi suntem cum ne știi . \n We are how us know-you .
root(ROOT, suntem)
ccomp(suntem, știi)
```

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 170 words</summary>

*Shortdef: copula* · [Open original page](/languages/lij/dep/cop)

The `cop` relation links the copular verb _ëse_ “to be” to the predicate, which is the head of the clause. The predicate may be nominal, adjectival, prepositional, adverbial or [clausal](/languages/lij/dep/nsubj-outer).

```conllu
1	t’	_	PRON	_	_	4	nsubj	_	Gloss=you|SpaceAfter=No
2	ê	_	AUX	_	_	4	cop	_	Gloss=are
3	unna	_	DET	_	_	4	det	_	Gloss=a
4	persoña	_	NOUN	_	_	0	root	_	Gloss=person

```

```conllu
1	a	_	DET	_	_	2	det	_	Gloss=the
2	scarpa	_	NOUN	_	_	6	nsubj	_	Gloss=shoe
3	a	_	PRON	_	_	6	expl	_	Gloss=it
4	l’	_	PART	_	_	6	dep	_	SpaceAfter=No
5	é	_	AUX	_	_	6	cop	_	Gloss=is
6	streita	_	ADJ	_	_	0	root	_	Gloss=tight

```

In existential constructions such as _gh’é_ “there is”, by contrast, _ëse_ is the verbal head of the clause. For locative _lì_ “there” with `cop`, see the [contrastive example under advcl:relcl](/languages/lij/dep/advcl-relcl#locative-predicate).

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 106 words</summary>

*Shortdef: copula* · [Open original page](/languages/fro/dep/cop)

This document is a stub for the language-specific documentation
for `cop`.

```conllu
**visual-style 2 1 det	color:blue**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 2	bgColor:blue**
**visual-style 2	fgColor:white**
1	Pinabels	_	PROPN	NOMpro	_	3	nsubj	_	_
2	est	_	VERB	VERcjg	_	3	cop	_	_
3	forz	_	ADJ	ADJqua	_	0	root	_	_
4	e	_	CCONJ	CONcoo	_	5	cc	_	_
5	isnels	_	ADJ	ADJqua	_	3	conj	_	_
6	e	_	CCONJ	CONcoo	_	7	cc	_	_
7	legers	_	ADJ	ADJqua	_	3	conj	_	_

```

</details>

</details>
