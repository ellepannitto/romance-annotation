# 2.2. Simple clauses

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Annotation guidelines · [UD General Guideline ↗](https://universaldependencies.org/u/overview/simple-syntax.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:<ul><li><a href="#/ud-structure/07-simple-clauses?id=q02-iobj-vs-obl-arg">02. Indirect objects: iobj vs. obl:arg &amp; nominal iobj</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q04-aux-and-modals">04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) &amp; stale auxpass</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q05-copula-constructions">05. Copula constructions (cop lemma inventory)</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q06-negation-polarity">06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a> <em>(embedded below in §5)</em></li></ul></div>


## 1. UD General Reference

> Covers simple verbal and non-verbal clauses: core arguments (`nsubj`, `obj`, `iobj`) vs. obliques (`obl`), passive clauses (`nsubj:pass` + `aux:pass`), content-head non-verbal predicates (`cop` restricted to pure copulas), tense/aspect/mood auxiliaries (`aux`), expletives (`expl`), and negation (`advmod` + `Polarity=Neg`).

Official UD page: [https://universaldependencies.org/u/overview/simple-syntax.html](https://universaldependencies.org/u/overview/simple-syntax.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 13/14 curated varieties** · Silent in: `gl`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Syntax › Core Arguments, Oblique Arguments and Adjuncts`, `Syntax › Non-verbal Clauses` | — | — | 992 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Syntax › Core Arguments, Oblique Arguments and Adjuncts`, `Syntax › Non-verbal Clauses` | — | [7 `dep/`](/languages/es/dep/) | 1,574 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Syntax › Core Arguments, Oblique Arguments and Adjuncts` | — | [16 `dep/`](/languages/fr/dep/) | 136 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | — | — | [16 `dep/`](/languages/it/dep/) | 0 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | `Syntax › auxiliaries verbs` | — | [10 `dep/`](/languages/pt/dep/) | 1 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Syntax › Core Arguments, Oblique Arguments and Adjuncts`, `Non-verbal Clauses` | — | [10 `dep/`](/languages/ro/dep/) | 346 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | — | — | [11 `dep/`](/languages/lij/dep/) | 0 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | — | — | [1 `dep/`](/languages/oc/dep/) | 0 | [Docs](/languages/oc/) |
| ✓ **Sardinian** | `sc` | Tier 2 | `Syntax › Word Order and Core Arguments`, `Syntax › Copula Constructions` | — | — | 126 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | — | — | [1 `dep/`](/languages/scn/dep/) | 0 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | — | — | [8 `dep/`](/languages/fro/dep/) | 0 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | — | — | [1 `dep/`](/languages/frm/dep/) | 0 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | — | — | [1 `dep/`](/languages/pro/dep/) | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/07-simple-clauses.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/07-simple-clauses.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (13 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 1,014 words</summary>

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

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 1,607 words</summary>

**Source: `index.md` — Core Arguments, Oblique Arguments and Adjuncts** ([open full Spanish docs](/languages/es/))

* The dominant word order in Spanish is SVO, but other word orders, especially OVS and SOV, are also possible.
* Nominal subject ([`nsubj`](https://universaldependencies.org/es/dep/nsubj)) is a bare noun phrase without preposition.
  If it is a personal pronoun, it must be in the nominative form
  (note however that Spanish is a pro-drop language, where pronominal subjects can be omitted).
  It typically occurs preverbally, but it can occur after the verb as well.
  The morphology of a finite verb (or auxiliary) cross-references the person and number of its subject.
* Direct nominal object ([`obj`](https://universaldependencies.org/es/dep/obj)) is either a bare noun phrase (for inanimate objects)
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
    the topic of the clause. In such constructions, the fronted object is attached via the [`dislocated`](https://universaldependencies.org/es/dep/dislocated) relation
    and the accusative clitic keeps the [`obj`](https://universaldependencies.org/es/dep/obj) relation.
  * A different construction is clitic doubling, where the object is not fronted but it is still represented both
    by the clitic and by the full nominal (as in _Pedro la ayudaba a ella_). In this construction, the clitic
    receives the [`expl`](https://universaldependencies.org/u/dep/expl.html) relation and the full nominal is attached as [`obj`](https://universaldependencies.org/es/dep/obj). (Cf. with clitic doubling for
    beneficiaries, which is described below.)
* The term ‘indirect object’ is traditionally used in Spanish grammar for the argument that represents the
  recipient or beneficiary of an action. However, these participants are not core arguments (they use oblique
  marking, either a preposition or a dative pronoun), hence they cannot be called indirect objects in UD
  and the relation [`iobj`](https://universaldependencies.org/es/dep/iobj) has no use in Spanish. To distinguish them from temporal and local adjuncts, we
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
  * Core object ([`obj`](https://universaldependencies.org/es/dep/obj)): _él <b>se</b> vio en el espejo_ “he sighted himself in the mirror.”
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
* In passive clauses, the subject is labeled with [`nsubj:pass`](https://universaldependencies.org/es/dep/nsubj-pass) or [`csubj:pass`](https://universaldependencies.org/es/dep/csubj-pass), respectively.
  * The auxiliary verb in periphrastic passive is labeled [`aux:pass`](https://universaldependencies.org/es/dep/aux-pass).

**Source: `index.md` — Non-verbal Clauses** ([open full Spanish docs](/languages/es/))

* The copula verbs _ser_ and _estar_ (be) are used in equational, attributional, locative, possessive and benefactory nonverbal clauses.
  * Existential clauses use a different verb, _hay_ (be), and the entity whose existence is asserted is its object:
    _hay algo para comer_ “there is something to eat.”

**Dedicated `dep/` pages (7)**: [`aux:pass`](/languages/es/dep/aux-pass), [`aux`](/languages/es/dep/aux_), [`cop`](/languages/es/dep/cop), [`iobj`](/languages/es/dep/iobj), [`nsubj:pass`](/languages/es/dep/nsubj-pass), [`nsubj`](/languages/es/dep/nsubj), [`obj`](/languages/es/dep/obj)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 169 words</summary>

**Source: `index.md` — Core Arguments, Oblique Arguments and Adjuncts** ([open full French docs](/languages/fr/))

- The dominant word order in French is SVO, but other word orders are also possible.
- Nominal subject ([`nsubj`](https://universaldependencies.org/fr/dep/nsubj)) is generally a bare noun phrase without preposition.
  If it is a personal pronoun, it must be in the nominative form.
  The morphology of a finite verb (or auxiliary) cross-references the person and number of its subject.
- Direct nominal object ([`obj`](https://universaldependencies.org/fr/dep/obj)) is a bare noun phrase or a pronoun with accusative case.
  The accusative pronoun is a clitic and its position in the word order is fixed, the pronoun is before the verb (exept when `Mood=Imp`).
- The relation [`iobj`](https://universaldependencies.org/fr/dep/iobj) is used for indirect object when they are pronoun and they come with no preposition.
- The relation [`obl`](https://universaldependencies.org/fr/dep/obl) for oblique argument is given with subtype `arg` or `mod` in most treebanks (see table below).

**Dedicated `dep/` pages (16)**: [`aux:pass`](/languages/fr/dep/aux-pass), [`aux:tense`](/languages/fr/dep/aux-tense), [`aux`](/languages/fr/dep/aux_), [`cop`](/languages/fr/dep/cop), [`expl:comp`](/languages/fr/dep/expl-comp), [`expl:pass`](/languages/fr/dep/expl-pass), [`expl:subj`](/languages/fr/dep/expl-subj), [`expl`](/languages/fr/dep/expl), [`iobj`](/languages/fr/dep/iobj), [`nsubj:pass`](/languages/fr/dep/nsubj-pass), [`nsubj`](/languages/fr/dep/nsubj), [`obj`](/languages/fr/dep/obj), [`obl:agent`](/languages/fr/dep/obl-agent), [`obl:arg`](/languages/fr/dep/obl-arg), [`obl:mod`](/languages/fr/dep/obl-mod), [`obl`](/languages/fr/dep/obl)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 20 words</summary>

**Dedicated `dep/` pages (16)**: [`advmod:neg`](/languages/it/dep/advmod-neg), [`aux:pass`](/languages/it/dep/aux-pass), [`aux`](/languages/it/dep/aux_), [`cop`](/languages/it/dep/cop), [`expl:impers`](/languages/it/dep/expl-impers), [`expl:pass`](/languages/it/dep/expl-pass), [`expl:poss`](/languages/it/dep/expl-poss), [`expl`](/languages/it/dep/expl), [`iobj`](/languages/it/dep/iobj), [`nsubj:outer`](/languages/it/dep/nsubj-outer), [`nsubj:pass`](/languages/it/dep/nsubj-pass), [`nsubj`](/languages/it/dep/nsubj), [`obj`](/languages/it/dep/obj), [`obl:agent`](/languages/it/dep/obl-agent), [`obl:tmod`](/languages/it/dep/obl-tmod), [`obl`](/languages/it/dep/obl)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 24 words</summary>

**Source: `index.md` — auxiliaries verbs** ([open full Portuguese docs](/languages/pt/))

TODO

**Dedicated `dep/` pages (10)**: [`aux:pass`](/languages/pt/dep/aux-pass), [`aux`](/languages/pt/dep/aux_), [`cop`](/languages/pt/dep/cop), [`expl:pass`](/languages/pt/dep/expl-pass), [`expl`](/languages/pt/dep/expl), [`iobj`](/languages/pt/dep/iobj), [`nsubj:pass`](/languages/pt/dep/nsubj-pass), [`nsubj`](/languages/pt/dep/nsubj), [`obj`](/languages/pt/dep/obj), [`obl`](/languages/pt/dep/obl)

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 382 words</summary>

**Source: `index.md` — Core Arguments, Oblique Arguments and Adjuncts** ([open full Romanian docs](/languages/ro/))

* Nominal subject ([`nsubj`](https://universaldependencies.org/ro/dep/nsubj)) is a noun phrase in the nominative case, without preposition.
  * An infinitive verb may serve as the subject and is labeled as clausal subject, [`csubj`](https://universaldependencies.org/ro/dep/csubj).
  * A finite subordinate clause may serve as the subject and is labeled `csubj`.
* For the purpose of UD the objects are divided to core objects, labeled [`obj`](https://universaldependencies.org/ro/dep/obj) or [`iobj`](https://universaldependencies.org/ro/dep/iobj), and oblique objects, labeled [`obl`](https://universaldependencies.org/u/dep/obl.html).
  * All prepositional objects are considered oblique.
  * Accusative objects of some verbs alternate with finite clausal complements, which are labeled [`ccomp`](https://universaldependencies.org/ro/dep/ccomp).
  * If a verbal construction expands the `iobj`, it is labeled [`xcomp`](https://universaldependencies.org/u/dep/xcomp.html).
  * If a verb subcategorizes for two core objects, one of them accusative (or ccomp) and the other non-accusative,
    then the non-accusative object is labeled `iobj`. Core nominal objects in other situations are labeled just `obj`.
* Adjuncts are usually prepositional phrases, but they can be bare noun phrases as well. They are labeled `obl`.
* For the prepositional objects which cannot be omitted we used the label [`nmod:pmod`](https://universaldependencies.org/ro/dep/nmod).
* This label is also used for the direct object which in Romanian language is preceded by the preposition _pe_
  to show that it names a person.
  * Temporal modifiers are annotated as: [`nmod:tmod`](https://universaldependencies.org/ro/dep/nmod); [`advmod:tmod`](https://universaldependencies.org/ro/dep/advmod-tmod) or [`advcl:tcl`](https://universaldependencies.org/ro/dep/advcl-tcl).
* Extra attention has to be paid to clitic forms of pronouns (accusative) and (dative). They can function as:
  * Core objects with weak form can be (`obj` or `iobj`): or `expl` if the `obj`. `iobj` is named also by a noun or another pronoun.
  * The reflexive can be [`expl:pv`](https://universaldependencies.org/ro/dep/expl), [`expl:impers`](https://universaldependencies.org/ro/dep/expl), [`expl:poss`](https://universaldependencies.org/ro/dep/expl-poss), [`expl:pass`](https://universaldependencies.org/ro/dep/expl).
* In passive clauses (both reflexive and periphrastic passive), the subject is labeled with [`nsubj:pass`](https://universaldependencies.org/ro/dep/nsubj-pass) or [`csubj:pass`](https://universaldependencies.org/ro/dep/csubj-pass), respectively.
  * The auxiliary verb in periphrastic passive is labeled [`aux:pass`](https://universaldependencies.org/ro/dep/aux-pass).
  * If the demoted agent is present, it has the form of a bare instrumental phrase and its relation is labeled [`nmod:agent`](https://universaldependencies.org/ro/dep/nmod).

**Source: `index.md` — Non-verbal Clauses** ([open full Romanian docs](/languages/ro/))

* The copula verb _fi_ (“be”) is used in equational, attributional, possessive and benefactory
  nonverbal clauses. Purely existential clauses use _fi_ as well but it is treated as the head
  of the clause and tagged [`VERB`](https://universaldependencies.org/u/pos/VERB.html).

**Dedicated `dep/` pages (10)**: [`aux:pass`](/languages/ro/dep/aux-pass), [`aux`](/languages/ro/dep/aux_), [`cop`](/languages/ro/dep/cop), [`expl:poss`](/languages/ro/dep/expl-poss), [`expl`](/languages/ro/dep/expl), [`iobj`](/languages/ro/dep/iobj), [`nsubj:pass`](/languages/ro/dep/nsubj-pass), [`nsubj`](/languages/ro/dep/nsubj), [`obj`](/languages/ro/dep/obj), [`obl:pmod`](/languages/ro/dep/obl-pmod)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 15 words</summary>

**Dedicated `dep/` pages (11)**: [`aux:pass`](/languages/lij/dep/aux-pass), [`cop`](/languages/lij/dep/cop), [`expl:impers`](/languages/lij/dep/expl-impers), [`expl:pass`](/languages/lij/dep/expl-pass), [`expl:pv`](/languages/lij/dep/expl-pv), [`expl`](/languages/lij/dep/expl), [`iobj`](/languages/lij/dep/iobj), [`nsubj:outer`](/languages/lij/dep/nsubj-outer), [`nsubj:pass`](/languages/lij/dep/nsubj-pass), [`obl:agent`](/languages/lij/dep/obl-agent), [`obl:arg`](/languages/lij/dep/obl-arg)

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`aux:pass`](/languages/oc/dep/aux-pass)

</details>

<details>
<summary><strong>Sardinian (<code>sc</code>)</strong> — 147 words</summary>

**Source: `index.md` — Word Order and Core Arguments** ([open full Sardinian docs](/languages/sc/))

* The default word order in Sardinian is SVO, but topicalizations of the object are common.
* Nominal subject ([`nsubj`](https://universaldependencies.org/u/dep/nsubj.html)) is a bare noun phrase without preposition.
* Sardinian is a pro-drop language and the features of the subject can be inferred from the inflectional morphological features associated with the verb.
* Direct nominal object ([`obj`](https://universaldependencies.org/u/dep/obj.html)) is either a bare noun phrase (for inanimate objects) or a prepositional phrase with the preposition _a_ . The latter case is usually encountered either with personal pronouns or with proper nouns. Occasionally, this may appear with nouns preceded by a definite article.

**Source: `index.md` — Copula Constructions** ([open full Sardinian docs](/languages/sc/))

* Sardinian employs the copular verb *èssere/èssiri* "be" in predicational, specificational, equative and identificational constructions; the copula can be linked to an adjectival, nominal or prepositional predicate.

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`aux:pass`](/languages/scn/dep/aux-pass)

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 12 words</summary>

**Dedicated `dep/` pages (8)**: [`aux`](/languages/fro/dep/aux_), [`cop`](/languages/fro/dep/cop), [`expl`](/languages/fro/dep/expl), [`iobj`](/languages/fro/dep/iobj), [`nsubj`](/languages/fro/dep/nsubj), [`obj`](/languages/fro/dep/obj), [`obl:mod`](/languages/fro/dep/obl-mod), [`obl`](/languages/fro/dep/obl)

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`obl:mod`](/languages/frm/dep/obl-mod)

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`aux:pass`](/languages/pro/dep/aux-pass)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/07-simple-clauses.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/07-simple-clauses.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

<div class="ud-stats-wrap">
<table class="ud-stats-table ud-matrix-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Item</th>
<th class="col-notes">Notes</th>
<th class="lang-ud lang-sep">UD General</th>
<th class="lang-ca lang-sep">Catalan (<code>ca</code>)</th>
<th class="lang-es">Spanish (<code>es</code>)</th>
<th class="lang-fr">French (<code>fr</code>)</th>
<th class="lang-gl">Galician (<code>gl</code>)</th>
<th class="lang-it">Italian (<code>it</code>)</th>
<th class="lang-pt">Portuguese (<code>pt</code>)</th>
<th class="lang-ro">Romanian (<code>ro</code>)</th>
<th class="lang-lij">Ligurian (<code>lij</code>)</th>
<th class="lang-oc">Occitan (<code>oc</code>)</th>
<th class="lang-sc">Sardinian (<code>sc</code>)</th>
<th class="lang-scn">Sicilian (<code>scn</code>)</th>
<th class="lang-fro">Old French (<code>fro</code>)</th>
<th class="lang-frm">Middle French (<code>frm</code>)</th>
<th class="lang-pro">Old Occitan (<code>pro</code>)</th>
</tr>
</thead>
<tbody>
<tr>
<td class="col-feat">Indirect objects (<code>iobj</code> vs. <code>obl:arg</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>iobj</code> for bare core recipient; <code>obl</code> / <code>obl:arg</code> for prepositional recipient</td>
<td class="lang-ca lang-sep">No <code>iobj</code> -&gt; <code>obl:arg</code> only</td>
<td class="lang-es">No <code>iobj</code> -&gt; <code>obl:arg</code> only (<code>iobj</code> only in English code-switching)</td>
<td class="lang-fr"><code>iobj</code> for prepositionless pronouns only; PPs = <code>obl:arg</code></td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it"><code>iobj</code> for dative clitic pronouns only; PPs = <code>obl</code></td>
<td class="lang-pt">Broad <code>iobj</code> (incl. full NPs)</td>
<td class="lang-ro">Broad <code>iobj</code> (incl. full NPs &amp; +Anim double accusatives)</td>
<td class="lang-lij"><code>iobj</code> for dative clitic pronouns only; PPs = <code>obl</code></td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Broad <code>iobj</code> (incl. full NPs)</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Copula inventory (<code>cop</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Pure copula (<code>ESSE</code>, plus <code>STARE</code> where stage-level copula)</td>
<td class="lang-ca lang-sep"><code>ser</code>, <code>estar</code> (pseudo-copulas excluded -&gt; <code>xcomp</code>)</td>
<td class="lang-es"><code>ser</code>, <code>estar</code> (pseudo-copulas excluded)</td>
<td class="lang-fr"><code>être</code></td>
<td class="lang-gl"><code>ser</code>, <code>estar</code></td>
<td class="lang-it"><code>essere</code></td>
<td class="lang-pt"><code>ser</code>, <code>estar</code></td>
<td class="lang-ro"><code>fi</code></td>
<td class="lang-lij"><code>ëse</code>, <code>stâ</code></td>
<td class="lang-oc"><code>èsser</code></td>
<td class="lang-sc"><code>èssere</code></td>
<td class="lang-scn"><code>essiri</code></td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro"><code>èser</code>/<code>esser</code></td>
</tr>
<tr>
<td class="col-feat">Modal verbs (<code>AUX</code> vs. <code>VERB</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Language-specific; grammaticalized modals may be <code>AUX</code></td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es"><code>AUX</code> (<code>poder</code>, <code>deber</code>)</td>
<td class="lang-fr"><code>VERB</code> (explicitly rejects modal <code>AUX</code>)</td>
<td class="lang-gl">Periphrastic modals as <code>AUX</code> (<code>poderían</code>)</td>
<td class="lang-it"><code>AUX</code> (<code>potere</code>, <code>dovere</code>, <code>volere</code>)</td>
<td class="lang-pt"><code>AUX</code> (<code>poder</code>, <code>dever</code>, <code>continuar</code>)</td>
<td class="lang-ro">Split: <code>VERB</code> in <code>RRT</code>, <code>AUX</code> (<code>putea</code>/<code>trebui</code>/<code>ști</code>) in <code>Nonstandard</code></td>
<td class="lang-lij"><code>AUX</code> (<code>dovei</code>, <code>poei</code>, <code>savei</code>, <code>voei</code>)</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc"><code>AUX</code> (<code>pòdere</code>, <code>dèpere</code>, <code>chèrrere</code>)</td>
<td class="lang-scn"><code>AUX</code> (<code>putiri</code>, <code>vuliri</code>, <code>sapiri</code>, <code>duviri</code>)</td>
<td class="lang-fro">Semi-auxiliaries noted</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Only <code>aver</code>/<code>èser</code> are <code>AUX</code></td>
</tr>
<tr>
<td class="col-feat">Tense/passive auxiliary subtypes</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>aux</code> (tense) + <code>aux:pass</code> (passive)</td>
<td class="lang-ca lang-sep"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-es"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-fr"><code>aux:tense</code>, <code>aux:pass</code>, <code>aux:caus</code></td>
<td class="lang-gl"><code>aux:pass</code> in <code>TreeGal</code>/<code>PUD</code> only (absent in <code>CTG</code>)</td>
<td class="lang-it"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-pt"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-ro">Docs say stale <code>auxpass</code> (v2.19 treebanks use <code>aux:pass</code>)</td>
<td class="lang-lij"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-oc"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-sc"><code>èssere</code>/<code>àere</code> + conditional <code>dare</code></td>
<td class="lang-scn"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-fro"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-frm"><code>aux</code> + <code>aux:pass</code></td>
<td class="lang-pro"><code>aux</code> + <code>aux:pass</code></td>
</tr>
<tr>
<td class="col-feat">Expletive / reflexive <code>SE</code> (<code>expl:*</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>expl</code> (optional <code>expl:pv</code>, <code>expl:pass</code>, <code>expl:impers</code>)</td>
<td class="lang-ca lang-sep"><code>expl:pv</code>, <code>expl:pass</code>, <code>expl</code> (clitic doubling)</td>
<td class="lang-es"><code>expl:pv</code>, <code>expl:pass</code>, <code>expl</code> (clitic doubling)</td>
<td class="lang-fr"><code>expl:subj</code>, <code>expl:comp</code>, <code>expl:pass</code>, <code>expl:pv</code></td>
<td class="lang-gl">Bare <code>expl</code> / undocumented</td>
<td class="lang-it"><code>expl:pass</code>, <code>expl:impers</code> (<code>obj</code> for true refl)</td>
<td class="lang-pt"><code>expl:pass</code> (docs), <code>expl:pv</code>/<code>impers</code> in data</td>
<td class="lang-ro"><code>expl:pv</code>, <code>expl:pass</code>, <code>expl:impers</code>, <code>expl:poss</code>, bare <code>expl</code></td>
<td class="lang-lij"><code>expl:pv</code>, <code>expl:pass</code>, <code>expl:impers</code></td>
<td class="lang-oc">Bare <code>expl</code> / undocumented</td>
<td class="lang-sc">Bare <code>expl</code> / undocumented</td>
<td class="lang-scn"><code>expl:pv</code>, <code>expl:pass</code>, <code>expl:impers</code></td>
<td class="lang-fro">Bare <code>expl</code> / undocumented</td>
<td class="lang-frm">Bare <code>expl</code> / undocumented</td>
<td class="lang-pro">Bare <code>expl</code> / undocumented</td>
</tr>
<tr>
<td class="col-feat">Negation syntax &amp; POS</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>advmod</code> + <code>Polarity=Neg</code> (or <code>PART</code>)</td>
<td class="lang-ca lang-sep"><code>no</code> = <code>PART</code> in docs (stale: <code>ADV</code> in v2.19 data), <code>Polarity=Neg</code></td>
<td class="lang-es"><code>no</code> = <code>PART</code> in docs (stale: <code>ADV</code> in v2.19 data), <code>Polarity=Neg</code></td>
<td class="lang-fr"><code>ne</code>/<code>pas</code>/<code>plus</code>/<code>jamais</code> = <code>ADV</code> (<code>ne</code>=<code>PART</code> in <code>ParTUT</code> only)</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it"><code>non</code> via <code>advmod:neg</code> subtype</td>
<td class="lang-pt"><code>não</code>/<code>nem</code> = <code>PART</code>, <code>nunca</code>/<code>jamais</code> = <code>ADV</code></td>
<td class="lang-ro"><code>nu</code> = <code>PART</code>, <code>nici</code> = <code>ADV</code>; <code>Polarity=Neg</code> withheld from <code>PRON</code>/<code>DET</code></td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Contracted <code>obj:advneg</code> subtype</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Differential Object Marking (DOM)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>obj</code> + <code>case</code> dependent on animated direct object</td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es">Documented (<code>a</code> + <code>obj</code>)</td>
<td class="lang-fr">Undocumented</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Undocumented</td>
<td class="lang-pt">Undocumented</td>
<td class="lang-ro">Documented (<code>pe</code> + <code>obj</code>)</td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
</tbody>
</table>
</div>


## 5. Grew Query Results (51 Curated Treebanks, UD v2.19)

Expand any query suite below to inspect copyable Grew patterns, `universal.grew.fr` links, 14-language summaries, editable 51-treebank tables, and matched example sentences.

<details id="q02-iobj-vs-obl-arg" class="ud-texts-box grew-query-box">
<summary><strong>02. Indirect objects: <code>iobj</code> vs. <code>obl:arg</code> &amp; nominal <code>iobj</code></strong> — 3 patterns · 27,598 matches in 13/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q02-iobj-vs-obl-arg.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q02-iobj-vs-obl-arg.csv)

Tests the sharpest 3-way split in Romance UD: `ca`/`es` banning `iobj` in favor of `obl:arg`, `fr`/`it`/`lij` restricting `iobj` strictly to dative clitic pronouns (no `NOUN`/`PROPN`), and `pt`/`ro`/`fro` allowing full nominal `iobj`.

### Grew Queries

#### 1. `iobj` (all)

```text
pattern { V [upos=VERB]; V -[iobj]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20%5Bupos%3DVERB%5D%3B%20V%20-%5Biobj%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `iobj` on `NOUN`/`PROPN`

```text
pattern { V [upos=VERB]; V -[iobj]-> X; X [upos=NOUN|PROPN] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20%5Bupos%3DVERB%5D%3B%20V%20-%5Biobj%5D-%3E%20X%3B%20X%20%5Bupos%3DNOUN%7CPROPN%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `obl:arg`

```text
pattern { V [upos=VERB]; V -[obl:arg]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20%5Bupos%3DVERB%5D%3B%20V%20-%5Bobl%3Aarg%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `iobj` (all) | `iobj` on `NOUN`/`PROPN` | `obl:arg` | Top `X.upos` (`iobj` (all)) |
|---|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | 0 | 0 | **8,316** | — |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **1** | 0 | **9,439** | `PRON` (1) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **2,184** | **3** | **9,617** | `PRON` (2,160), `ADV` (20), `NOUN` (3), `ADP` (1) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **718** | **294** | 0 | `PRON` (401), `NOUN` (262), `PROPN` (32), `ADJ` (11), `ADP` (7) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **3,946** | **11** | **309** | `PRON` (3,923), `NOUN` (8), `ADP` (5), `PROPN` (3), `VERB` (2) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **1,699** | **770** | **1,520** | `PRON` (915), `NOUN` (608), `PROPN` (162), `NUM` (8), `X` (3) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **12,701** | **2,955** | 0 | `PRON` (9,697), `NOUN` (2,423), `PROPN` (532), `NUM` (20), `ADJ` (13) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **100** | 0 | **69** | `PRON` (100) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **272** | **5** | 0 | `PRON` (267), `NOUN` (4), `PROPN` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **66** | **10** | 0 | `PRON` (56), `NOUN` (10) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **243** | 0 | 0 | `PRON` (243) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **3,347** | **5** | **3** | `PRON` (3,338), `NOUN` (3), `VERB` (2), `PROPN` (2), `DET` (2) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,452** | 0 | **41** | `PRON` (1,450), `ADV` (2) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **869** | 0 | 0 | `PRON` (869) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **27,598** | **4,053** | **29,314** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q02-iobj-vs-obl-arg.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q02-iobj-vs-obl-arg.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>iobj</code> (all)</th>
<th class="lang-ud"><code>iobj</code> on <code>NOUN</code>/<code>PROPN</code></th>
<th class="lang-ud"><code>obl:arg</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>iobj</code> (all))</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>8,316</strong></td>
<td class="lang-ca" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>843</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>6,777</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (843)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>472</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (472)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>132</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1,247</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (131), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>356</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>423</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (356)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>186</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>709</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (186)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>110</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (96), <code>ADV</code> (13), <code>ADP</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>39</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (35), <code>ADV</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>434</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (7), <code>ADV</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>37</strong></td>
<td class="lang-fr"><strong>3</strong></td>
<td class="lang-fr"><strong>27</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (34), <code>NOUN</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>31</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>PRON</code> (31)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,421</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>41</strong></td>
<td class="lang-frm" style="text-align:left;"><code>PRON</code> (1,419), <code>ADV</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>105</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>PRON</code> (105)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>3,242</strong></td>
<td class="lang-fro"><strong>5</strong></td>
<td class="lang-fro"><strong>3</strong></td>
<td class="lang-fro" style="text-align:left;"><code>PRON</code> (3,233), <code>NOUN</code> (3), <code>VERB</code> (2), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>128</strong></td>
<td class="lang-gl"><strong>49</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>PRON</code> (78), <code>NOUN</code> (39), <code>PROPN</code> (10), <code>DET</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>70</strong></td>
<td class="lang-gl"><strong>26</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>PRON</code> (44), <code>NOUN</code> (15), <code>PROPN</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>520</strong></td>
<td class="lang-gl"><strong>219</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>PRON</code> (279), <code>NOUN</code> (208), <code>PROPN</code> (11), <code>ADJ</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>673</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (673)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>427</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (419), <code>ADP</code> (5), <code>AUX</code> (1), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>1,090</strong></td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it"><strong>309</strong></td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (1,087), <code>DET</code> (1), <code>NOUN</code> (1), <code>PROPN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>255</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (253), <code>VERB</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>61</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (60), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>53</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (53)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>79</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (79)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>197</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (191), <code>NOUN</code> (4), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>927</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (924), <code>X</code> (2), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>21</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (21)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>163</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (163)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>100</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>69</strong></td>
<td class="lang-lij" style="text-align:left;"><code>PRON</code> (100)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>272</strong></td>
<td class="lang-oc"><strong>5</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>PRON</code> (267), <code>NOUN</code> (4), <code>PROPN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>491</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>PRON</code> (491)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>378</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>PRON</code> (378)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>676</strong></td>
<td class="lang-pt"><strong>407</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>NOUN</code> (344), <code>PRON</code> (259), <code>PROPN</code> (63), <code>NUM</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>474</strong></td>
<td class="lang-pt"><strong>363</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>NOUN</code> (264), <code>PRON</code> (109), <code>PROPN</code> (99), <code>X</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>12</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (10), <code>ADP</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>13</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,520</strong></td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>100</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (100)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>64</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (64)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>173</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (173)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>137</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (137)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>50</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (50)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>1,434</strong></td>
<td class="lang-ro"><strong>733</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>PRON</code> (687), <code>NOUN</code> (674), <code>PROPN</code> (59), <code>ADJ</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>265</strong></td>
<td class="lang-ro"><strong>205</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>NOUN</code> (204), <code>PRON</code> (55), <code>DET</code> (3), <code>X</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>11,002</strong></td>
<td class="lang-ro"><strong>2,017</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>PRON</code> (8,955), <code>NOUN</code> (1,545), <code>PROPN</code> (472), <code>NUM</code> (20)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>66</strong></td>
<td class="lang-sc"><strong>10</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>PRON</code> (56), <code>NOUN</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>243</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>PRON</code> (243)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>7,266</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>2,028</strong></td>
<td class="lang-es" style="text-align:left;"><code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>53</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>92</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (13 examples)</summary>

- **`es-GSD`** (`es-train-010-s8`): … también la descarga en formato mp3 de las canciones " **Give** ' **em** hell , kid " y " Helena " .
- **`fr-GSD`** (`fr-ud-dev_00013`): On retrouve ici une touche très melvillienne et qui au lieu de souligner la thématique de le livre **y** **ajoute** du sens .
- **`gl-TreeGal`** (`30`): O novo xornal gratuito Qué! ( 25 de febreiro ) **dedica** a súa portada a a longa **duración** de a xornada de traballo .
- **`it-ISDT`** (`isst_tanl-555`): … tentennamenti di la Nato e di l' Onu , non **gli** **restava** che firmare un patto con il diavolo , squillano le trombe e , salutato …
- **`pt-Bosque`** (`CF893-5`): A câmera de Raoul Coutard conseguiu **transformar** Paris em uma **cidade** gélida , sem contar a ousadia de montar sequências inteiras em negativo .
- **`ro-RRT`** (`dev-10`): **I** se **întâmpla** ceva curios : nu numai că părea să -și fi pierdut capacitatea de a se exprima , dar parcă uitase și ce voise de la bun început să spună .
- **`lij-GLT`** (`bdl-c00-p003-s001`): Graçie de i çetroin , che **me** son **arrivæ** ; m' é arrivou ascì a vòstra lettia de a settemaña passâ , …
- **`oc-TTB`** (`Kipling_Mowgli_2_languedocien.conllu.s19`): Furgaràn la Sèlva per lo cercar ... el serà luènh , mas nosautres e nòstres pichons , **nos** **caldrà** córrer , quand botaràn fuòc a la bauca .
- **`sc-ContSar`** (`casteddu-wiki-7`): … sa politica e de s' arti de s' isula , **connotta** po is **molimentus** romanus , po s' Acropoli de s' edadi de mesu , de …
- **`scn-STB`** (`amarasapi_1`): « Amara a mia , a stu Zuccu , e a cu' **mi** cci **purtau** ! » , arripitiva 'n sichitanza Nardu .
- **`fro-ALTM`** (`1314_Atir_1_1_3_1_1`): Item , l' en doit savoir , puis que fame est mariée , que l' en n' est pas tenu a **respondre** **li** de partie .
- **`frm-ALTM`** (`1425_Style_1_2_1_1_9`): D' iceulx adjournemens est ung général à respondre à aucun contre autre à tout ce qu' il **lui** vouldroit **demander** et contre lui requerre :
- **`pro-CronOc`** (`13th_Lagrasse_1231`): E , si Matran mo marit se volia bateiar , Narbona e tota l' autra terra **li** **rendria** ,

</details>

</details>

<details id="q04-aux-and-modals" class="ud-texts-box grew-query-box">
<summary><strong>04. Auxiliaries (<code>aux</code>, <code>aux:pass</code>, <code>aux:tense</code>, <code>aux:caus</code>) &amp; stale <code>auxpass</code></strong> — 5 patterns · 91,857 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q04-aux-and-modals.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q04-aux-and-modals.csv)

Compares auxiliary dependency relations and lemma inventories across all 51 treebanks: bare `aux` vs. French `aux:tense` & `aux:caus`, passive `aux:pass` vs. stale UD v1 `auxpass`, and modal verbs tagged as `AUX`.

### Grew Queries

#### 1. Bare `aux`

```text
pattern { V -[aux]-> A; A [upos=AUX] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Baux%5D-%3E%20A%3B%20A%20%5Bupos%3DAUX%5D%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `aux:tense`

```text
pattern { V -[aux:tense]-> A }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Baux%3Atense%5D-%3E%20A%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `aux:pass`

```text
pattern { V -[aux:pass]-> A }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Baux%3Apass%5D-%3E%20A%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. Stale `auxpass`

```text
pattern { V -[auxpass]-> A }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bauxpass%5D-%3E%20A%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `aux:caus`

```text
pattern { V -[aux:caus]-> A }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Baux%3Acaus%5D-%3E%20A%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | Bare `aux` | `aux:tense` | `aux:pass` | Stale `auxpass` | `aux:caus` | Top `A.lemma` (Bare `aux`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **16,002** | 0 | **737** | 0 | 0 | `haver` (7,463), `anar` (6,934), `poder` (1,264), `estar` (275), `saber` (37) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **9,913** | 0 | **2,968** | 0 | 0 | `haber` (6,159), `poder` (2,277), `deber` (707), `estar` (669), `ser` (51) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **1,319** | **7,361** | **5,973** | 0 | **352** | `avoir` (1,020), `être` (170), `faire` (72), `avoer` (13), `voir` (12) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **1,500** | 0 | **87** | 0 | 0 | `poder` (636), `deber` (274), `ser` (206), `ter` (89), `estar` (87) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **19,141** | 0 | **5,503** | 0 | 0 | `avere` (7,313), `essere` (5,570), `potere` (3,058), `dovere` (1,883), `volere` (711) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **5,667** | 0 | **9,233** | 0 | 0 | `ter` (1,664), `ir` (1,287), `estar` (1,189), `haver` (266), `dever` (228) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **28,703** | 0 | **4,162** | 0 | 0 | `avea` (19,977), `vrea` (7,260), `fi` (835), `putea` (612), `ști` (12) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **206** | 0 | **16** | 0 | 0 | `avei` (89), `ëse` (78), `poei` (26), `voei` (6), `dovei` (5) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **355** | 0 | 0 | 0 | 0 | `aver` (166), `èsser` (160), `èstre` (19), `estar` (7), `èster` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **251** | 0 | **30** | 0 | 0 | `àere` (130), `èssere` (71), `pòdere` (28), `dèpere` (20), `chèrrere` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **213** | 0 | **11** | 0 | 0 | `aviri` (83), `putiri` (52), `vuliri` (32), `stari` (24), `essiri` (20) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **5,155** | 0 | **1,591** | 0 | 0 | `avoir` (1,759), `estre` (658), `pouvoir` (463), `devoir` (377), `pöoir` (222) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **2,544** | 0 | **1,250** | 0 | 0 | `avoir` (934), `pouvoir` (273), `être` (227), `devoir` (146), `est` (89) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **888** | 0 | **1,409** | 0 | 0 | `aver` (240), `eser` (86), `aura` (77), `a` (39), `es` (34) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **91,857** | **7,361** | **32,970** | **0** | **352** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q04-aux-and-modals.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q04-aux-and-modals.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">Bare <code>aux</code></th>
<th class="lang-ud"><code>aux:tense</code></th>
<th class="lang-ud"><code>aux:pass</code></th>
<th class="lang-ud">Stale <code>auxpass</code></th>
<th class="lang-ud"><code>aux:caus</code></th>
<th class="lang-ud">Top <code>A.lemma</code> (Bare <code>aux</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>16,002</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>737</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>haver</code> (7,463), <code>anar</code> (6,934), <code>poder</code> (1,264), <code>estar</code> (275)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>10</strong></td>
<td class="lang-fr"><strong>3,838</strong></td>
<td class="lang-fr"><strong>3,401</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>250</strong></td>
<td class="lang-fr" style="text-align:left;"><code>voir</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>977</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>846</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>avoir</code> (779), <code>être</code> (123), <code>faire</code> (72), <code>sum</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr"><strong>948</strong></td>
<td class="lang-fr"><strong>759</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>34</strong></td>
<td class="lang-fr" style="text-align:left;"><code>voir</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1,012</strong></td>
<td class="lang-fr"><strong>105</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>16</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>5</strong></td>
<td class="lang-fr"><strong>492</strong></td>
<td class="lang-fr"><strong>134</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>27</strong></td>
<td class="lang-fr" style="text-align:left;"><code>avoir</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>283</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>241</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>13</strong></td>
<td class="lang-fr" style="text-align:left;"><code>avoir</code> (236), <code>être</code> (47)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr"><strong>568</strong></td>
<td class="lang-fr"><strong>226</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr" style="text-align:left;"><code>voir</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>503</strong></td>
<td class="lang-fr"><strong>247</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>3</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>42</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>14</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>avoer</code> (13), <code>étre</code> (8), <code>avant</code> (5), <code>avér</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>124</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>118</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>devoir</code> (45), <code>avoir</code> (39), <code>pouvoir</code> (27), <code>être</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>2,420</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>1,132</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>avoir</code> (895), <code>pouvoir</code> (246), <code>être</code> (214), <code>devoir</code> (101)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>434</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>322</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>avoir</code> (189), <code>devoir</code> (135), <code>pouvoir</code> (82), <code>être</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>4,721</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>1,269</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>avoir</code> (1,570), <code>estre</code> (658), <code>pouvoir</code> (381), <code>devoir</code> (242)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>177</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>37</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>poder</code> (59), <code>ir</code> (30), <code>ter</code> (25), <code>estar</code> (21)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>126</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>50</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>poder</code> (67), <code>estar</code> (21), <code>ter</code> (19), <code>deber</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>1,197</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>poder</code> (510), <code>deber</code> (251), <code>ser</code> (204), <code>haber</code> (47)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>6,036</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2,234</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (2,215), <code>essere</code> (1,812), <code>potere</code> (1,117), <code>dovere</code> (541)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>5,377</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,701</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (2,187), <code>essere</code> (1,685), <code>potere</code> (634), <code>dovere</code> (561)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>1,094</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>444</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (388), <code>avere</code> (335), <code>potere</code> (245), <code>dovere</code> (66)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>719</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>55</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (280), <code>essere</code> (175), <code>potere</code> (111), <code>dovere</code> (84)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>455</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (298), <code>essere</code> (93), <code>stare</code> (24), <code>volere</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>715</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (242), <code>avere</code> (160), <code>dovere</code> (99), <code>potere</code> (96)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>936</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>521</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (311), <code>potere</code> (217), <code>essere</code> (206), <code>dovere</code> (144)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>533</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>40</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (230), <code>essere</code> (125), <code>potere</code> (64), <code>dovere</code> (50)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>2,088</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>152</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (867), <code>essere</code> (556), <code>potere</code> (270), <code>dovere</code> (226)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>463</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>222</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (236), <code>essere</code> (107), <code>potere</code> (71), <code>dovere</code> (23)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>725</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>132</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>potere</code> (222), <code>avere</code> (194), <code>essere</code> (181), <code>dovere</code> (76)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>206</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>16</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>avei</code> (89), <code>ëse</code> (78), <code>poei</code> (26), <code>voei</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>355</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>aver</code> (166), <code>èsser</code> (160), <code>èstre</code> (19), <code>estar</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>320</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>212</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>aver</code> (234), <code>eser</code> (86)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>568</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>1,197</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>aura</code> (77), <code>a</code> (39), <code>es</code> (34), <code>ave</code> (33)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1,019</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,210</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (503), <code>ir</code> (341), <code>estar</code> (133), <code>haver</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>2,265</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>2,446</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (488), <code>ir</code> (408), <code>estar</code> (296), <code>dever</code> (221)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>250</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>241</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (59), <code>poder</code> (45), <code>estar</code> (31), <code>tinha</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>581</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>3,394</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>estar</code> (350), <code>ter</code> (128), <code>ir</code> (51), <code>ser</code> (40)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>806</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>993</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (261), <code>ir</code> (217), <code>estar</code> (199), <code>haver</code> (68)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>174</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>775</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (124), <code>haver</code> (29), <code>estar</code> (11), <code>vir</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>75</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>54</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ir</code> (33), <code>ter</code> (24), <code>vir</code> (11), <code>estar</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>83</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>19</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (32), <code>ir</code> (24), <code>estar</code> (13), <code>haver</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>414</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>101</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ir</code> (198), <code>estar</code> (152), <code>ter</code> (45), <code>ser</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>4,624</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,757</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>avea</code> (3,778), <code>vrea</code> (546), <code>fi</code> (300)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>1,986</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,076</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>avea</code> (1,719), <code>vrea</code> (154), <code>fi</code> (113)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>22,093</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,329</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>avea</code> (14,480), <code>vrea</code> (6,560), <code>putea</code> (612), <code>fi</code> (422)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>251</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>30</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>àere</code> (130), <code>èssere</code> (71), <code>pòdere</code> (28), <code>dèpere</code> (20)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>213</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>11</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>aviri</code> (83), <code>putiri</code> (52), <code>vuliri</code> (32), <code>stari</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>6,339</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>922</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>haber</code> (4,183), <code>poder</code> (1,283), <code>deber</code> (512), <code>estar</code> (300)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>3,233</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1,908</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>haber</code> (1,819), <code>poder</code> (915), <code>estar</code> (299), <code>deber</code> (181)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>301</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>94</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>haber</code> (150), <code>poder</code> (65), <code>estar</code> (61), <code>deber</code> (14)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>40</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>44</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>poder</code> (14), <code>estar</code> (9), <code>haber</code> (7), <code>ser</code> (5)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s1`): Fundació Privada Fira de Manresa **ha** **fet** un balanç de l' activitat de el Palau Firal durant els primers cinc mesos de l' any .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s7`): Miquilena , mientras tanto , se **ha** **convertido** una vez más desde que Chávez ocupa la Presidencia en el " comodín " de la partida , pues marcará la pauta sobre el inmediato futuro político .
- **`fr-GSD`** (`fr-ud-dev_00240`): Il commanda ensuite le Chicago ( CA-14 ) et se **vit** **confier** le commandement de la 14e division de sous-marins basée à Pearl Harbor .
- **`gl-TreeGal`** (`7`): … o autogoberno é de natureza fundamental e de que non **pode** ser **outorgado** nin limitado , os redactores de a proposta recibida por lo BNG defenden …
- **`it-ISDT`** (`isst_tanl-58`): I tre **avevano** da poco **lasciato** la cima e stavano cominciando la discesa .
- **`pt-Bosque`** (`CF885-1`): Apesar de **ter** **conseguido** a guarda de Natasha , Conceição está aflita .
- **`ro-RRT`** (`dev-7`): Din două una : ori viitorul **avea** să fie **la** fel cu prezentul , în care caz nu l- ar mai fi …
- **`lij-GLT`** (`bdl-c00-p003-s001`): Graçie de i çetroin , che me **son** **arrivæ** ; m' é arrivou ascì a vòstra lettia de a settemaña passâ , à …
- **`oc-TTB`** (`Jornalet_508_Atacs_languedocien.conllu.s5`): Las autoritats israelianas **an** pas **confirmat** cap de los dos atacs , mas o an fach de fonts diplomaticas …
- **`sc-ContSar`** (`casteddu-wiki-3`): **Est** **sedi** de s' artzipìscamu de s' Arcidiòtzesi de Casteddu puru .
- **`scn-STB`** (`amarasapi_5`): Nuḍḍu di li dui si la fidava a parrari , l' ùnici scrusci èranu i so ciati allintati e u ticchi-tacchi di lu muturi ca si **stava** **rifriddannu** .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): Premierement , l' en **doit** **savoir** que un homme qui achate terre la puet donner a qui que il veut …
- **`frm-ALTM`** (`1425_Style_1_2_1_1_6`): sur quoy est à noter que en France en accion personnel et civil , les nobles **doivent** estre **adjournés** hors VIIIe .
- **`pro-CronOc`** (`13th_Lagrasse_1230`): Per estiers cresatz que Karles **ha** **donada** Narbona ad .I. N' Aymeric que es de los pus nobles baros de Franssa e de los pus pros segon que ey ausit comtar .

</details>

</details>

<details id="q05-copula-constructions" class="ud-texts-box grew-query-box">
<summary><strong>05. Copula constructions (<code>cop</code> lemma inventory)</strong> — 1 pattern · 85,359 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q05-copula-constructions.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q05-copula-constructions.csv)

Extracts every `cop` relation and clusters by copula lemma to verify single-copula (`ESSE`) vs. dual-copula (`ESSE` + `STARE`) languages and spot any semi-copula leakage.

### Grew Queries

#### 1. All `cop` edges

```text
pattern { P -[cop]-> C }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20P%20-%5Bcop%5D-%3E%20C%20%7D&clust1_key=C.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | All `cop` edges | Top `C.lemma` (All `cop` edges) |
|---|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **4,697** | `ser` (3,898), `estar` (799) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **11,580** | `ser` (10,145), `estar` (1,429), `be` (5), `sein` (1) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **10,071** | `être` (10,067), `sum` (4) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **2,208** | `ser` (1,880), `estar` (328) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **13,275** | `essere` (13,274), `esse` (1) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **26,393** | `ser` (21,531), `estar` (4,321), `foi` (283), `era` (91), `foram` (35) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **12,139** | `fi` (12,139) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **121** | `ëse` (121) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **336** | `èsser` (302), `èstre` (17), `estar` (16), `èster` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **93** | `èssere` (93) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **141** | `essiri` (141) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **2,301** | `estre` (1,440), `est` (248), `estoit` (103), `fu` (88), `être` (82) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,349** | `être` (821), `est` (234), `estoit` (53), `sont` (40), `fu` (36) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **655** | `eser` (331), `es` (102), `son` (42), `sie` (30), `ere` (21) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **85,359** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q05-copula-constructions.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q05-copula-constructions.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">All <code>cop</code> edges</th>
<th class="lang-ud">Top <code>C.lemma</code> (All <code>cop</code> edges)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>4,697</strong></td>
<td class="lang-ca" style="text-align:left;"><code>ser</code> (3,898), <code>estar</code> (799)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>5,560</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (5,560)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>495</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (491), <code>sum</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>575</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (575)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>983</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (983)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>873</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (873)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>311</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (311)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>226</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (226)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>947</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (947)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>101</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (101)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>45</strong></td>
<td class="lang-frm" style="text-align:left;"><code>être</code> (45)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,304</strong></td>
<td class="lang-frm" style="text-align:left;"><code>être</code> (776), <code>est</code> (234), <code>estoit</code> (53), <code>sont</code> (40)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>82</strong></td>
<td class="lang-fro" style="text-align:left;"><code>être</code> (82)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>2,219</strong></td>
<td class="lang-fro" style="text-align:left;"><code>estre</code> (1,440), <code>est</code> (248), <code>estoit</code> (103), <code>fu</code> (88)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>392</strong></td>
<td class="lang-gl" style="text-align:left;"><code>ser</code> (335), <code>estar</code> (57)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>276</strong></td>
<td class="lang-gl" style="text-align:left;"><code>ser</code> (222), <code>estar</code> (54)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>1,540</strong></td>
<td class="lang-gl" style="text-align:left;"><code>ser</code> (1,323), <code>estar</code> (217)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>3,432</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (3,432)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>2,333</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (2,333)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>1,893</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (1,893)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>491</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (490), <code>esse</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>135</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (135)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>259</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (259)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>585</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (585)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>508</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (508)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>2,171</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (2,171)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>299</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (299)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>1,169</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (1,169)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>121</strong></td>
<td class="lang-lij" style="text-align:left;"><code>ëse</code> (121)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>336</strong></td>
<td class="lang-oc" style="text-align:left;"><code>èsser</code> (302), <code>èstre</code> (17), <code>estar</code> (16), <code>èster</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>331</strong></td>
<td class="lang-pro" style="text-align:left;"><code>eser</code> (331)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>324</strong></td>
<td class="lang-pro" style="text-align:left;"><code>es</code> (102), <code>son</code> (42), <code>sie</code> (30), <code>ere</code> (21)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>2,751</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (2,246), <code>estar</code> (505)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>2,196</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (1,695), <code>foi</code> (256), <code>estar</code> (83), <code>era</code> (80)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>316</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (163), <code>estar</code> (30), <code>foi</code> (27), <code>era</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>13,619</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (11,127), <code>estar</code> (2,492)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>2,490</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (2,246), <code>estar</code> (244)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>2,876</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (2,369), <code>estar</code> (507)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>609</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (511), <code>estar</code> (98)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>344</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (285), <code>estar</code> (59)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>468</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (392), <code>estar</code> (76)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>724</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (497), <code>estar</code> (227)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>2,135</strong></td>
<td class="lang-ro" style="text-align:left;"><code>fi</code> (2,135)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>1,849</strong></td>
<td class="lang-ro" style="text-align:left;"><code>fi</code> (1,849)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>8,155</strong></td>
<td class="lang-ro" style="text-align:left;"><code>fi</code> (8,155)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>93</strong></td>
<td class="lang-sc" style="text-align:left;"><code>èssere</code> (93)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>141</strong></td>
<td class="lang-scn" style="text-align:left;"><code>essiri</code> (141)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>5,615</strong></td>
<td class="lang-es" style="text-align:left;"><code>ser</code> (4,597), <code>estar</code> (1,018)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>5,605</strong></td>
<td class="lang-es" style="text-align:left;"><code>ser</code> (5,219), <code>estar</code> (380), <code>be</code> (5), <code>sein</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>240</strong></td>
<td class="lang-es" style="text-align:left;"><code>ser</code> (220), <code>estar</code> (20)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>120</strong></td>
<td class="lang-es" style="text-align:left;"><code>ser</code> (109), <code>estar</code> (11)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s4`): Segons Fira de Manresa , les estadístiques constaten que el Palau **és** un **equipament** ' viu ' .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s4`): Nadie sabe cuál **es** la nueva **fecha** que propone para las votaciones , ni si las quiere juntas o separadas , ni cuando va a reanudar la campaña .
- **`fr-GSD`** (`fr-ud-dev_00004`): … règne l' obscurité totale et une pression hydrostatique importante , **est** **riche** et varié : les chercheurs y découvrent de nouvelles espèces de bivalves , de …
- **`gl-TreeGal`** (`7`): … de todas as persoas e pobos a vivir en liberdade **é** **irrenunciábel** , e convencidos de que o dereito a o autogoberno é de natureza fundamental …
- **`it-ISDT`** (`isst_tanl-124`): Tutti gli esseri umani sanno di poter **essere** **più** di ciò che sono .
- **`pt-Bosque`** (`CF876-1`): Pequenos **são** **agentes** de as transformações
- **`ro-RRT`** (`dev-2`): Textul de dedesubt suna : FRATELE CEL MARE **ESTE** CU **OCHII** PE TINE .
- **`lij-GLT`** (`bdl-c00-p004-s001`): … che tegnî à Zena , me despiaxe de no poei **ëse** ve de nisciun **aggiutto** e de no poei ve dâ e informaçioin che ve servan …
- **`oc-TTB`** (`Kipling_Mowgli_2_languedocien.conllu.s19`): Furgaràn la Sèlva per lo cercar ... el **serà** **luènh** , mas nosautres e nòstres pichons , nos caldrà córrer , quand botaràn fuòc a la bauca .
- **`sc-ContSar`** (`casteddu-wiki-1`): Casteddu de Càlaris ( o a sa lestra Casteddu in sardu ) , **est** unu **comunu** italianu , cittadi cabu de s' isula de Sardinnia , Regioni Autonoma de s' Italia .
- **`scn-STB`** (`amarasapi_5`): Nuḍḍu di li dui si la fidava a parrari , l' ùnici scrusci **èranu** i so **ciati** allintati e u ticchi-tacchi di lu muturi ca si stava rifriddannu .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … n' en porroit donner que le tiers que ce ne **fust** **don** desavenant .
- **`frm-ALTM`** (`1425_Style_1_2_1_1_9`): D' iceulx adjournemens **est** ung **général** à respondre à aucun contre autre à tout ce qu' il lui vouldroit demander et contre lui requerre :
- **`pro-CronOc`** (`13th_Lagrasse_1233`): … per cert que 'l poder ni la deitat de Mahomet **res** no **es** , em per amor d' aysso yeu me farey bateiar , e la …

</details>

</details>

<details id="q06-negation-polarity" class="ud-texts-box grew-query-box">
<summary><strong>06. Negation (<code>Polarity=Neg</code>, <code>PronType=Neg</code>, <code>advmod:neg</code>, French <code>ne</code>)</strong> — 6 patterns · 40,767 matches in 12/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q06-negation-polarity.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q06-negation-polarity.csv)

Audits sentence negation features and relations: `Polarity=Neg` UPOS distribution, Romanian's rule withholding `Polarity=Neg` from `PRON`/`DET`, Italian's `advmod:neg`, and French's `ne` (`PART` in `ParTUT` vs. `ADV` elsewhere).

### Grew Queries

#### 1. `Polarity=Neg` (all)

```text
pattern { X [Polarity=Neg] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPolarity%3DNeg%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `Polarity=Neg` on `PRON`/`DET`

```text
pattern { X [Polarity=Neg, upos=PRON|DET] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPolarity%3DNeg%2C%20upos%3DPRON%7CDET%5D%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `PronType=Neg`

```text
pattern { X [PronType=Neg] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPronType%3DNeg%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `advmod:neg`

```text
pattern { V -[advmod:neg]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Badvmod%3Aneg%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `ne` as `PART`

```text
pattern { X [lemma="ne", upos=PART] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5Blemma%3D%22ne%22%2C%20upos%3DPART%5D%20%7D&clust1_key=X.form" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 6. `ne` as `ADV`

```text
pattern { X [lemma="ne", upos=ADV] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5Blemma%3D%22ne%22%2C%20upos%3DADV%5D%20%7D&clust1_key=X.form" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `Polarity=Neg` (all) | `Polarity=Neg` on `PRON`/`DET` | `PronType=Neg` | `advmod:neg` | `ne` as `PART` | `ne` as `ADV` | Top `X.upos` (`Polarity=Neg` (all)) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **2,992** | 0 | **1** | 0 | 0 | 0 | `ADV` (2,985), `INTJ` (7) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **5,991** | 0 | **805** | 0 | 0 | 0 | `ADV` (5,955), `CCONJ` (28), `INTJ` (4), `PART` (4) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **6,150** | 0 | **477** | 0 | **190** | **3,140** | `ADV` (5,948), `PART` (190), `SCONJ` (7), `INTJ` (5) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **515** | 0 | **47** | 0 | 0 | 0 | `ADV` (333), `PART` (120), `ADP` (47), `CCONJ` (15) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **176** | 0 | **8,863** | **1,465** | 0 | **39** | `ADV` (127), `INTJ` (48), `NOUN` (1) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **3,528** | 0 | **52** | 0 | 0 | 0 | `ADV` (3,526), `NOUN` (2) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **13,028** | 0 | **1,174** | 0 | 0 | **2** | `ADV` (8,509), `PART` (2,190), `SCONJ` (972), `VERB` (726), `CCONJ` (600) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | 0 | 0 | **18** | 0 | 0 | 0 | — |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | 0 | **1** | **19** | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **55** | 0 | 0 | 0 | 0 | 0 | `ADV` (55) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **2** | 0 | **157** | 0 | 0 | 0 | `INTJ` (2) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **5,119** | **195** | 0 | 0 | 0 | **1,402** | `ADV` (4,922), `PRON` (195), `CCONJ` (2) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,236** | 0 | **101** | 0 | 0 | **73** | `ADV` (1,236) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **1,975** | **221** | **39** | 0 | 0 | 0 | `ADV` (1,319), `CCONJ` (267), `ADP` (166), `DET` (158), `PRON` (63) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **40,767** | **416** | **11,734** | **1,465** | **191** | **4,675** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q06-negation-polarity.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q06-negation-polarity.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>Polarity=Neg</code> (all)</th>
<th class="lang-ud"><code>Polarity=Neg</code> on <code>PRON</code>/<code>DET</code></th>
<th class="lang-ud"><code>PronType=Neg</code></th>
<th class="lang-ud"><code>advmod:neg</code></th>
<th class="lang-ud"><code>ne</code> as <code>PART</code></th>
<th class="lang-ud"><code>ne</code> as <code>ADV</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>Polarity=Neg</code> (all))</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>2,992</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>1</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>ADV</code> (2,985), <code>INTJ</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>3,237</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>225</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1,636</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (3,233), <code>INTJ</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>287</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>644</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (287)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>792</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>54</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>405</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (791), <code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>500</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>68</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>78</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (497), <code>SCONJ</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>747</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>70</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>220</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (743), <code>SCONJ</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>315</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>44</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>190</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>PART</code> (190), <code>ADV</code> (125)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>221</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>16</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>128</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (221)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>51</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>28</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (51)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>101</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>73</strong></td>
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,236</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>ADV</code> (1,236)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>383</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>282</strong></td>
<td class="lang-fro" style="text-align:left;"><code>ADV</code> (383)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>4,736</strong></td>
<td class="lang-fro"><strong>195</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>1,120</strong></td>
<td class="lang-fro" style="text-align:left;"><code>ADV</code> (4,539), <code>PRON</code> (195), <code>CCONJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>277</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADV</code> (215), <code>ADP</code> (47), <code>CCONJ</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>118</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADV</code> (118)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>120</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>47</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>PART</code> (120)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>15</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,971</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>39</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,950</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (29), <code>ADV</code> (9), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,493</strong></td>
<td class="lang-it"><strong>1,465</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>39</strong></td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>737</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>92</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (2), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>221</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>328</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>299</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,453</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>117</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (117)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>319</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>18</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>1</strong></td>
<td class="lang-oc"><strong>19</strong></td>
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>476</strong></td>
<td class="lang-pro"><strong>86</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>ADV</code> (333), <code>CCONJ</code> (56), <code>PRON</code> (45), <code>DET</code> (41)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>1,499</strong></td>
<td class="lang-pro"><strong>135</strong></td>
<td class="lang-pro"><strong>39</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>ADV</code> (986), <code>CCONJ</code> (211), <code>ADP</code> (165), <code>DET</code> (117)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1,367</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>45</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADV</code> (1,367)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>1,490</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>7</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADV</code> (1,488), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>106</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADV</code> (106)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>565</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADV</code> (565)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>1,629</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>338</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>2</strong></td>
<td class="lang-ro" style="text-align:left;"><code>PART</code> (1,626), <code>ADV</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>1,535</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>49</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>SCONJ</code> (972), <code>PART</code> (563)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>9,864</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>787</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>ADV</code> (8,506), <code>VERB</code> (726), <code>CCONJ</code> (600), <code>AUX</code> (31)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>55</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>ADV</code> (55)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>2</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>157</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>INTJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>3,798</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>539</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (3,795), <code>INTJ</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>1,897</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>250</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (1,866), <code>CCONJ</code> (28), <code>PART</code> (2), <code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>130</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>2</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (128), <code>PART</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>166</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>14</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (166)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (12 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s2`): En aquest temps , el Palau ha acollit 13 activitats diverses , a banda de els certàmens firals de gran format , algunes de les quals **no** s' han obert a el públic .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s8`): Si el TSJ **no** lo remedia a el admitir un recurso de la Defensoría de el Pueblo para evitar …
- **`fr-GSD`** (`fr-ud-dev_00008`): Les compagnies aériennes à bas coût **ne** connaissent pas la crise .
- **`gl-TreeGal`** (`7`): … a o autogoberno é de natureza fundamental e de que **non** pode ser outorgado nin limitado , os redactores de a proposta recibida por lo BNG …
- **`it-ISDT`** (`isst_tanl-864`): " Ma **no** , non è così - replica Ante - .
- **`pt-Bosque`** (`CF876-2`): Já **não** é correto pensar que o progresso técnico é um privilégio de as grandes empresas
- **`ro-RRT`** (`dev-1`): … iute prin ușile de sticlă ale Blocului Victoria , deși **nu** destul de repede pentru a împiedica un vârtej de praf și nisip să pătrundă o …
- **`sc-ContSar`** (`NEW-casteddu-wiki-6`): Infatis **no** s' intendit prus de " Carales " , ma de " Santa Ìgia " ( Santa Gilla , Santa Illa , it. Santa Cecilia ) .
- **`scn-STB`** (`amarasapi_16`): « Ca comu **no** ! Quannu a vinnìu u cristianu cchiù cuntenti di lu munnu era , stava fitennu ḍḍa cosa . »
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … l' avoit tenue par ans et par jors , il **n'** en porroit donner que le tiers que ce ne fust don desavenant .
- **`frm-PROFITEROLE`** (`71`): mais le neu de ceste matière **ne** luy fut jamais descouvert
- **`pro-CronOc`** (`13th_Lagrasse_1232`): mays **no** o vol far ni pas Narbona no pot retenir mal son grat .

</details>

</details>

<details id="q07-expletives-se" class="ud-texts-box grew-query-box">
<summary><strong>07. Pronominals &amp; expletives (<code>expl</code> and <code>expl:*</code> subtypes)</strong> — 7 patterns · 21,152 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q07-expletives-se.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q07-expletives-se.csv)

Maps the fragmentation of reflexive, passive, impersonal, subject, possessive, and clitic-doubling expletives (`il se passe quelque chose`, `si dice`, `se vende`, etc.) across bare `expl` and 6 language-specific `expl:*` subtypes.

### Grew Queries

#### 1. Bare `expl`

```text
pattern { V -[expl]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `expl:pv`

```text
pattern { V -[expl:pv]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Apv%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `expl:pass`

```text
pattern { V -[expl:pass]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Apass%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `expl:impers`

```text
pattern { V -[expl:impers]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Aimpers%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `expl:subj`

```text
pattern { V -[expl:subj]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Asubj%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 6. `expl:poss`

```text
pattern { V -[expl:poss]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Aposs%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 7. `expl:comp`

```text
pattern { V -[expl:comp]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Acomp%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | Bare `expl` | `expl:pv` | `expl:pass` | `expl:impers` | `expl:subj` | `expl:poss` | `expl:comp` | Top `X.lemma` (Bare `expl`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **175** | **1** | **518** | **500** | 0 | 0 | 0 | `ell` (135), `en` (34), `el` (3), `jo` (2), `que` (1) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **504** | **8,636** | **2,415** | **371** | 0 | 0 | 0 | `él` (483), `yo` (21) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **833** | **1,773** | **853** | 0 | **2,323** | 0 | **778** | `se` (395), `il` (244), `lui` (93), `o` (52), `y` (21) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **619** | 0 | **68** | 0 | 0 | 0 | 0 | `se` (528), `lle` (53), `me` (15), `nos` (12), `o` (9) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **8,197** | **1,390** | **599** | **1,235** | 0 | 0 | 0 | `si` (4,914), `ci` (2,027), `mi` (284), `vi` (192), `ne` (175) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **2,463** | **1,437** | **797** | **825** | 0 | 0 | 0 | `se` (2,405), `me` (36), `nos` (10), `ele` (4), `este` (2) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **2,365** | **15,005** | **2,157** | **286** | 0 | **774** | 0 | `el` (1,821), `eu` (214), `tu` (183), `care` (27), `acesta` (24) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **197** | **63** | **13** | **21** | 0 | 0 | 0 | `o` (138), `ghe` (39), `ne` (13), `ti` (4), `scià` (2) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **378** | 0 | 0 | 0 | 0 | 0 | 0 | `se` (232), `i` (53), `ne` (22), `te` (19), `me` (16) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **117** | 0 | 0 | **2** | 0 | 0 | 0 | `si` (71), `nche` (14), `bi` (11), `nde` (7), `su` (4) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **328** | **3** | **1** | **11** | 0 | 0 | 0 | `si` (176), `ci` (85), `mi` (25), `ni` (22), `ti` (15) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **2,156** | 0 | **4** | 0 | 0 | 0 | 0 | `il` (505), `se1` (424), `s'` (420), `se` (327), `soi` (247) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,883** | 0 | **20** | 0 | 0 | 0 | 0 | `se1` (667), `il` (648), `se` (258), `s'` (156), `me` (46) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **937** | 0 | 0 | 0 | 0 | 0 | 0 | `se` (654), `s'` (84), `y` (61), `-s` (39), `vos` (18) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **21,152** | **28,308** | **7,445** | **3,251** | **2,323** | **774** | **778** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q07-expletives-se.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q07-expletives-se.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">Bare <code>expl</code></th>
<th class="lang-ud"><code>expl:pv</code></th>
<th class="lang-ud"><code>expl:pass</code></th>
<th class="lang-ud"><code>expl:impers</code></th>
<th class="lang-ud"><code>expl:subj</code></th>
<th class="lang-ud"><code>expl:poss</code></th>
<th class="lang-ud"><code>expl:comp</code></th>
<th class="lang-ud">Top <code>X.lemma</code> (Bare <code>expl</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>175</strong></td>
<td class="lang-ca"><strong>1</strong></td>
<td class="lang-ca"><strong>518</strong></td>
<td class="lang-ca"><strong>500</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>ell</code> (135), <code>en</code> (34), <code>el</code> (3), <code>jo</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1,017</strong></td>
<td class="lang-fr"><strong>686</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>931</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>211</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>623</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>se</code> (375), <code>il</code> (244), <code>te</code> (2), <code>si</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>242</strong></td>
<td class="lang-fr"><strong>57</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>237</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>44</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>118</strong></td>
<td class="lang-fr"><strong>24</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>314</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>245</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>74</strong></td>
<td class="lang-fr"><strong>37</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>425</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>224</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>131</strong></td>
<td class="lang-fr"><strong>82</strong></td>
<td class="lang-fr"><strong>27</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>lui</code> (93), <code>y</code> (20), <code>en</code> (7), <code>nous</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>77</strong></td>
<td class="lang-fr"><strong>13</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>83</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>28</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>131</strong></td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>333</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>26</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>79</strong></td>
<td class="lang-fr"><strong>32</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>o</code> (52), <code>se</code> (20), <code>a</code> (2), <code>en</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>64</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>il</code> (33), <code>se</code> (31)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,819</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>20</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>se1</code> (667), <code>il</code> (615), <code>se</code> (227), <code>s&#x27;</code> (156)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>139</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>se</code> (75), <code>il</code> (60), <code>vous</code> (3), <code>je</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>2,017</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>4</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>il</code> (445), <code>se1</code> (424), <code>s&#x27;</code> (420), <code>se</code> (252)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>289</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>se</code> (223), <code>lle</code> (40), <code>nos</code> (9), <code>me</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>330</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>se</code> (305), <code>lle</code> (13), <code>me</code> (6), <code>nos</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>68</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>2,181</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>374</strong></td>
<td class="lang-it"><strong>424</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (1,513), <code>ci</code> (467), <code>se</code> (47), <code>vi</code> (44)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>2,528</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>52</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (1,888), <code>ci</code> (396), <code>vi</code> (72), <code>mi</code> (51)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>107</strong></td>
<td class="lang-it"><strong>1,390</strong></td>
<td class="lang-it"><strong>137</strong></td>
<td class="lang-it"><strong>296</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ne</code> (44), <code>egli</code> (20), <code>se</code> (14), <code>ci</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>608</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it"><strong>60</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ci</code> (370), <code>si</code> (89), <code>mi</code> (51), <code>ce</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>98</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>7</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (50), <code>mi</code> (16), <code>ci</code> (15), <code>ne</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>267</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (161), <code>ci</code> (83), <code>vi</code> (7), <code>mi</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>288</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it"><strong>62</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (212), <code>ci</code> (53), <code>mi</code> (10), <code>vi</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>277</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>18</strong></td>
<td class="lang-it"><strong>58</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ci</code> (114), <code>si</code> (112), <code>ce</code> (13), <code>mi</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>1,057</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>56</strong></td>
<td class="lang-it"><strong>191</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ci</code> (390), <code>si</code> (364), <code>mi</code> (87), <code>ti</code> (54)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>227</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (172), <code>ci</code> (34), <code>ne</code> (10), <code>mi</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>559</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it"><strong>84</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (350), <code>ci</code> (99), <code>c&#x27;</code> (43), <code>vi</code> (29)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>197</strong></td>
<td class="lang-lij"><strong>63</strong></td>
<td class="lang-lij"><strong>13</strong></td>
<td class="lang-lij"><strong>21</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>o</code> (138), <code>ghe</code> (39), <code>ne</code> (13), <code>ti</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>378</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>se</code> (232), <code>i</code> (53), <code>ne</code> (22), <code>te</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>375</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>se</code> (327), <code>vos</code> (17), <code>nos</code> (12), <code>me</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>562</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>se</code> (327), <code>s&#x27;</code> (84), <code>y</code> (61), <code>-s</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>985</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>4</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (980), <code>ele</code> (4), <code>eu</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>231</strong></td>
<td class="lang-pt"><strong>505</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (231)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>93</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>2</strong></td>
<td class="lang-pt"><strong>839</strong></td>
<td class="lang-pt"><strong>793</strong></td>
<td class="lang-pt"><strong>253</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>este</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>544</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>161</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (521), <code>me</code> (16), <code>nos</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>359</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>319</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (358), <code>nos</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>103</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>60</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (93), <code>me</code> (6), <code>nos</code> (2), <code>que</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>119</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>27</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (109), <code>me</code> (8), <code>mesmo</code> (1), <code>todo</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>120</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>5</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (113), <code>me</code> (6), <code>sem</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>555</strong></td>
<td class="lang-ro"><strong>2,246</strong></td>
<td class="lang-ro"><strong>1,134</strong></td>
<td class="lang-ro"><strong>130</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>613</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>el</code> (530), <code>eu</code> (10), <code>tu</code> (5), <code>unul</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>97</strong></td>
<td class="lang-ro"><strong>551</strong></td>
<td class="lang-ro"><strong>704</strong></td>
<td class="lang-ro"><strong>20</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>38</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>el</code> (92), <code>sine</code> (3), <code>un</code> (1), <code>acesta</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>1,713</strong></td>
<td class="lang-ro"><strong>12,208</strong></td>
<td class="lang-ro"><strong>319</strong></td>
<td class="lang-ro"><strong>136</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>123</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>el</code> (1,199), <code>eu</code> (204), <code>tu</code> (178), <code>care</code> (27)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>117</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>2</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>si</code> (71), <code>nche</code> (14), <code>bi</code> (11), <code>nde</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>328</strong></td>
<td class="lang-scn"><strong>3</strong></td>
<td class="lang-scn"><strong>1</strong></td>
<td class="lang-scn"><strong>11</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>si</code> (176), <code>ci</code> (85), <code>mi</code> (25), <code>ni</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>299</strong></td>
<td class="lang-es"><strong>3,215</strong></td>
<td class="lang-es"><strong>2,233</strong></td>
<td class="lang-es"><strong>365</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>él</code> (285), <code>yo</code> (14)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>204</strong></td>
<td class="lang-es"><strong>5,334</strong></td>
<td class="lang-es"><strong>11</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>él</code> (197), <code>yo</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es"><strong>3</strong></td>
<td class="lang-es"><strong>120</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>él</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>84</strong></td>
<td class="lang-es"><strong>51</strong></td>
<td class="lang-es"><strong>5</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-107-7-s11`): Pel que fa a les seccions , se **n'** han **creat** de noves .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s10`): … falta de experiencia " y a sus cinco miembros se **les** ha **prohibido** la salida de el país , mientras son investigados judicialmente por su comportamiento …
- **`fr-ALTS`** (`1563-1569_Guern_1_1_95_1_2`): Et aprés avoir dit cela , a la mesme heure il fut pryntz de mal , en sorte que il ne **se** pouvoet **aynder** bien l' espasse de ung moes .
- **`gl-TreeGal`** (`12`): … Estado español e con a Unión Europea " e " **Galiza** , en a súa condición de nación , integra **se** libre e paccionadamente como Comunidade …
- **`it-ISDT`** (`isst_tanl-141`): **Vi** **sono** migliaia di casi di questo genere .
- **`pt-Bosque`** (`CF877-4`): As outras três pessoas que estavam em o carro conseguiram **se** **salvar** .
- **`ro-RRT`** (`dev-7`): … fie la fel cu prezentul , în care caz nu **l-** ar mai fi **ascultat** nimeni pe el , ori avea să fie altfel decât prezentul …
- **`lij-GLT`** (`bdl-c00-p005-s001`): … dî se quello comercio , sorviatutto de sti tempi , **o** pòsse **dâ** bon fruto : quella scignoa lombarda che oua a l' é à Nervi …
- **`oc-TTB`** (`Wiki_Tambornet_languedocien.conllu.s33`): La mandolina **s'** **utiliza** pas que per l' engatjament e per permetre a la pelòta d' anar pus luènh pus aisidament e per li balhar un efièch .
- **`sc-ContSar`** (`casteddu-wiki-8`): … arta arrenda a intru de is cittadis italianas , ca **si** podit **cumparai** cun cussa de cittadis comenti Torinu , Vicentza e Genua .
- **`scn-STB`** (`amarasapi_3`): Ci sautau u cori di na manera ca **si** lu **sintìa** nta la gula .
- **`fro-ALTM`** (`1314_Atir_1_1_2_1_1`): … qui prent charete por moute ou por champart et veüe **s'** en **asiet** , que la veüe ne puet estre fete , se l' en ne …
- **`frm-ALTM`** (`1425_Style_1_1_1_1_1`): **Il** **est** à noter que l' en ne plaide en aucunes festes de Nostre Dame à …
- **`pro-CronOc`** (`13th_Lagrasse_1231`): E , si Matran mo marit **se** **volia** bateiar , Narbona e tota l' autra terra li rendria ,

</details>

</details>
