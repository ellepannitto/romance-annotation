# `acl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/acl.html)

## UD General Definition

**`acl`** — *clausal modifier of noun (adnominal clause)* ([UD General ↗](https://universaldependencies.org/u/dep/acl.html))

> `acl` stands for finite and non-finite clauses that modify a nominal.  The `acl` relation 
> contrasts with the `advcl` relation, which is used for adverbial clauses
> that modify a predicate. The head of the `acl` relation is the noun
> that is modified, and the dependent is the head of the clause that
> modifies the noun.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/acl), [`fr`](/languages/fr/dep/acl), [`it`](/languages/it/dep/acl), [`pt`](/languages/pt/dep/acl), [`ro`](/languages/ro/dep/acl), [`fro`](/languages/fro/dep/acl)

No dedicated `dep/acl.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | clausal modifier of noun | 87 | 2 | [`es/dep/acl`](/languages/es/dep/acl) |
| **French** | `fr` | Tier 1 | clausal modifier of noun | 272 | 7 | [`fr/dep/acl`](/languages/fr/dep/acl) |
| **Italian** | `it` | Tier 1 | clausal modifier of noun | 303 | 10 | [`it/dep/acl`](/languages/it/dep/acl) |
| **Portuguese** | `pt` | Tier 1 | clausal modifier of noun (adjectival clause) | 147 | 3 | [`pt/dep/acl`](/languages/pt/dep/acl) |
| **Romanian** | `ro` | Tier 1 | clausal modifier of noun | 134 | 4 | [`ro/dep/acl`](/languages/ro/dep/acl) |
| **Old French** | `fro` | Tier 3 | clausal modifier of noun | 549 | 4 | [`fro/dep/acl`](/languages/fro/dep/acl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/acl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/acl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 83 words</summary>

*Shortdef: clausal modifier of noun* · [Open original page](/languages/es/dep/acl)

`acl` is used for finite and non-finite clauses that modify a
noun. Note that in Spanish relative clauses get assigned a specific
relation [`acl:relcl`](https://universaldependencies.org/languages/es/dep/acl), a subtype of `acl`.

```sdparse
una buena opción a tener en cuenta \n a good option to take into account
acl(opción, tener)
acl(option, take)
```

```sdparse
una localidad situada en la región de Alta Normandía \n a location situated in the region of Upper Normandy
acl(localidad, situada)
acl(location, situated)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 262 words</summary>

*Shortdef: clausal modifier of noun* · [Open original page](/languages/fr/dep/acl)

`acl` is used for finite and non-finite clauses that modify a noun, including cases of secondary predication.
Note that in French relative clauses get assigned a specific relation [`acl:relcl`](https://universaldependencies.org/languages/fr/dep/acl-relcl), a subtype of `acl`.

Non-relative clausal dependents of nouns are limited to complement clauses with a subset of nouns like *fait (fact)*.
We analyze them as `acl` (parallel to the analysis of this class as "content clauses" in Huddleston and Pullum 2002).

```sdparse
Comment est-ce que cela peut être réconcilié avec le fait que beaucoup de mariages cassent ? \n How can that be reconciled with the fact that many marriages break up?
acl(fait, cassent)
```

```sdparse
Une photo de ce qui s'est passé \n A picture of what happens
acl(photo, passé)
```

```sdparse
Un culte nourri d'influences d'anciens mythes \n A cult nourrished with influences from old myths
acl(culte, nourri)
```


The `acl` relation is also used for secondary predicates modifying a nominal:

```sdparse
Il quitta la pièce pleurant . \n He left the room crying .
acl(Il, pleurant)
```

Some examples of the `acl` relation in **UD_French-Spoken**:

```sdparse
on va donc avoir nos regards braqués sur l'hémisphère sud \n so we will be focused on the southern hemisphere
acl(regards, braqués)
```

```sdparse
la difficulté à vivre \n a difficulty to live with
acl(difficulté,vivre)
mark(vivre,à)
```

```sdparse
j'avais de la chance d' avoir des enfants qui travaillaient \n I was lucky to have children who were working
acl(chance,avoir)
mark(avoir,d')
```

N.B.: For cleft sentences **UD_French-Spoken** uses a subrelation of `acl`: the `acl:cleft` relation.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 291 words</summary>

*Shortdef: clausal modifier of noun* · [Open original page](/languages/it/dep/acl)

`acl` is used for dependent finite and non-finite clauses that modify a nominal (either a noun or a pronoun). The head of the `acl` relation is the noun/pronoun that is modified, and the dependent is the head of the clause that modifies the noun/pronoun: it can be the verb itself or an adjective part of a verbal predicate. 

`acl` is used in the following cases:

* participial modifiers of nouns 

```sdparse
Commossa/VERB[Tense:Past|VerbForm=Part] , Fiona/PROPN May/PROPN ha/AUX parlato/VERB
acl(Fiona, Commossa)
nsubj(parlato, Fiona)
name(Fiona, May)
aux(parlato, ha)
```
```sdparse
Due persone/NOUN armate/VERB[Tense:Past|VerbForm=Part] di pistola
acl(persone, armate)
```
```sdparse
Gli altri/PRON indicati/VERB[Tense:Past|VerbForm=Part] dalla legge . 
acl(altri, indicati)
```

* finite and non finite clausal complements of nouns like *fatto* (fact), *volta* (time), *bisogno* (need), *modo* (way).

```sdparse
il fatto che Gianni faccia/VERB[VerbForm=Fin] l' attore
acl(fatto, faccia)
```
```sdparse
Ha bisogno di vedere/VERB[VerbForm=Inf] cambiamenti concreti subito . 
acl(bisogno, vedere)
```
```sdparse
Ogni volta che fai/VERB[VerbForm=Fin] la doccia . 
acl(volta, fai)
```
```sdparse
in modo che la loro applicazione porti/VERB[VerbForm=Fin] all' eliminazione della disuguaglianza . 
acl(modo, porti)
```

* infinitival modifiers of nouns or pronouns

```sdparse
non è il caso/NOUN di pensare/VERB[VerbForm=Inf] 
acl(caso, pensare)
```
```sdparse
quello/PRON di agevolare/VERB[VerbForm=Inf]  l' accesso
acl(quello, agevolare)
```

* cases of secondary predication for non-core argument of a clausal predicate. For more on that and secondary predication of core arguments see the [`xcomp`](https://universaldependencies.org/languages/it/dep/xcomp) relation.

```sdparse
Sono stati ritrovati sani e salvi cinque americani .
acl(ritrovati, sani)
cc(sani, e)
conj(sani, salvi)
```

* relative clauses. See [`acl:relcl`](https://universaldependencies.org/languages/it/dep/acl-relcl).

In Italian relative clauses get assigned a specific relation [`acl:relcl`](https://universaldependencies.org/languages/it/dep/acl-relcl), a specification of <code>acl</code>. Also note that the <code>acl</code> relation contrasts with the [`advcl`](https://universaldependencies.org/languages/it/dep/advcl) relation, which is used for adverbial clauses that modify a predicate.

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 144 words</summary>

*Shortdef: clausal modifier of noun (adjectival clause)* · [Open original page](/languages/pt/dep/acl)

`acl` stands for finite and non-finite clauses that modify a nominal.
The `acl` relation contrasts with the [`advcl`](https://universaldependencies.org/languages/pt/dep/advcl) relation, which is
used for adverbial clauses that modify a predicate. The head of the
`acl` relation is the noun that is modified, and the dependent is the
head of the clause that modifies the noun.

In Portuguese, there are also 2 other language-specific subtypes of
`acl`: `acl:part`, `acl:relcl`.

Examples:

```sdparse
Uma defesa bem parecida com aquela de Lula, no começo das denúncias contra José Paulo Bisol.
acl(defesa, parecida)
```

```sdparse
O caso nasceu de uma "vendetta", obra de um certo Francesco Farina, dono do Modena, um time rebaixado à 3ª divisão.
acl(time, rebaixado)
```

```sdparse
A Liga de Assistência e Recuperação, órgão ligado à Prefeitura de Salvador, está desenvolvendo um projeto.
acl(orgão, ligado)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 128 words</summary>

*Shortdef: clausal modifier of noun* · [Open original page](/languages/ro/dep/acl)

`acl` stands for finite and non-finite clauses that modify a nominal.

```sdparse
Mă impresionează un copil plângând . \n Me impresses a child crying. (A crying child impresses me.)
acl(copil, plângând)
```

```sdparse
Am închis fereastra deschisă de Ion . \n Have-I closed window-the opened by John. (I closed the window opened by John.)
acl(fereastra, deschisă)
```

```sdparse
L-a ajutat un prieten care locuiește la Paris . \n Him-has helped a friend who lives at Paris. (A friend who lives in Paris helped him.)
acl(prieten, locuiește)
```

```sdparse
Dorința să trăiască l-a ajutat să învingă boala . \n Desire-the SĂ live him-has helped SĂ defeat disease-the. (The desire to live helped him to defeat the desease.)
acl(Dorința, trăiască)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 523 words</summary>

*Shortdef: clausal modifier of noun* · [Open original page](/languages/fro/dep/acl)

`acl` stands for finite and non-finite clauses that modify a nominal.

It is the case for some kind of secondary predication, or attributive structure.

```conllu
**visual-style 7 8 acl	color:blue**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
**visual-style 8	bgColor:blue**
**visual-style 8	fgColor:white**
1	Clers	_	ADJ	ADJqua	_	0	root	_	_
2	est	_	VERB	VERcjg	_	1	cop	_	_
3	li	_	DET	DETdef	_	4	det	_	_
4	jurz	_	NOUN	NOMcom	_	1	nsubj	_	_
5	e	_	CCONJ	CONcoo	_	7	cc	_	_
6	li	_	DET	DETdef	_	7	det	_	_
7	soleilz	_	NOUN	NOMcom	_	4	conj	_	_
8	luisant	_	VERB	VERppa	_	7	acl	_	_

```

```conllu
**visual-style 6 11 acl	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 11	bgColor:blue**
**visual-style 11	fgColor:white**
1	desuz	_	ADP	PRE	_	3	case	_	_
2	un	_	DET	DETndf	_	3	det	_	_
3	arbres	_	NOUN	NOMcom	_	8	obl	_	_
4	bel	_	ADJ	ADJqua	_	3	amod	_	_
5	Quatre	_	DET	DETcar	_	6	nummod	_	_
6	perruns	_	NOUN	NOMcom	_	8	obj	_	_
7	i	_	ADV	PROadv	_	8	obl	_	_
8	ad	_	VERB	VERcjg	_	0	root	_	_
9	de	_	ADP	PRE	_	10	case	_	_
10	marbre	_	NOUN	NOMcom	_	11	obl	_	_
11	faiz	_	VERB	VERppe	_	6	acl	_	_

```

Old French uses a language-particular subtype `acl:relcl` for the traditional class of relative clauses. 

```conllu
**visual-style 3 6 acl:relcl	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
1	Par	_	ADP	PRE	_	3	case	_	_
2	.XX.	_	DET	DETcar	_	3	nummod	_	_
3	hostages	_	NOUN	NOMcom	_	12	obl	_	_
4	que	_	PRON	PROrel	_	6	obj	_	_
5	li	_	PRON	PROper	_	6	iobj	_	_
6	enveiereiz	_	VERB	VERcjg	_	3	acl:relcl	_	_
7	En	_	ADP	PRE	_	9	case	_	_
8	dulce	_	ADJ	ADJqua	_	9	amod	_	_
9	France	_	PROPN	NOMpro	_	12	obl	_	_
10	s'	_	PRON	PROper	_	12	expl	_	_
11	en	_	ADV	PROadv	_	12	obl	_	_
12	repairerat	_	VERB	VERcjg	_	0	root	_	_
13	li	_	DET	DETdef	_	14	det	_	_
14	reis	_	NOUN	NOMcom	_	12	nsubj	_	_

```

```conllu
**visual-style 4 7 acl:relcl	color:blue**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Vient	_	VERB	VERcjg	_	0	root	_	_
2	a	_	ADP	PRE	_	4	case	_	_
3	son	_	DET	DETpos	_	4	det	_	_
4	mestre	_	NOUN	NOMcom	_	1	obl	_	_
5	qui	_	PRON	PROrel	_	7	nsubj	_	_
6	l'	_	PRON	PROper	_ 7	obj	_	_
7	atent	_	VERB	VERcjg	_	4	acl:relcl	_	_

```

</details>

</details>
