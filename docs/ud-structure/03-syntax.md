# 1.3. Syntax

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Basic principles · [UD General Guideline ↗](https://universaldependencies.org/u/overview/syntax.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a></li><li><a href="#/grew-results/q14-xcomp-vs-advcl">14. Subordination: xcomp vs. advcl, advcl:pred, and acl:inf</a></li></ul></div>


## 1. UD General Reference

> UD syntax is based on **primacy of content words** (function words like adpositions, auxiliaries, copulas, determiners, and subordinators depend on content heads), a three-way distinction between **core arguments**, **obliques**, and **modifiers**, and uniform treatment of coordination and clausal subordination.

Official UD page: [https://universaldependencies.org/u/overview/syntax.html](https://universaldependencies.org/u/overview/syntax.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 14/14 curated varieties** · Covered by all 14 curated varieties.

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Syntax › Core Arguments, Oblique Arguments and Adjuncts`, `Syntax › Relations Overview` | — | — | 1,023 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Syntax`, `Syntax › Core Arguments, Oblique Arguments and Adjuncts`, `Syntax › Relations Overview` | — | — | 1,632 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Syntax`, `Syntax › Core Arguments, Oblique Arguments and Adjuncts`, `Syntax › Relations Overview` | [`syntax.md`](/languages/fr/syntax) | — | 609 | [Docs](/languages/fr/) |
| ✓ **Galician** | `gl` | Tier 1 | `Syntax` | — | — | 106 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | `Syntax` | — | — | 911 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | `Syntax` | [`syntax.md`](/languages/pt/syntax) | — | 55 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Syntax › Core Arguments, Oblique Arguments and Adjuncts`, `Relations Overview` | — | — | 438 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | `Syntax`, `Syntax › Relations Overview` | — | — | 135 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | `Syntax` | — | — | 58 | [Docs](/languages/oc/) |
| ✓ **Sardinian** | `sc` | Tier 2 | `Syntax › Word Order and Core Arguments`, `Syntax › Relation Subtypes` | — | — | 136 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | `Syntax` | — | — | 281 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | `Syntax` | — | — | 144 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | `Syntax` | — | — | 112 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | `Syntax` | — | — | 82 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/03-syntax.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/03-syntax.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (14 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 1,045 words</summary>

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

**Source: `index.md` — Relations Overview** ([open full Catalan docs](/languages/ca/))

* The following relation subtypes are used in Catalan:
  * [`acl:relcl`](https://universaldependencies.org/u/dep/acl.html) for relative clauses
  * [`nsubj:pass`](https://universaldependencies.org/u/dep/nsubj.html) for nominal subjects of passive verbs
  * [`csubj:pass`](https://universaldependencies.org/u/dep/csubj.html) for clausal subjects of passive verbs
  * [`aux:pass`](https://universaldependencies.org/u/dep/aux.html) for passive auxiliaries
* The following relation types are not used in Catalan at all:
  [`clf`](https://universaldependencies.org/u/dep/clf.html), [`dislocated`](https://universaldependencies.org/u/dep/dislocated.html), [`iobj`](https://universaldependencies.org/u/dep/iobj.html)

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 1,662 words</summary>

**Source: `index.md` — Syntax** ([open full Spanish docs](/languages/es/))

This is an overview only. For more detailed discussion and examples, see the list of [Spanish relations](/languages/es/dep/).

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

**Source: `index.md` — Relations Overview** ([open full Spanish docs](/languages/es/))

* The following relation subtypes are used in Spanish:
  * [`acl:relcl`](https://universaldependencies.org/languages/es/dep/acl) for relative clauses
  * [`nsubj:pass`](https://universaldependencies.org/languages/es/dep/nsubj-pass) for nominal subjects of passive verbs
  * [`csubj:pass`](https://universaldependencies.org/languages/es/dep/csubj-pass) for clausal subjects of passive verbs
  * [`aux:pass`](https://universaldependencies.org/languages/es/dep/aux-pass) for passive auxiliaries
  * [`expl:pv`](https://universaldependencies.org/u/dep/expl.html) for obligatory reflexive pronouns attached to pronominal (inherently reflexive) verbs
  * [`expl:pass`](https://universaldependencies.org/u/dep/expl.html) for reflexive pronouns in reflexive passive constructions
  * [`obl:arg`](https://universaldependencies.org/u/dep/obl.html) for oblique arguments, in particular recipients/beneficiaries coded as dative pronouns or phrases with the preposition _a_
* The following relation types are not used in Spanish at all:
  [`clf`](https://universaldependencies.org/u/dep/clf.html), [`iobj`](https://universaldependencies.org/languages/es/dep/iobj)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 645 words</summary>

**Source: `index.md` — Syntax** ([open full French docs](/languages/fr/))

This is an overview only. For more detailed discussion and examples, see the list of [French relations](/languages/fr/dep/).

**Source: `index.md` — Core Arguments, Oblique Arguments and Adjuncts** ([open full French docs](/languages/fr/))

- The dominant word order in French is SVO, but other word orders are also possible.
- Nominal subject ([`nsubj`](https://universaldependencies.org/languages/fr/dep/nsubj)) is generally a bare noun phrase without preposition.
  If it is a personal pronoun, it must be in the nominative form.
  The morphology of a finite verb (or auxiliary) cross-references the person and number of its subject.
- Direct nominal object ([`obj`](https://universaldependencies.org/languages/fr/dep/obj)) is a bare noun phrase or a pronoun with accusative case.
  The accusative pronoun is a clitic and its position in the word order is fixed, the pronoun is before the verb (exept when `Mood=Imp`).
- The relation [`iobj`](https://universaldependencies.org/languages/fr/dep/iobj) is used for indirect object when they are pronoun and they come with no preposition.
- The relation [`obl`](https://universaldependencies.org/languages/fr/dep/obl) for oblique argument is given with subtype `arg` or `mod` in most treebanks (see table below).

**Source: `index.md` — Relations Overview** ([open full French docs](/languages/fr/))

The following relation subtypes are used in French:

| Corpus | FQB | GSD | ParisStories | ParTUT | PUD | Rhapsodie | Sequoia |
|---|---|---|---|---|---|---|---|
| acl:relcl | 77 | 3240 | 310 | 301 | 227 | 507 | 520 |
| advcl:cleft | 17 | 212 | 40 |  |  | 78 | 20 |
| aux:caus | 3 | 250 | 16 | 13 | 9 | 27 | 34 |
| aux:pass | 247 | 3401 | 105 | 241 | 226 | 134 | 759 |
| aux:tense | 503 | 3837 | 1012 |  | 568 | 492 | 948 |
| csubj:pass |  | 26 |  | 1 | 2 | 1 | 4 |
| dep:comp |  | 15 | 27 |  |  | 40 | 5 |
| expl:comp | 176 | 211 | 298 |  | 28 | 293 | 44 |
| expl:pass |  | 687 | 23 |  |  | 33 | 57 |
| expl:pv |  | 1017 | 49 |  | 2 |  | 242 |
| expl:subj | 333 | 931 | 314 |  | 83 | 425 | 237 |
| flat:foreign | 131 | 1075 |  | 3 | 113 | 6 | 136 |
| flat:name | 581 | 7005 | 31 | 61 | 252 | 161 | 807 |
| iobj:agent |  | 24 | 1 | 1 |  |  | 1 |
| nmod:appos |  |  | 4 |  |  | 121 |  |
| nsubj:caus | 1 | 132 | 4 | 4 | 4 | 14 | 16 |
| nsubj:outer |  | 23 | 23 |  |  | 14 | 3 |
| nsubj:pass | 240 | 3666 | 41 | 224 | 200 | 123 | 620 |
| obj:agent |  | 111 | 3 | 9 | 4 |  | 12 |
| obj:lvc |  | 554 | 84 |  |  | 68 | 2 |
| obl:agent | 30 | 1554 | 2 | 69 | 1 | 3 | 281 |
| obl:arg | 570 | 8670 | 508 |  | 80 | 812 | 1608 |
| obl:mod | 611 | 15927 | 1057 |  | 81 | 1118 | 2392 |
| parataxis:insert |  | 183 |  |  |  | 15 | 126 |
| parataxis:parenth |  |  | 27 |  |  | 39 |  |

**Source: `syntax.md`** ([open full French docs](/languages/fr/))

****
Syntax

The syntactic annotation in the French UD treebank follows the general guidelines.
The main sub-relations used in French corpora are:

- _acl:relcl_ for relative clauses
- _advcl:cleft_ for cleft constructions
- _aux:caus_, _aux:pass_ and _aux:tense_ for more fine grained annotation of _aux_ relation
- _obl:mod_ and _obl:arg_

</details>

<details>
<summary><strong>Galician (<code>gl</code>)</strong> — 114 words</summary>

**Source: `index.md` — Syntax** ([open full Galician docs](/languages/gl/))

* Galician uses 33 universal relations and 4 subtypes.
* Although Galician is a SVO language, word order is relatively free, so one can find sentences following VSO, SOV, etc.
* Galician is a pro-drop language, so subjects are frequently elided.
* The verbs *ser*, *estar*, and *parecer* are copulative.
* The following subtypes are used in Galician (currently only in the Galician-TreeGal and Galician-PUD treebanks):
  * [`aux:pass`](https://universaldependencies.org/u/dep/aux.html) for passive auxiliaries.
  * [`flat:name`](https://universaldependencies.org/u/dep/flat.html) for exocentric complex names.
  * [`flat:foreign`](https://universaldependencies.org/u/dep/flat.html) for foreign complex names with different structures.
  * [`nsubj:pass`](https://universaldependencies.org/u/dep/nsubj.html) for nominal subjects of passive verbs.

For more information, see the README file of each Galician UD treebank.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 888 words</summary>

**Source: `index.md` — Syntax** ([open full Italian docs](/languages/it/))

In Italian, UD relations that can designate core arguments are nsubj, obj and iobj for nominal arguments, and ccomp, xcomp and csubj for clausal arguments. In particular:
* in Italian, core arguments always appear as bare nominals with no adposition;
* relative order of core arguments: although the linear order of elements in a sentence is not rigidly defined, Italian *nsubj* and *obj* relations show preferences about their position with respect to the governing verb. Italian is a SVO language, which means that *nsubj* typically occurs in pre-verbal position, while *obj*'s canonical position is usually post-verbal;
* _nsubj_ agrees in number and person with the governing verb. Consider as an example the sentence _Al balcone si affacciano donne anziane_ "old women overlook the balcony" where the nominal subject is represented as *nsubj(affacciano, donne)*.
* the *nsubj* role is only applied to semantic arguments of a predicate. When there is an empty argument in a grammatical subject position (sometimes called a pleonastic or expletive), it is labeled as an *expl* subtype, i.e.:
  * *expl:impers*, marking the impersonal use of clitic pronouns (used as an undefined subject), e.g. _Si può procedere_ "we can proceed"  expl:impers(procedere, si);
  * *expl:pass*, marking passive constructions, e.g. _domani si apre la mostra_ "tomorrow the exhibition opens" expl:pass(aprire,si);
* Italian is a pro-drop language, thus subjects can be omitted: the features of the subject can be inferred from the inflectional morphological features associated with the verb;
* _iobj_ refers to the indirect object of a verb only when realized as a dative pronominal clitic complement. In Italian *iobj* only appears in the form of a clitic pronoun, as in *dovranno cercarsi un lavoro* "(they) will have to look for a job" with iobj(cercare,si). When the indirect object is realized as a prepositional phrase, it is labeled as *obl* (e.g.  *Dare a qualcuno qualcosa*, "give something to someone", obl(dare,qualcuno)).

Dependency analysis of clitic pronouns
* Clitics are a subtype of the class of personal pronouns, differing from tonic personal pronouns in many respects. While tonic personal and clitic pronouns are rather uniform in their functional and referential characteristics, they are clearly differentiated on the morphological and syntactic levels. In Italian, the dependency relations used to annotate clitics are *obj*, *iobj* (see above), *expl*, *expl:impers* (see above) and *expl:pass*. In particular:
  * Whenever possible, clitic pronouns are assigned a label that reflects their grammatical function. For this reason, if the pronoun appears in a reflexive construction of a transitive or intransitive active verb, then it’s treated as *dobj* or *iobj* (see above). The *dobj* relation is used to mark real reflexive constructions where the clitic pronoun is a direct object of the verb, e.g. *la bambina si lava* "the girl washes herself" dobj(lavare,si);
  * clitics can also be used to mark passive and impersonal constructions: see the relation subtypes *expl:pass* and *expl:impers*, exemplified above;
  * *expl* is used for expletive or pleonastic nominals (nominal core arguments of a predicate but which do not themselves satisfy any of the semantic roles of the predicate), as in pronominal verbs where clitics do not have a semantic role, such as *rompersi* "break" or *vergognarsi* "feel ashamed".
Copula
* The only copular verb for Italian is the verb *essere* "to be". It is used in equational, attributional, locative, possessive and benefactory nonverbal clauses, as detailed below.

  * Equation
*Loro sono amici* "they are friends"
cop(amici,sono)
nsubj(amici,loro)
  * Attribution
*I cinque sarebbero tutti immigrati clandestini*  "The five would all be illegal immigrants"
cop(immigrati,sarebbero)
nsubj(immigrati,cinque)
  * Location
*Anna è a Roma* "Anna is in Rome"
cop(Roma,è)
nsubj(Roma,Anna)
case(Roma,in)
  * Possession
  *La scultura è del pachistano Hamad Butt*  "The sculpture is by the Pakistani Hamad Butt"
cop(pachistano,è)
nsubj(pachistano,scultura)
case(pachistano,di)
  * Benefactory
  *Il libro è per Anna* "The book is for Anna"
cop(Anna,è)
nsubj(Anna,libro)
case(Anna,per)
* There are cases where the verb *essere* is not marked as copula, thus becoming the main verb of the clause. This analysis is generally adopted in the following cases:
  * presentational or existential constructions
	E.g. *Vi sono migliaia di casi di questo genere* "there are thousands of cases of this type"
	expl(sono,Vi)
	nsubj(sono,migliaia)
	root(ROOT,sono)
  * when the argument of the verb essere is a subordinate clause
	E.g. *La verità è che la spesa sanitaria sta esplodendo* "the truth is that that health spending is exploding"
	nsubj(è,verità)
	root(ROOT,è)
	ccomp(è,esplodendo)


* The following subtypes are used in Italian:
  * [`acl:relcl`](https://universaldependencies.org/languages/it/dep/acl-relcl) for relative clauses
  * [`aux:pass`](https://universaldependencies.org/languages/it/dep/aux-pass) for passive auxiliaries
  * [`csubj:pass`](https://universaldependencies.org/languages/it/dep/csubj-pass) for clausal subjects of passive verbs
  * [`det:poss`](https://universaldependencies.org/languages/it/dep/det-poss) possessive determiner
  * [`det:predet`](https://universaldependencies.org/languages/it/dep/det-predet) appears in front of another determiner
  * [`discourse:emo`](https://universaldependencies.org/languages/it/dep/discourse-emo) emoticons/emojis and other pictographic elements
  * [`expl:impers`](https://universaldependencies.org/languages/it/dep/expl-impers) for impersonal clitics
  * [`expl:pass`](https://universaldependencies.org/languages/it/dep/expl-pass) for reflexive clitics in reflexive passives
  * [`flat:foreign`](https://universaldependencies.org/languages/it/dep/flat-foreign) for non-first words in quoted foreign phrases
  * [`flat:name`](https://universaldependencies.org/languages/it/dep/flat-name) for proper names
  * [`nsubj:pass`](https://universaldependencies.org/languages/it/dep/nsubj-pass) for nominal subjects of passive verbs
  * [`obl:agent`](https://universaldependencies.org/languages/it/dep/obl-agent) for agents of passive verbs
  * [`parataxis:appos`](https://universaldependencies.org/languages/it/dep/parataxis-appos) appositive sentences
  * [`parataxis:discourse`](https://universaldependencies.org/languages/it/dep/parataxis-discourse) semantically-void sentences used as discourse markers
  * [`parataxis:hashtag`](https://universaldependencies.org/languages/it/dep/parataxis-hashtag) hashtags that are not syntactically integrated into the sentence
  * [`parataxis:insert`](https://universaldependencies.org/languages/it/dep/parataxis-insert) parenthetical clauses that cannot be considered independent from the governing predicate
  * [`parataxis:nsubj`](https://universaldependencies.org/languages/it/dep/parataxis-nsubj) paratactic sentences with an implicit nsubj role with respect to the governing predicate
  * [`parataxis:obj`](https://universaldependencies.org/languages/it/dep/parataxis-obj) the paratactic sentence is an object (often used with direct speech)
  * [`vocative:mention`](https://universaldependencies.org/languages/it/dep/vocative-mention) Twitter @-mentions, when they are not syntactically integrated into the sentence

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 69 words</summary>

**Source: `index.md` — Syntax** ([open full Portuguese docs](/languages/pt/))

Only `ser` and `estar` should be considered copulas.

Passives are distinguished (`nsubj:pass`, `csubj:pass`), possessived (`nmod:poss`), predeterminers (`det:predet` for "ambos" in "ambos os filhos), preconj (`cc:preconj` for "ou" in "ou X ou Y").

**Source: `syntax.md`** ([open full Portuguese docs](/languages/pt/))

****
Syntax

The syntactic annotation in the Portuguese treebanks follow the
general guidelines but adds the language-specific relation:

- _acl:relcl_ for relative clauses

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 460 words</summary>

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

**Source: `index.md` — Relations Overview** ([open full Romanian docs](/languages/ro/))

* The following relation subtypes are used in Romanian:
  * [`nsubj:pass`](https://universaldependencies.org/languages/ro/dep/nsubj-pass) for nominal subjects of passive verbs
  * [`csubj:pass`](https://universaldependencies.org/languages/ro/dep/csubj-pass) for clausal subjects of passive verbs
  * [`nmod:agent`](https://universaldependencies.org/languages/ro/dep/nmod) for agents of passive verbs
  * [`nmod:pmod`](https://universaldependencies.org/languages/ro/dep/nmod) for prepositional objects which cannot be omitted as determiners of some verbs.
  * [`expl:impers`](https://universaldependencies.org/languages/ro/dep/expl) for impersonal value of the reflexive
  * [`expl:pv`](https://universaldependencies.org/languages/ro/dep/expl) for reflexive clitics of inherently reflexive verbs
  * [`expl:pass`](https://universaldependencies.org/languages/ro/dep/expl) for reflexive clitics with passive value
  * [`expl:poss`](https://universaldependencies.org/languages/ro/dep/expl-poss) for reflexive clitics with possessive value
  * [`aux:pass`](https://universaldependencies.org/languages/ro/dep/aux-pass) for passive auxiliaries
  * [`nmod:tmod`](https://universaldependencies.org/languages/ro/dep/nmod) for prepositional nouns with temporal value
  * [`advcl:tcl`](https://universaldependencies.org/languages/ro/dep/advcl-tcl)  for adverbial clauses with temporal value
  * [`advmod:tmod`](https://universaldependencies.org/languages/ro/dep/advmod-tmod) for adverbs with temporal value
* The following main types are also used alone: [`expl`](https://universaldependencies.org/languages/ro/dep/expl) if a [`nsubj`](https://universaldependencies.org/languages/ro/dep/nsubj), [`obj`](https://universaldependencies.org/languages/ro/dep/obj) or [`iobj`](https://universaldependencies.org/languages/ro/dep/iobj) is repeated by a pronoun.

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 152 words</summary>

**Source: `index.md` — Syntax** ([open full Ligurian docs](/languages/lij/))

Ligurian is pro-drop and has relatively flexible word order, although subjects commonly precede the predicate and objects follow it.

* Nominal subjects ([`nsubj`](https://universaldependencies.org/u/dep/nsubj.html)) and direct objects ([`obj`](https://universaldependencies.org/u/dep/obj.html)) normally occur without an adposition. [`iobj`](https://universaldependencies.org/languages/lij/dep/iobj) is reserved for dative clitics.
* The agent of a passive takes [`obl:agent`](https://universaldependencies.org/languages/lij/dep/obl-agent). Other prepositional arguments selected by a verb or adjective take [`obl:arg`](https://universaldependencies.org/languages/lij/dep/obl-arg).
* Subject-clitic doubling and other clitics with no separate syntactic role are described under [`expl`](https://universaldependencies.org/languages/lij/dep/expl) and its subtypes.
* With copular _ëse_ “to be”, including in locative clauses, the predicate is the clause head and _ëse_ is [`cop`](https://universaldependencies.org/languages/lij/dep/cop). In existential constructions such as _gh’é_ “there is”, _ëse_ is the verbal head, the entity introduced is [`nsubj`](https://universaldependencies.org/u/dep/nsubj.html), and _ghe_ takes [`expl`](https://universaldependencies.org/languages/lij/dep/expl).

**Source: `index.md` — Relations Overview** ([open full Ligurian docs](/languages/lij/))

The following relation subtypes are used: [`acl:relcl`](https://universaldependencies.org/languages/lij/dep/acl-relcl), [`advcl:relcl`](https://universaldependencies.org/languages/lij/dep/advcl-relcl), [`aux:pass`](https://universaldependencies.org/languages/lij/dep/aux-pass), [`csubj:pass`](https://universaldependencies.org/languages/lij/dep/csubj-pass), [`expl:impers`](https://universaldependencies.org/languages/lij/dep/expl-impers), [`expl:pass`](https://universaldependencies.org/languages/lij/dep/expl-pass), [`expl:pv`](https://universaldependencies.org/languages/lij/dep/expl-pv), [`nsubj:outer`](https://universaldependencies.org/languages/lij/dep/nsubj-outer), [`nsubj:pass`](https://universaldependencies.org/languages/lij/dep/nsubj-pass), [`obl:agent`](https://universaldependencies.org/languages/lij/dep/obl-agent), and [`obl:arg`](https://universaldependencies.org/languages/lij/dep/obl-arg).

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 66 words</summary>

**Source: `index.md` — Syntax** ([open full Occitan docs](/languages/oc/))

Occitan is a pro-drop language with relatively free word order.

The verb *èsser* and its variants function as the copula.

Among subtypes of dependency relations, currently only *nsubj:outer* is used.

There is also one language-specific dependency: *discourse:enunc*, which is used to link the enunciative particle (see Morphology) to the head of the clause in which it appears.


---

</details>

<details>
<summary><strong>Sardinian (<code>sc</code>)</strong> — 157 words</summary>

**Source: `index.md` — Word Order and Core Arguments** ([open full Sardinian docs](/languages/sc/))

* The default word order in Sardinian is SVO, but topicalizations of the object are common.
* Nominal subject ([`nsubj`](https://universaldependencies.org/u/dep/nsubj.html)) is a bare noun phrase without preposition.
* Sardinian is a pro-drop language and the features of the subject can be inferred from the inflectional morphological features associated with the verb.
* Direct nominal object ([`obj`](https://universaldependencies.org/u/dep/obj.html)) is either a bare noun phrase (for inanimate objects) or a prepositional phrase with the preposition _a_ . The latter case is usually encountered either with personal pronouns or with proper nouns. Occasionally, this may appear with nouns preceded by a definite article.

**Source: `index.md` — Relation Subtypes** ([open full Sardinian docs](/languages/sc/))

* Sardinian UD includes the following relation subtyes:
  * [`acl:relcl`](https://universaldependencies.org/u/dep/acl.html) for relative clauses
  * [`aux:pass`](https://universaldependencies.org/u/dep/aux.html) for passive auxiliaries
  * `compund:redup` for reduplications
  * [`nsubj:pass`](https://universaldependencies.org/u/dep/nsubj.html) for nominal subjects of passive verbs
  * [`obl:agent`](https://universaldependencies.org/u/dep/obl.html) for agents of passive verbs

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 289 words</summary>

**Source: `index.md` — Syntax** ([open full Sicilian docs](/languages/scn/))

* The default Word Order in Sicilian is SVO, but it is highly flexible and can vary depending on the communicative or pragmatic focus, for instance placing the object in initial position to highlight it.
* In Sicilian, the nominal subject (nsubj) agrees in person and number with the governing verb.
* In Sicilian, subjects can be omitted, as it is a pro-drop language.
* In Sicilian, modal verbs—often derived from auxiliaries like essiri (‘to be’) and aviri (‘to have’)—serve two main roles: they can carry their own lexical meaning or act as support verbs combined with an infinitive to express modal values. Common examples include: ability/possibility (putiri ‘can’), desire/will (vuliri ‘want’), and obligation/necessity (duviri ‘must’ or aviri a ‘have to’).
* In modern spoken Sicilian, the periphrastic construction aviri a + infinitive is widely used to indicate obligation, often replacing the older duviri. The tense of aviri determines the modal meaning: the past remote conveys epistemic certainty about past events, while the present or imperfect allows for epistemic probability or deontic obligation. With certain present or imperfect forms, the construction can also take on an exhortative function.
* Reduplication is a widespread syntactic phenomenon in Sicilian, involving the repetition of a word to extend or shift meaning within a sentence. It remains highly productive in contemporary usage showing no significant diachronic or social variation. Reduplication can affect verbs, nouns, and other parts of speech, often creating adjectives, adverbs, or locational modifiers.
* The following subtypes are used in Sicilian:
  * [`acl:relcl`](https://universaldependencies.org/languages/scn/dep/acl-relcl) for relative clauses
  * [`aux:pass`](https://universaldependencies.org/languages/scn/dep/aux-pass) for passive auxiliaries
  * [`ccomp:reported`](https://universaldependencies.org/languages/scn/dep/ccomp-reported) for object clauses expressing direct speech
  * [`det:poss`](https://universaldependencies.org/languages/scn/dep/det-poss) possessive determiner
  * [`det:predet`](https://universaldependencies.org/languages/scn/dep/det-predet) appears in front of another determiner




---

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 153 words</summary>

**Source: `index.md` — Syntax** ([open full Old French docs](/languages/fro/))

The following relation subtypes are used:

+ `acl:relcl`: relative clause
+ `advmod:obl`: contracted `advmod` and `obl` (eg. _sin_ = _si_ + _en_)
+ `aux:pass`: passive auxiliary
+ `case:det`: contracted `case` and `det` (eg. _del_ = _de_ + _le_)
+ `cc:nc`: non coordinating conjunction (eg. _et_ at the beginning of a sentence)
+ `mark:advmod`: `mark` and `advmod` (eg. _coment_ at the beginning of a subordinate clause)
+ `nsubj:advmod`: contracted `nsubj` and `advmod` (eg. _jon_ = _jo_ + _en_)
+ `nsubj:obj`: contracted `nsubj` and `obj` (eg. _quil_ = _qui_ + _le_)
+ `obj:advmod`: contracted `advmod` and `obj` (eg. _sis_ = _si_ + _les_)
+ `obj:advneg`: contracted `negation` and `obj` (eg. _nes_ = _ne_ + _les_)
+ `obj:obl`: contracted `obl` and `obj` (eg. _oul_ = _ou_ + _le_)
+ `obl:advmod`: the double labelling accounts for the difficulty to decide between obl and advmod relations (`en` and `i`).

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 120 words</summary>

**Source: `index.md` — Syntax** ([open full Middle French docs](/languages/frm/))

* By the Middle French period, the language is already mostly SOV which helps in identifying core arguments. When this is not the case, verbal agreement can help, even though semantic agreement also occurs. We thus find in the great chronicles :
  "... le jour de Pasques, qui furent le Ve jour d'avril ..." (the day of Easter, that were the 5th day of April),
because Pasques (Easter) is a plural even though the syntactic subject "jour" is a singular.

* A noun may have two determiners, e.g. when an indefinite determiner is used together with an article or a possessive determiner

```sdparse
tout son ost
det(ost, tout)
det(ost, son)
```

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 91 words</summary>

**Source: `index.md` — Syntax** ([open full Old Occitan docs](/languages/pro/))

Old Occitan is a pro-drop language with relatively free word order.

The verbs *eser* and *aver* function as auxiliaries.
The verb *eser* is used as the passive auxiliary and the copula.

Among subtypes of dependency relations, *acl:relcl* is used for relative clauses modifying a noun or a pronoun, *aux:pass* is used for passive auxiliaries.

[discourse:enunc](https://github.com/UniversalDependencies/docs/blob/pages-source/_pro/dep/discourse-enunc.md)  is a language-specific dependency used for Old Gascon (a variant of Old Occitan):  links the enunciative particle to the head of the clause in which it appears.

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/03-syntax.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/03-syntax.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat">Dedicated <code>syntax.md</code> page</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>u/overview/syntax.html</code></td>
<td class="lang-ca lang-sep">No (<code>index.md</code> only)</td>
<td class="lang-es">No (<code>index.md</code> only)</td>
<td class="lang-fr">Short pointer (57w)</td>
<td class="lang-gl">No (<code>index.md</code> only)</td>
<td class="lang-it">No (<code>index.md</code> only)</td>
<td class="lang-pt">Short pointer (29w)</td>
<td class="lang-ro">No (<code>index.md</code> only)</td>
<td class="lang-lij">No (<code>index.md</code> only)</td>
<td class="lang-oc">No (<code>index.md</code> only)</td>
<td class="lang-sc">No (<code>index.md</code> only)</td>
<td class="lang-scn">No (<code>index.md</code> only)</td>
<td class="lang-fro">No (<code>index.md</code> only)</td>
<td class="lang-frm">No (<code>index.md</code> only)</td>
<td class="lang-pro">No (<code>index.md</code> only)</td>
</tr>
<tr>
<td class="col-feat">Prose syntax overview in <code>index.md</code></td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Core args, non-verbal, complex clauses</td>
<td class="lang-ca lang-sep">Detailed (Core args, Non-verbal, Subordination, Relations)</td>
<td class="lang-es">Detailed (Core args, Non-verbal, Relations)</td>
<td class="lang-fr">Detailed (Core args, Relations table across 7 TBs)</td>
<td class="lang-gl">Minimal / subtype list only</td>
<td class="lang-it">Minimal / subtype list only</td>
<td class="lang-pt">Minimal / subtype list only</td>
<td class="lang-ro">Detailed (Core args, Non-verbal, Relations)</td>
<td class="lang-lij">Minimal / subtype list only</td>
<td class="lang-oc">Minimal / subtype list only</td>
<td class="lang-sc">Structured (Word order &amp; Core args, Copula, Subtypes)</td>
<td class="lang-scn">Minimal / subtype list only</td>
<td class="lang-fro">Minimal / subtype list only</td>
<td class="lang-frm">Minimal / subtype list only</td>
<td class="lang-pro">Minimal / subtype list only</td>
</tr>
<tr>
<td class="col-feat">Word order &amp; pro-drop</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Language-specific overview</td>
<td class="lang-ca lang-sep">SVO (SOV/OVS possible), pro-drop</td>
<td class="lang-es">SVO, pro-drop</td>
<td class="lang-fr">SVO, non-pro-drop</td>
<td class="lang-gl">SVO tendency, free order, pro-drop</td>
<td class="lang-it">SVO, pro-drop</td>
<td class="lang-pt">SVO</td>
<td class="lang-ro">SVO, pro-drop</td>
<td class="lang-lij">SVO, subject clitics + bare NPs</td>
<td class="lang-oc">Relatively free, pro-drop</td>
<td class="lang-sc">SVO, pro-drop</td>
<td class="lang-scn">SVO, pragmatically flexible, pro-drop</td>
<td class="lang-fro">Not discussed</td>
<td class="lang-frm">Not discussed</td>
<td class="lang-pro">Free order, pro-drop</td>
</tr>
<tr>
<td class="col-feat">Content-head exception: causative <code>faire</code></td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Causative verb = <code>VERB</code> head + <code>xcomp</code></td>
<td class="lang-ca lang-sep">Standard / undocumented</td>
<td class="lang-es">Standard / undocumented</td>
<td class="lang-fr">Diverges: <code>faire</code>/<code>refaire</code> = <code>AUX</code> (<code>aux:caus</code>) dependent on infinitive</td>
<td class="lang-gl">Standard / undocumented</td>
<td class="lang-it">Standard / undocumented</td>
<td class="lang-pt">Standard / undocumented</td>
<td class="lang-ro">Standard / undocumented</td>
<td class="lang-lij">Standard / undocumented</td>
<td class="lang-oc">Standard / undocumented</td>
<td class="lang-sc">Standard / undocumented</td>
<td class="lang-scn">Standard / undocumented</td>
<td class="lang-fro">Standard / undocumented</td>
<td class="lang-frm">Standard / undocumented</td>
<td class="lang-pro">Standard / undocumented</td>
</tr>
</tbody>
</table>
</div>
