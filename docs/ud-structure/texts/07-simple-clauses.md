<!-- Editable language-specific documentation texts for: 2.2. Simple clauses -->
<!-- Add inline notes anywhere on their own line using: @NoteYourName: your comment -->
<!-- Example: @NoteLudovica: this section is useless because it's not language-specific -->

## Catalan (`ca`)

**Source: `index.md` — Core Arguments, Oblique Arguments and Adjuncts** ([open full Catalan docs](/languages/ca/))

* The dominant word order in Catalan is SVO, but other word orders, especially SOV and OVS, are also possible.
* Nominal subject ([`nsubj`](https://universaldependencies.org/u/dep/nsubj.html)) is a bare noun phrase without preposition.
  If it is a personal pronoun, it must be in the nominative form
  (note however that Catalan is a pro-drop language, where pronominal subjects can be omitted).
  It typically occurs preverbally, but it can occur after the verb as well.
  The morphology of a finite verb (or auxiliary) cross-references the person and number of its subject.
* Direct nominal object ([`obj`](https://universaldependencies.org/u/dep/obj.html)) is either a bare noun phrase
  or a personal pronoun in the accusative form.
  * The accusative pronoun is a clitic and its position in the word order is fixed. With finite verbs in indicative
    or subjunctive, it occurs immediately before the verb and is written as a separate word. With imperatives,
    infinitives and gerunds, it occurs immediately after the verb (or after a dative clitic, if both are present),
    and is written together with the verb as one multiword token; we still treat it as a separate syntactic word.
  * The accusative clitic may occur even together with the object noun; this construction is called clitic doubling.
    Both the noun and the clitic are attached directly to the verb. However, the clitic is labeled as the object
    only if the noun is absent. In case of clitic doubling, the noun is attached as [`obj`](https://universaldependencies.org/u/dep/obj.html) and the clitic as [`expl`](https://universaldependencies.org/u/dep/expl.html)
    (expletive).
* The term ‘indirect object’ is traditionally used in Catalan grammar for the argument that represents the
  recipient or beneficiary of an action. However, these participants are not core arguments (they use oblique
  marking, either a preposition or a dative pronoun), hence they cannot be called indirect objects in UD
  and the relation [`iobj`](https://universaldependencies.org/u/dep/iobj.html) has no use in Catalan. To distinguish them from temporal and local adjuncts, we
  use the relation [`obl:arg`](https://universaldependencies.org/u/dep/obl.html) for the recipients.

```conllu
****
text = En Jordi va matar el drac.
****
text_en = George killed the dragon.
1	En	en	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	Jordi	Jordi	PROPN	_	Gender=Masc|Number=Sing	4	nsubj	_	Gloss=George
3	va	anar	AUX	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=PAST
4	matar	matar	VERB	_	VerbForm=Inf	0	root	_	Gloss=kill
5	el	el	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	6	det	_	Gloss=the
6	drac	drac	NOUN	_	Gender=Masc|Number=Sing	4	obj	_	Gloss=dragon|SpaceAfter=No
7	.	.	PUNCT	_	_	4	punct	_	_

```

```conllu
****
text = En Jordi el va matar.
****
text_en = George killed it.
1	En	en	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	Jordi	Jordi	PROPN	_	Gender=Masc|Number=Sing	5	nsubj	_	Gloss=George
3	el	ell	PRON	_	Case=Acc|Gender=Masc|Number=Sing|Person=3|PronType=Prs	5	obj	_	Gloss=him
4	va	anar	AUX	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	5	aux	_	Gloss=PAST
5	matar	matar	VERB	_	VerbForm=Inf	0	root	_	Gloss=kill|SpaceAfter=No
6	.	.	PUNCT	_	_	5	punct	_	_

```

```conllu
****
text = Els perjudicis els pateixen els compradors.
****
text_en = Damages are borne by the buyers.
1	Els	el	DET	_	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	2	det	_	Gloss=the
2	perjudicis	perjudici	NOUN	_	Gender=Masc|Number=Plur	4	obj	_	Gloss=damages
3	els	ell	PRON	_	Case=Acc|Number=Plur|Person=3|PronType=Prs	4	expl	_	Gloss=them
4	pateixen	patir	VERB	_	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	0	root	_	Gloss=suffer|SpaceAfter=No
5	els	el	DET	_	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	6	det	_	Gloss=the
6	compradors	comprador	NOUN	_	Gender=Masc|Number=Plur	4	nsubj	_	Gloss=buyers|SpaceAfter=No
7	.	.	PUNCT	_	_	4	punct	_	_

```

```conllu
****
text = En Pere va regalar un llibre a la Maria.
****
text_en = Pere gave a book to Maria.
1	En	en	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	Pere	Pere	PROPN	_	Gender=Masc|Number=Sing	4	nsubj	_	Gloss=Pere
3	va	anar	AUX	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=PAST
4	regalar	regalar	VERB	_	VerbForm=Inf	0	root	_	Gloss=give
5	un	un	DET	_	Definite=Ind|Gender=Masc|Number=Sing|PronType=Art	6	det	_	Gloss=a
6	llibre	llibre	NOUN	_	Gender=Masc|Number=Sing	4	obj	_	Gloss=book
7	a	a	ADP	_	_	9	case	_	Gloss=to
8	la	el	DET	_	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	9	det	_	Gloss=the
9	Maria	Maria	PROPN	_	Gender=Fem|Number=Sing	4	obl:arg	_	Gloss=Maria|SpaceAfter=No
10	.	.	PUNCT	_	_	4	punct	_	_

```

```conllu
****
text = En Pere li va regalar un llibre.
****
text_en = Pere gave her a book.
1	En	en	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	Pere	Pere	PROPN	_	Gender=Masc|Number=Sing	5	nsubj	_	Gloss=Pere
3	li	ell	PRON	_	Case=Dat|Number=Sing|Person=3|PronType=Prs	5	obl:arg	_	Gloss=her
4	va	anar	AUX	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	5	aux	_	Gloss=PAST
5	regalar	regalar	VERB	_	VerbForm=Inf	0	root	_	Gloss=give
6	un	un	DET	_	Definite=Ind|Gender=Masc|Number=Sing|PronType=Art	7	det	_	Gloss=a
7	llibre	llibre	NOUN	_	Gender=Masc|Number=Sing	5	obj	_	Gloss=book|SpaceAfter=No
8	.	.	PUNCT	_	_	5	punct	_	_

```

* Extra attention has to be paid to the reflexive pronoun _es_. It can function as:
  * Core object ([`obj`](https://universaldependencies.org/u/dep/obj.html)): _<b>es</b> va veure al mirall_ “he sighted himself in the mirror.”
  * Reciprocal core objects (`obj`): _<b>es</b> van besar_ “they kissed each other.”
  * Reflexive passive ([`expl:pass`](https://universaldependencies.org/u/dep/expl.html)): _<b>s'</b>ha ofert una atenció psicològica a les persones afectades_ “psychological attention has been offered to the people affected” (lit.  “offered itself”).
  * Inherently reflexive verb, cannot exist without the reflexive clitic, and the clitic cannot be substituted by an irreflexive pronoun
    or a noun phrase. In many cases, an irreflexive counterpart of the verb actually exists but its meaning is different because it
    denotes a different action performed by the agent.
    In accord with the current UD guidelines, we label the relation
    between the verb and the clitic as [`expl:pv`](https://universaldependencies.org/u/dep/expl.html), not `compound`. Example: _<b>es</b> tracta d'una immigració_ “the matter is immigration;”
    _<b>s'</b>havia de riure_ “he had to laugh.”
* In passive clauses, the subject is labeled with [`nsubj:pass`](https://universaldependencies.org/u/dep/nsubj.html) or [`csubj:pass`](https://universaldependencies.org/u/dep/csubj.html), respectively.
  * The auxiliary verb in periphrastic passive is labeled [`aux:pass`](https://universaldependencies.org/u/dep/aux.html).

**Source: `index.md` — Non-verbal Clauses** ([open full Catalan docs](/languages/ca/))

* The copula verbs _ser_ and _estar_ (be) are used in equational, attributional, locative, possessive and benefactory nonverbal clauses.

## Spanish (`es`)

**Source: `index.md` — Core Arguments, Oblique Arguments and Adjuncts** ([open full Spanish docs](/languages/es/))

* The dominant word order in Spanish is SVO, but other word orders, especially OVS and SOV, are also possible.
* Nominal subject ([`nsubj`](https://universaldependencies.org/languages/es/dep/nsubj)) is a bare noun phrase without preposition.
  If it is a personal pronoun, it must be in the nominative form
  (note however that Spanish is a pro-drop language, where pronominal subjects can be omitted).
  It typically occurs preverbally, but it can occur after the verb as well.
  The morphology of a finite verb (or auxiliary) cross-references the person and number of its subject.
* Direct nominal object ([`obj`](https://universaldependencies.org/languages/es/dep/obj)) is either a bare noun phrase (for inanimate objects)
  or a prepositional phrase with the preposition _a_ (for animate objects)
  or a personal pronoun in the accusative form.
  Note that the preposition _a_ is otherwise used to mark a range of oblique dependents.
  A nominal with that preposition counts as a core argument only if it is animate and it can be substituted by
  an accusative third-person pronoun _(lo, la, los, las)._ If it would be substituted by a dative pronoun _(le, les)_
  in the context of the given verb, then it is not core, it is oblique.
  * The accusative pronoun is a clitic and its position in the word order is fixed. With finite verbs in indicative
    or subjunctive, it occurs immediately before the verb and is written as a separate word. With imperatives,
    infinitives and gerunds, it occurs immediately after the verb (or after a dative clitic, if both are present),
    and is written together with the verb as one multiword token; we still treat it as a separate syntactic word.
  * The accusative clitic may occur together with the full nominal if the full nominal is brought to the front to set
    the topic of the clause. In such constructions, the fronted object is attached via the [`dislocated`](https://universaldependencies.org/languages/es/dep/dislocated) relation
    and the accusative clitic keeps the [`obj`](https://universaldependencies.org/languages/es/dep/obj) relation.
  * A different construction is clitic doubling, where the object is not fronted but it is still represented both
    by the clitic and by the full nominal (as in _Pedro la ayudaba a ella_). In this construction, the clitic
    receives the [`expl`](https://universaldependencies.org/u/dep/expl.html) relation and the full nominal is attached as [`obj`](https://universaldependencies.org/languages/es/dep/obj). (Cf. with clitic doubling for
    beneficiaries, which is described below.)
* The term ‘indirect object’ is traditionally used in Spanish grammar for the argument that represents the
  recipient or beneficiary of an action. However, these participants are not core arguments (they use oblique
  marking, either a preposition or a dative pronoun), hence they cannot be called indirect objects in UD
  and the relation [`iobj`](https://universaldependencies.org/languages/es/dep/iobj) has no use in Spanish. To distinguish them from temporal and local adjuncts, we
  use the relation [`obl:arg`](https://universaldependencies.org/u/dep/obl.html) for the recipients.
  * The dative clitic may occur together with the full nominal denoting the recipient (as in _Pedro le dio un libro
    a María_). This construction is called clitic doubling. Both the noun and the clitic are attached directly to the
    verb. However, to respect the fact that they denote one argument and not two, only the full nominal is attached
    as [`obl:arg`](https://universaldependencies.org/u/dep/obl.html) and the clitic as [`expl`](https://universaldependencies.org/u/dep/expl.html) (expletive). If either of them occurs without the other, it gets the
    `obl:arg` relation.
  * Under certain circumstances, the dative pronoun _le_ may be used instead of the accusative pronoun _lo_
    to denote the direct object. This is called _leísmo_ ([Erichsen, Gerald. "Leísmo and the Use of 'Le' in Spanish."
    ThoughtCo, Apr. 5, 2023](https://www.thoughtco.com/leismo-and-related-variations-3079360)). The UD annotation
    does not distinguish these cases from the standard usage of dative pronouns. They are still tagged as
    `Case=Dat` and their dependency is `obl:arg`, not `obj`, despite the fact that _leísmo_ can occur also with
    primary transitive verbs (e.g. in Spanish PUD: _la Revolución <b>le</b> derrocó en 1879_ “the Revolution overthrew
    him in 1879”).

```conllu
****
text = Jorge mató al dragón.
****
text_en = George killed the dragon.
1	Jorge	Jorge	PROPN	_	Gender=Masc|Number=Sing	2	nsubj	_	Gloss=George
2	mató	matar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Past|VerbForm=Fin	0	root	_	Gloss=killed
3-4	al	_	_	_	_	_	_	_	_
3	a	a	ADP	_	_	5	case	_	Gloss=to
4	el	el	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	5	det	_	Gloss=the
5	dragón	dragón	NOUN	_	Gender=Masc|Number=Sing	2	obj	_	Gloss=dragon|SpaceAfter=No
6	.	.	PUNCT	_	_	2	punct	_	_

```

```conllu
****
text = Jorge lo mató.
****
text_en = George killed it.
1	Jorge	Jorge	PROPN	_	Gender=Masc|Number=Sing	3	nsubj	_	Gloss=George
2	lo	él	PRON	_	Case=Acc|Gender=Masc|Number=Sing|Person=3|PronType=Prs	3	obj	_	Gloss=him
3	mató	matar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Past|VerbForm=Fin	0	root	_	Gloss=killed|SpaceAfter=No
4	.	.	PUNCT	_	_	3	punct	_	_

```

```conllu
****
text = El límite sur lo forma la costa.
****
text_en = The southern border is formed by the coast.
1	El	el	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	límite	límite	NOUN	_	Gender=Masc|Number=Sing	5	dislocated	_	Gloss=border
3	sur	sur	NOUN	_	Gender=Masc|Number=Sing	2	nmod	_	Gloss=south
4	lo	él	PRON	_	Case=Acc|Gender=Masc|Number=Sing|Person=3|PronType=Prs	5	obj	_	Gloss=him
5	forma	formar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	0	root	_	Gloss=forms|SpaceAfter=No
6	la	el	DET	_	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	7	det	_	Gloss=the
7	costa	costa	NOUN	_	Gender=Fem|Number=Sing	5	nsubj	_	Gloss=coast|SpaceAfter=No
8	.	.	PUNCT	_	_	5	punct	_	_

```

```conllu
****
text = Pedro la ayudaba a ella.
****
text_en = Pedro helped her.
1	Pedro	Pedro	PROPN	_	Gender=Masc|Number=Sing	3	nsubj	_	Gloss=Pedro
2	la	él	PRON	_	Case=Acc|Gender=Fem|Number=Sing|Person=3|PronType=Prs	3	expl	_	Gloss=her
3	ayudaba	ayudar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Imp|VerbForm=Fin	0	root	_	Gloss=helped
4	a	a	ADP	_	_	5	case	_	Gloss=to
5	ella	él	PRON	_	Case=Acc|Gender=Fem|Number=Sing|Person=3|PronType=Prs	3	obj	_	Gloss=her|SpaceAfter=No
6	.	.	PUNCT	_	_	3	punct	_	_

```

```conllu
****
text = Mi padre no alquilará su tierra a los irlandeses.
****
text_en = My father won't rent his land to the Irish.
1	Mi	mi	DET	_	Number=Sing|Number[psor]=Sing|Person=1|Poss=Yes|PronType=Prs	2	det	_	Gloss=my
2	padre	padre	NOUN	_	Gender=Masc|Number=Sing	4	nsubj	_	Gloss=father
3	no	no	PART	_	Polarity=Neg	4	advmod	_	Gloss=not
4	alquilará	alquilar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Fut|VerbForm=Fin	0	root	_	Gloss=will.rent
5	su	su	DET	_	Number=Sing|Person=3|Poss=Yes|PronType=Prs	6	det	_	Gloss=his
6	tierra	tierra	NOUN	_	Gender=Fem|Number=Sing	4	obj	_	Gloss=land
7	a	a	ADP	_	_	9	case	_	Gloss=to
8	los	el	DET	_	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	9	det	_	Gloss=the
9	irlandeses	irlandés	NOUN	_	Gender=Masc|Number=Plur	4	obl:arg	_	Gloss=Irish|SpaceAfter=No
10	.	.	PUNCT	_	_	4	punct	_	_

```

```conllu
****
text = Mi padre no les alquilará su tierra.
****
text_en = My father won't rent his land to them.
1	Mi	mi	DET	_	Number=Sing|Number[psor]=Sing|Person=1|Poss=Yes|PronType=Prs	2	det	_	Gloss=my
2	padre	padre	NOUN	_	Gender=Masc|Number=Sing	5	nsubj	_	Gloss=father
3	no	no	PART	_	Polarity=Neg	5	advmod	_	Gloss=not
4	les	él	PRON	_	Case=Dat|Number=Plur|Person=3|PronType=Prs	5	obl:arg	_	Gloss=them
5	alquilará	alquilar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Fut|VerbForm=Fin	0	root	_	Gloss=will.rent
6	su	su	DET	_	Number=Sing|Person=3|Poss=Yes|PronType=Prs	7	det	_	Gloss=his
7	tierra	tierra	NOUN	_	Gender=Fem|Number=Sing	5	obj	_	Gloss=land|SpaceAfter=No
8	.	.	PUNCT	_	_	5	punct	_	_

```

```conllu
****
text = Pedro le dio un libro a María.
****
text_en = Pedro gave a book to María.
1	Pedro	Pedro	PROPN	_	Gender=Masc|Number=Sing	3	nsubj	_	Gloss=Pedro
2	le	él	PRON	_	Case=Dat|Number=Sing|Person=3|PronType=Prs	3	expl	_	Gloss=her
3	dio	dar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Past|VerbForm=Fin	0	root	_	Gloss=gave
4	un	un	DET	_	Definite=Ind|Gender=Masc|Number=Sing|PronType=Art	5	det	_	Gloss=a
5	libro	libro	NOUN	_	Gender=Masc|Number=Sing	3	obj	_	Gloss=book
6	a	a	ADP	_	_	7	case	_	Gloss=to
7	María	María	PROPN	_	Gender=Fem|Number=Sing	3	obl:arg	_	Gloss=María|SpaceAfter=No
8	.	.	PUNCT	_	_	3	punct	_	_

```

* Extra attention has to be paid to the reflexive pronoun _se_. It can function as:
  * Core object ([`obj`](https://universaldependencies.org/languages/es/dep/obj)): _él <b>se</b> vio en el espejo_ “he sighted himself in the mirror.”
  * Dative oblique argument ([`obl:arg`](https://universaldependencies.org/u/dep/obl.html)): _ella <b>se</b> dio un regalo_ “she gave herself a gift.”
  * Reciprocal core objects (`obj`): _<b>se</b> besaron_ “they kissed each other.”
  * Reflexive passive ([`expl:pass`](https://universaldependencies.org/u/dep/expl.html)): _<b>se</b> celebran los cien años del club_ “hundred years of the club are celebrated” (lit.  “celebrate themselves”);
    _<b>se</b> dice que la escribió en París_ “it is said that he wrote it in Paris.”
  * Inherently reflexive verb, cannot exist without the reflexive clitic, and the clitic cannot be substituted by an irreflexive pronoun
    or a noun phrase. In many cases, an irreflexive counterpart of the verb actually exists but its meaning is different because it
    denotes a different action performed by the agent.
    In accord with the current UD guidelines, we label the relation
    between the verb and the clitic as [`expl:pv`](https://universaldependencies.org/u/dep/expl.html), not `compound`. Example: _<b>se</b> trataba de un negocio nuevo_ “the matter is a new contract.”
    * _Arrepentirse_ “regret” is an example of an inherently reflexive verb: There is no _*arrepentir_. <!-- from Cristina's talk at ÚFAL Monday seminar in April 2023 -->
    * _Acordarse_ “remember” is an example where the reflexive morpheme carries derivation: The meaning has significantly shifted from the irreflexive _acordar_  “agree on”.
* In passive clauses, the subject is labeled with [`nsubj:pass`](https://universaldependencies.org/languages/es/dep/nsubj-pass) or [`csubj:pass`](https://universaldependencies.org/languages/es/dep/csubj-pass), respectively.
  * The auxiliary verb in periphrastic passive is labeled [`aux:pass`](https://universaldependencies.org/languages/es/dep/aux-pass).

**Source: `index.md` — Non-verbal Clauses** ([open full Spanish docs](/languages/es/))

* The copula verbs _ser_ and _estar_ (be) are used in equational, attributional, locative, possessive and benefactory nonverbal clauses.
  * Existential clauses use a different verb, _hay_ (be), and the entity whose existence is asserted is its object:
    _hay algo para comer_ “there is something to eat.”

**Dedicated `dep/` pages (7)**: [`aux:pass`](/languages/es/dep/aux-pass), [`aux`](/languages/es/dep/aux_), [`cop`](/languages/es/dep/cop), [`iobj`](/languages/es/dep/iobj), [`nsubj:pass`](/languages/es/dep/nsubj-pass), [`nsubj`](/languages/es/dep/nsubj), [`obj`](/languages/es/dep/obj)

## French (`fr`)

**Source: `index.md` — Core Arguments, Oblique Arguments and Adjuncts** ([open full French docs](/languages/fr/))

- The dominant word order in French is SVO, but other word orders are also possible.
- Nominal subject ([`nsubj`](https://universaldependencies.org/languages/fr/dep/nsubj)) is generally a bare noun phrase without preposition.
  If it is a personal pronoun, it must be in the nominative form.
  The morphology of a finite verb (or auxiliary) cross-references the person and number of its subject.
- Direct nominal object ([`obj`](https://universaldependencies.org/languages/fr/dep/obj)) is a bare noun phrase or a pronoun with accusative case.
  The accusative pronoun is a clitic and its position in the word order is fixed, the pronoun is before the verb (exept when `Mood=Imp`).
- The relation [`iobj`](https://universaldependencies.org/languages/fr/dep/iobj) is used for indirect object when they are pronoun and they come with no preposition.
- The relation [`obl`](https://universaldependencies.org/languages/fr/dep/obl) for oblique argument is given with subtype `arg` or `mod` in most treebanks (see table below).

**Dedicated `dep/` pages (16)**: [`aux:pass`](/languages/fr/dep/aux-pass), [`aux:tense`](/languages/fr/dep/aux-tense), [`aux`](/languages/fr/dep/aux_), [`cop`](/languages/fr/dep/cop), [`expl:comp`](/languages/fr/dep/expl-comp), [`expl:pass`](/languages/fr/dep/expl-pass), [`expl:subj`](/languages/fr/dep/expl-subj), [`expl`](/languages/fr/dep/expl), [`iobj`](/languages/fr/dep/iobj), [`nsubj:pass`](/languages/fr/dep/nsubj-pass), [`nsubj`](/languages/fr/dep/nsubj), [`obj`](/languages/fr/dep/obj), [`obl:agent`](/languages/fr/dep/obl-agent), [`obl:arg`](/languages/fr/dep/obl-arg), [`obl:mod`](/languages/fr/dep/obl-mod), [`obl`](/languages/fr/dep/obl)

## Italian (`it`)

**Dedicated `dep/` pages (16)**: [`advmod:neg`](/languages/it/dep/advmod-neg), [`aux:pass`](/languages/it/dep/aux-pass), [`aux`](/languages/it/dep/aux_), [`cop`](/languages/it/dep/cop), [`expl:impers`](/languages/it/dep/expl-impers), [`expl:pass`](/languages/it/dep/expl-pass), [`expl:poss`](/languages/it/dep/expl-poss), [`expl`](/languages/it/dep/expl), [`iobj`](/languages/it/dep/iobj), [`nsubj:outer`](/languages/it/dep/nsubj-outer), [`nsubj:pass`](/languages/it/dep/nsubj-pass), [`nsubj`](/languages/it/dep/nsubj), [`obj`](/languages/it/dep/obj), [`obl:agent`](/languages/it/dep/obl-agent), [`obl:tmod`](/languages/it/dep/obl-tmod), [`obl`](/languages/it/dep/obl)

## Portuguese (`pt`)

**Source: `index.md` — auxiliaries verbs** ([open full Portuguese docs](/languages/pt/))

TODO

**Dedicated `dep/` pages (10)**: [`aux:pass`](/languages/pt/dep/aux-pass), [`aux`](/languages/pt/dep/aux_), [`cop`](/languages/pt/dep/cop), [`expl:pass`](/languages/pt/dep/expl-pass), [`expl`](/languages/pt/dep/expl), [`iobj`](/languages/pt/dep/iobj), [`nsubj:pass`](/languages/pt/dep/nsubj-pass), [`nsubj`](/languages/pt/dep/nsubj), [`obj`](/languages/pt/dep/obj), [`obl`](/languages/pt/dep/obl)

## Romanian (`ro`)

**Source: `index.md` — Core Arguments, Oblique Arguments and Adjuncts** ([open full Romanian docs](/languages/ro/))

* Nominal subject ([`nsubj`](https://universaldependencies.org/languages/ro/dep/nsubj)) is a noun phrase in the nominative case, without preposition.
  * An infinitive verb may serve as the subject and is labeled as clausal subject, [`csubj`](https://universaldependencies.org/languages/ro/dep/csubj).
  * A finite subordinate clause may serve as the subject and is labeled `csubj`.
* For the purpose of UD the objects are divided to core objects, labeled [`obj`](https://universaldependencies.org/languages/ro/dep/obj) or [`iobj`](https://universaldependencies.org/languages/ro/dep/iobj), and oblique objects, labeled [`obl`](https://universaldependencies.org/u/dep/obl.html).
  * All prepositional objects are considered oblique.
  * Accusative objects of some verbs alternate with finite clausal complements, which are labeled [`ccomp`](https://universaldependencies.org/languages/ro/dep/ccomp).
  * If a verbal construction expands the `iobj`, it is labeled [`xcomp`](https://universaldependencies.org/u/dep/xcomp.html).
  * If a verb subcategorizes for two core objects, one of them accusative (or ccomp) and the other non-accusative,
    then the non-accusative object is labeled `iobj`. Core nominal objects in other situations are labeled just `obj`.
* Adjuncts are usually prepositional phrases, but they can be bare noun phrases as well. They are labeled `obl`.
* For the prepositional objects which cannot be omitted we used the label [`nmod:pmod`](https://universaldependencies.org/languages/ro/dep/nmod).
* This label is also used for the direct object which in Romanian language is preceded by the preposition _pe_
  to show that it names a person.
  * Temporal modifiers are annotated as: [`nmod:tmod`](https://universaldependencies.org/languages/ro/dep/nmod); [`advmod:tmod`](https://universaldependencies.org/languages/ro/dep/advmod-tmod) or [`advcl:tcl`](https://universaldependencies.org/languages/ro/dep/advcl-tcl).
* Extra attention has to be paid to clitic forms of pronouns (accusative) and (dative). They can function as:
  * Core objects with weak form can be (`obj` or `iobj`): or `expl` if the `obj`. `iobj` is named also by a noun or another pronoun.
  * The reflexive can be [`expl:pv`](https://universaldependencies.org/languages/ro/dep/expl), [`expl:impers`](https://universaldependencies.org/languages/ro/dep/expl), [`expl:poss`](https://universaldependencies.org/languages/ro/dep/expl-poss), [`expl:pass`](https://universaldependencies.org/languages/ro/dep/expl).
* In passive clauses (both reflexive and periphrastic passive), the subject is labeled with [`nsubj:pass`](https://universaldependencies.org/languages/ro/dep/nsubj-pass) or [`csubj:pass`](https://universaldependencies.org/languages/ro/dep/csubj-pass), respectively.
  * The auxiliary verb in periphrastic passive is labeled [`aux:pass`](https://universaldependencies.org/languages/ro/dep/aux-pass).
  * If the demoted agent is present, it has the form of a bare instrumental phrase and its relation is labeled [`nmod:agent`](https://universaldependencies.org/languages/ro/dep/nmod).

**Source: `index.md` — Non-verbal Clauses** ([open full Romanian docs](/languages/ro/))

* The copula verb _fi_ (“be”) is used in equational, attributional, possessive and benefactory
  nonverbal clauses. Purely existential clauses use _fi_ as well but it is treated as the head
  of the clause and tagged [`VERB`](https://universaldependencies.org/u/pos/VERB.html).

**Dedicated `dep/` pages (10)**: [`aux:pass`](/languages/ro/dep/aux-pass), [`aux`](/languages/ro/dep/aux_), [`cop`](/languages/ro/dep/cop), [`expl:poss`](/languages/ro/dep/expl-poss), [`expl`](/languages/ro/dep/expl), [`iobj`](/languages/ro/dep/iobj), [`nsubj:pass`](/languages/ro/dep/nsubj-pass), [`nsubj`](/languages/ro/dep/nsubj), [`obj`](/languages/ro/dep/obj), [`obl:pmod`](/languages/ro/dep/obl-pmod)

## Ligurian (`lij`)

**Dedicated `dep/` pages (11)**: [`aux:pass`](/languages/lij/dep/aux-pass), [`cop`](/languages/lij/dep/cop), [`expl:impers`](/languages/lij/dep/expl-impers), [`expl:pass`](/languages/lij/dep/expl-pass), [`expl:pv`](/languages/lij/dep/expl-pv), [`expl`](/languages/lij/dep/expl), [`iobj`](/languages/lij/dep/iobj), [`nsubj:outer`](/languages/lij/dep/nsubj-outer), [`nsubj:pass`](/languages/lij/dep/nsubj-pass), [`obl:agent`](/languages/lij/dep/obl-agent), [`obl:arg`](/languages/lij/dep/obl-arg)

## Occitan (`oc`)

**Dedicated `dep/` pages (1)**: [`aux:pass`](/languages/oc/dep/aux-pass)

## Sardinian (`sc`)

**Source: `index.md` — Word Order and Core Arguments** ([open full Sardinian docs](/languages/sc/))

* The default word order in Sardinian is SVO, but topicalizations of the object are common.
* Nominal subject ([`nsubj`](https://universaldependencies.org/u/dep/nsubj.html)) is a bare noun phrase without preposition.
* Sardinian is a pro-drop language and the features of the subject can be inferred from the inflectional morphological features associated with the verb.
* Direct nominal object ([`obj`](https://universaldependencies.org/u/dep/obj.html)) is either a bare noun phrase (for inanimate objects) or a prepositional phrase with the preposition _a_ . The latter case is usually encountered either with personal pronouns or with proper nouns. Occasionally, this may appear with nouns preceded by a definite article.

**Source: `index.md` — Copula Constructions** ([open full Sardinian docs](/languages/sc/))

* Sardinian employs the copular verb *èssere/èssiri* "be" in predicational, specificational, equative and identificational constructions; the copula can be linked to an adjectival, nominal or prepositional predicate.

## Sicilian (`scn`)

**Dedicated `dep/` pages (1)**: [`aux:pass`](/languages/scn/dep/aux-pass)

## Old French (`fro`)

**Dedicated `dep/` pages (8)**: [`aux`](/languages/fro/dep/aux_), [`cop`](/languages/fro/dep/cop), [`expl`](/languages/fro/dep/expl), [`iobj`](/languages/fro/dep/iobj), [`nsubj`](/languages/fro/dep/nsubj), [`obj`](/languages/fro/dep/obj), [`obl:mod`](/languages/fro/dep/obl-mod), [`obl`](/languages/fro/dep/obl)

## Middle French (`frm`)

**Dedicated `dep/` pages (1)**: [`obl:mod`](/languages/frm/dep/obl-mod)

## Old Occitan (`pro`)

**Dedicated `dep/` pages (1)**: [`aux:pass`](/languages/pro/dep/aux-pass)
