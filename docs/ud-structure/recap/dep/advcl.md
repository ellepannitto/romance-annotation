# `advcl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/advcl.html)

## UD General Definition

**`advcl`** — *adverbial clause modifier* ([UD General ↗](https://universaldependencies.org/u/dep/advcl.html))

> An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.),
> as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose
> clause, etc. The dependent must be clausal (or else it is an `advmod`) and the dependent is the main predicate of the clause.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q14-xcomp-vs-advcl">14. Subordination: xcomp vs. advcl, advcl:pred, and acl:inf</a></li></ul></div>

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/advcl), [`fr`](/languages/fr/dep/advcl), [`it`](/languages/it/dep/advcl), [`pt`](/languages/pt/dep/advcl), [`ro`](/languages/ro/dep/advcl), [`fro`](/languages/fro/dep/advcl)

No dedicated `dep/advcl.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | adverbial clause modifier | 102 | 3 | [`es/dep/advcl`](/languages/es/dep/advcl) |
| **French** | `fr` | Tier 1 | adverbial clause modifier | 185 | 4 | [`fr/dep/advcl`](/languages/fr/dep/advcl) |
| **Italian** | `it` | Tier 1 | adverbial clause modifier | 150 | 4 | [`it/dep/advcl`](/languages/it/dep/advcl) |
| **Portuguese** | `pt` | Tier 1 | adverbial clause modifier | 189 | 2 | [`pt/dep/advcl`](/languages/pt/dep/advcl) |
| **Romanian** | `ro` | Tier 1 | adverbial clause modifier | 136 | 2 | [`ro/dep/advcl`](/languages/ro/dep/advcl) |
| **Old French** | `fro` | Tier 3 | adverbial clause modifier | 376 | 3 | [`fro/dep/advcl`](/languages/fro/dep/advcl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/advcl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/advcl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 96 words</summary>

*Shortdef: adverbial clause modifier* · [Open original page](/languages/es/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc. The dependent must be clausal (or else it is an advmod) and the dependent is the main predicate of the clause.

```sdparse
Me vió mientras lavaba los platos.
advcl(vió, lavaba)
```
```sdparse
Le habló para crear una cuenta
advcl(habló, crear)
```
```sdparse
Estaba cansado cuando lo vi
advcl(cansado, vi)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 178 words</summary>

*Shortdef: adverbial clause modifier* · [Open original page](/languages/fr/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier not as a core complement.
This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc.
The dependent must be clausal (or else it is an [`advmod`](https://universaldependencies.org/languages/fr/dep/advmod)) and the dependent is the main predicate of the clause.

```sdparse
L'accident s'est produit quand il faisait noir \n The accident happened when it was dark
advcl(produit, faisait)
```

```sdparse
Il faut venir tôt pour avoir de la place \n One needs to get there early to have a seat
advcl(venir, avoir)
```

Here are some examples from **UD_French-Spoken**:

```sdparse
ils ont fait médecine parce que euh ça va être un métier stable \n they studied medecine because uh it's gonna be a steady job
advcl(fait, va)
```

```sdparse
ça donne un aspect plus moderne quand même si tu mets le tissu tout autour \n it gives a more modern look if you put the fabric all around
advcl(donne, mets)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 143 words</summary>

*Shortdef: adverbial clause modifier* · [Open original page](/languages/it/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier, not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc. The dependent must be clausal (otherwise it is an <code>advmod</code>) and the dependent is the main predicate of the clause (a verbal predicate or a noun if the verb is omitted).

`advcl` covers the following typology of cases:

* participial modifiers

```sdparse
Muore folgorata/VERB[VerbForm=Part] sotto la doccia
advcl(Muore, folgorata)
```

* finite clausal modifiers

```sdparse
Quando lui muore/VERB[VerbForm=Fin] l' azienda sbanda paurosamente
advcl(sbanda, muore)
```

* infinitival modifiers

```sdparse
Mi fecero pagare gli hezbollah per liberare/VERB[VerbForm=Inf] due ostaggi
advcl(pagare, liberare)
```

* gerundival modifiers

```sdparse
risolvere i problemi di approvvigionamento alimentare acquistando/VERB[VerbForm=Ger] una fazenda
advcl(risolvere, acquistando)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 184 words</summary>

*Shortdef: adverbial clause modifier* · [Open original page](/languages/pt/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or
other predicate (adjective, etc.), as a modifier not as a core
complement. This includes things such as a temporal clause,
consequence, conditional clause, purpose clause, etc. The dependent
must be clausal (or else it is an [`advmod`](https://universaldependencies.org/languages/pt/dep/advmod)) and the dependent is the
main predicate of the clause.

```sdparse
Na Vila, quando recebo a bola, tenho que ficar olhando sua trajetória, para não ser surpreendido.

advcl(recebo, olhando)  (temporal clause)
advcl(surpreendido, olhando)  (purpose clause)
```

```sdparse
Eles tiveram que fazer isso se os escravos fossem superiores em qualidades que os próprios brancos valorizavam, onde estaria a justificativa moral para mantê-los escravizados?

advcl(superiores, tiveram) (conditional clause)
```

Note in the example above, that the `advcl` relation holds between an
`ADJ` and a `VERB`, since the head of the adverbial clause ("se os
escravos fossem superiores em qualidades que os próprios brancos
valoriavam") is "superiores", as the verb to be ("fossem") holds a
`cop` relation and therefore it is not the head (the main predicate)
of the clause.

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 131 words</summary>

*Shortdef: adverbial clause modifier* · [Open original page](/languages/ro/dep/advcl)

An adverbial clause modifier is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc. The dependent must be clausal (or else it is an advmod) and the dependent is the main predicate of the clause.

```sdparse
Sunt bucuros pentru că am luat examenul . \n Am glad because have-I passed exam-the. (I am glad because I passed the exam.)
advcl(bucuros, luat)
```

```sdparse
Ajungând la birou, a observat că îi lipsește cheia . \n Arriving at office, has noticed that to-him lacks key-the . (When arriving at the office, he noticed that didn't have the key.)
advcl(observat, Ajungând)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 355 words</summary>

*Shortdef: adverbial clause modifier* · [Open original page](/languages/fro/dep/advcl)

An adverbial clause modifier (`advcl`) is a clause which modifies a verb or other predicate (adjective, etc.), as a modifier not as a core complement. This includes things such as a temporal clause, consequence, conditional clause, purpose clause, etc. The dependent must be clausal and the dependent is the main predicate of the clause.

```conllu
**visual-style 7 5 advcl	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	se	_	SCONJ	CONsub	_	5	mark	_	_
2	j'	_	PRON	PROper	_	5	nsubj	_	_
3	ai	_	VERB	VERcjg	_	5	aux	_	_
4	or	_	ADV	ADVgen	_	5	advmod	_	_
5	perdu	_	VERB	VERppe	_	7	advcl	_	_
6	je	_	PRON	PROper	_	7	nsubj	_	_
7	gaaignerai	_	VERB	VERcjg	_	0	root	_	_
8	une	_	DET	DETndf	_	10	det	_	_
9	autre	_	ADJ	ADJind	_	10	amod	_	_
10	fois	_	NOUN	NOMcom	_	7	obl	_	_

```

```conllu
**visual-style 5 6 advcl	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
1	car	_	CCONJ	CONcoo	_	5	cc:nc	_	_
2	ja	_	ADV	ADVgen	_	5	advmod	_	_
3	s'	_	PRON	PROper	_	5	expl	_	_
4	en	_	ADV	PROadv	_	5	obl	_	_
5	fuient	_	VERB	VERcjg	_	0	root	_	_
6	ferant	_	VERB	VERppa	_	5	advcl	_	_

```

Typical structure in Old French :

```conllu
**visual-style 1 4 advcl	color:blue**
**visual-style 1	bgColor:blue**
**visual-style 1	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Fait	_	VERB	VERcjg	_	0	root	_	_
2	sun	_	DET	DETpos	_	3	det	_	_
3	eslais	_	NOUN	NOMcom	_	1	obj	_	_
4	veant	_	VERB	VERppa	_	1	advcl	_	_
5	cent	_	DET	DETcar	_	6	nummod	_	_
6	mil	_	DET	DETcar	_	7	nummod	_	_
7	humes	_	NOUN	NOMcom	_	4	nsubj	_	_

```

</details>

</details>
