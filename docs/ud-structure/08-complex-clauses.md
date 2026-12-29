# 2.3. Complex clauses

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Annotation guidelines · [UD General Guideline ↗](https://universaldependencies.org/u/overview/complex-syntax.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:<ul><li><a href="#/ud-structure/08-complex-clauses?id=q11-relative-clauses">11. Relative clauses (acl:relcl &amp; *:relcl extensions)</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/08-complex-clauses?id=q14-xcomp-vs-advcl">14. Subordination: xcomp vs. advcl, advcl:pred, and acl:inf</a> <em>(embedded below in §5)</em></li></ul></div>


## 1. UD General Reference

> UD classifies subordinate clauses into clausal subjects (`csubj`), clausal complements (`ccomp` vs. obligatory-control `xcomp`), adverbial clauses (`advcl`), and adnominal clauses (`acl`, with `acl:relcl` for relative clauses), plus asymmetric left-headed coordination (`conj` + `cc`) and `parataxis`.

Official UD page: [https://universaldependencies.org/u/overview/complex-syntax.html](https://universaldependencies.org/u/overview/complex-syntax.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 12/14 curated varieties** · Silent in: `gl`, `sc`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Syntax › Subordination` | — | — | 1,974 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | — | — | [10 `dep/`](/languages/es/dep/) | 0 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | — | — | [11 `dep/`](/languages/fr/dep/) | 0 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | — | — | [16 `dep/`](/languages/it/dep/) | 0 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | — | — | [13 `dep/`](/languages/pt/dep/) | 0 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | — | — | [10 `dep/`](/languages/ro/dep/) | 0 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | — | — | [3 `dep/`](/languages/lij/dep/) | 0 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | — | — | [1 `dep/`](/languages/oc/dep/) | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | — | — | [2 `dep/`](/languages/scn/dep/) | 0 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | — | — | [10 `dep/`](/languages/fro/dep/) | 0 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | — | — | [1 `dep/`](/languages/frm/dep/) | 0 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | — | — | [1 `dep/`](/languages/pro/dep/) | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/08-complex-clauses.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/08-complex-clauses.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (12 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 1,982 words</summary>

**Source: `index.md` — Subordination** ([open full Catalan docs](/languages/ca/))

* Instead of a nominal, a clause may act as the subject of another clause.
  Such clausal subjects are attached as [`csubj`](https://universaldependencies.org/u/dep/csubj.html):

```conllu
****
text = D'entrada va quedar clar que l'individu no hi tocava gens.
****
text_en = From the outset it was clear that the individual was not involved at all.
1	D'	de	ADP	sps00	_	2	case	_	SpaceAfter=No|Gloss=from
2	entrada	entrada	NOUN	ncfs000	Gender=Fem|Number=Sing	4	obl	_	Gloss=outset
3	va	anar	AUX	vaip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=PAST
4	quedar	quedar	VERB	vmn0000	VerbForm=Inf	0	root	_	Gloss=remain
5	clar	clar	ADJ	aq0ms0	Gender=Masc|Number=Sing	4	xcomp	_	ArgTem=arg2:atr|Gloss=clear
6	que	que	SCONJ	cs	_	11	mark	_	Gloss=that
7	l'	el	DET	da0cs0	Definite=Def|Number=Sing|PronType=Art	8	det	_	SpaceAfter=No|Gloss=the
8	individu	individu	NOUN	ncms000	Gender=Masc|Number=Sing	11	nsubj	_	ArgTem=arg1:tem|Gloss=individual
9	no	no	PART	rn	Polarity=Neg	11	advmod	_	Gloss=not
10	hi	hi	PRON	pp3cn000	Case=Loc|Person=3|PronType=Prs	11	obl	_	Gloss=there
11	tocava	tocar	VERB	vmii3s0	Mood=Ind|Number=Sing|Person=3|Tense=Imp|VerbForm=Fin	4	csubj	_	ArgTem=arg1:tem|Gloss=was.playing
12	gens	gens	ADV	rg	_	11	advmod	_	SpaceAfter=No|ArgTem=argM:adv|Gloss=at.all
13	.	.	PUNCT	fp	PunctType=Peri	4	punct	_	Gloss=.

```

* Some verbs take clauses as complements and these clauses alternate with direct objects (nouns or pronouns).
  Such clausal complements are attached as [`ccomp`](https://universaldependencies.org/u/dep/ccomp.html):

```conllu
****
text = La professora ha reiterat que considera que Arola i Igual van prevaricar.
****
text_en = The teacher has reiterated that she considers that Arola and Igual committed fraud.
1	La	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	professora	professora	NOUN	ncfs000	Gender=Fem|Number=Sing	4	nsubj	_	ArgTem=arg0:agt|Gloss=teacher
3	ha	haver	AUX	vaip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=has
4	reiterat	reiterar	VERB	vmp00sm	Gender=Masc|Number=Sing|Tense=Past|VerbForm=Part	0	root	_	Gloss=reiterated
5	que	que	SCONJ	cs	_	6	mark	_	Gloss=that
6	considera	considerar	VERB	vmip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	ccomp	_	ArgTem=arg1:pat|Gloss=considers
7	que	que	SCONJ	cs	_	12	mark	_	Gloss=that
8	Arola	Arola	PROPN	np0000p	_	12	nsubj	_	ArgTem=arg0:agt|Gloss=Arola
9	i	i	CCONJ	cc	_	10	cc	_	Gloss=and
10	Igual	Igual	PROPN	np0000p	_	8	conj	_	Gloss=Igual
11	van	anar	AUX	vaip3p0	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	12	aux	_	Gloss=PAST
12	prevaricar	prevaricar	VERB	vmn0000	VerbForm=Inf	6	ccomp	_	SpaceAfter=No|ArgTem=arg1:pat|Gloss=commit.fraud
13	.	.	PUNCT	fp	PunctType=Peri	4	punct	_	Gloss=.

```

```conllu
****
text = La professora ho ha reiterat.
****
text_en = The teacher has reiterated it.
1	La	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	professora	professora	NOUN	ncfs000	Gender=Fem|Number=Sing	5	nsubj	_	ArgTem=arg0:agt|Gloss=teacher
3	ho	ell	PRON	pp3nn000	Case=Acc|Gender=Neut|Number=Sing|Person=3|PronType=Prs	5	obj	_	ArgTem=arg2:pat|Gloss=it
4	ha	haver	AUX	vaip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	5	aux	_	Gloss=has
5	reiterat	reiterar	VERB	vmp00sm	Gender=Masc|Number=Sing|Tense=Past|VerbForm=Part	0	root	_	SpaceAfter=No|Gloss=reiterated
6	.	.	PUNCT	fp	PunctType=Peri	5	punct	_	Gloss=.

```

* Clauses that modify other clauses but do not correspond to core arguments are called adverbial ([`advcl`](https://universaldependencies.org/u/dep/advcl.html)),
  but the class is broader than what non-UD theories may recognize as adverbial clauses. They are clausal
  counterparts of oblique nominals and adverbs.

```conllu
****
text = Els arbres existents es traslladaran mentre duri la urbanització.
****
text_en = The existing trees will be moved for the duration of the development.
1	Els	el	DET	da0mp0	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	2	det	_	Gloss=the
2	arbres	arbre	NOUN	ncmp000	Gender=Masc|Number=Plur	5	nsubj	_	ArgTem=arg1:pat|Gloss=trees
3	existents	existent	ADJ	aq0cp0	Number=Plur	2	amod	_	Gloss=existing
4	es	ell	PRON	p0000000	Case=Acc,Dat|Person=3|PrepCase=Npr|PronType=Prs|Reflex=Yes	5	expl:pass	_	Gloss=themselves
5	traslladaran	traslladar	VERB	vmif3p0	Mood=Ind|Number=Plur|Person=3|Tense=Fut|VerbForm=Fin	0	root	_	Gloss=will.move
6	mentre	mentre	SCONJ	cs	_	7	mark	_	Gloss=while
7	duri	durar	VERB	vmsp3s0	Mood=Sub|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	5	advcl	_	ArgTem=argM:tmp|Gloss=lasts
8	la	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	9	det	_	Gloss=the
9	urbanització	urbanització	NOUN	ncfs000	Gender=Fem|Number=Sing	7	nsubj	_	SpaceAfter=No|ArgTem=arg1:tem|Gloss=development
10	.	.	PUNCT	fp	PunctType=Peri	5	punct	_	Gloss=.

```

* Clauses that modify nominals are called adnominal ([`acl`](https://universaldependencies.org/u/dep/acl.html)). They are clausal counterparts of [`nmod`](https://universaldependencies.org/u/dep/nmod.html)
  and [`amod`](https://universaldependencies.org/u/dep/amod.html).

```conllu
****
text = La UdG ha manifestat la voluntat que els premis tinguin continuïtat.
****
text_en = The UdG has expressed its desire for the awards to have continuity.
1	La	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	UdG	UdG	PROPN	np0000o	_	4	nsubj	_	ArgTem=arg0:agt|Gloss=UdG
3	ha	haver	AUX	vaip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=has
4	manifestat	manifestar	VERB	vmp00sm	Gender=Masc|Number=Sing|Tense=Past|VerbForm=Part	0	root	_	Gloss=expressed
5	la	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	6	det	_	Gloss=the
6	voluntat	voluntat	NOUN	ncfs000	Gender=Fem|Number=Sing	4	obj	_	ArgTem=arg1:pat|Gloss=desire
7	que	que	SCONJ	cs	_	10	mark	_	Gloss=that
8	els	el	DET	da0mp0	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	9	det	_	Gloss=the
9	premis	premi	NOUN	ncmp000	Gender=Masc|Number=Plur	10	nsubj	_	ArgTem=arg1:tem|Gloss=awards
10	tinguin	tenir	VERB	vmsp3p0	Mood=Sub|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	6	acl	_	Gloss=have
11	continuïtat	continuïtat	NOUN	ncfs000	Gender=Fem|Number=Sing	10	obj	_	SpaceAfter=No|ArgTem=arg2:atr|Gloss=continuity
12	.	.	PUNCT	fp	PunctType=Peri	4	punct	_	Gloss=.

```

* A special type of adnominal clause is the relative clause. It contains the relative pronoun _que_
  (that is, _que_ is not a subordinating conjunction here), which has the same referent as the nominal
  modified by the clause. The relation subtype [`acl:relcl`](https://universaldependencies.org/u/dep/acl.html) is used for relative clauses.

```conllu
****
text = Els grans blocs que uneixen els pilons han estat fabricats a Cadis.
****
text_en = The large blocks that join the pylons have been manufactured in Cádiz.
1	Els	el	DET	da0mp0	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	3	det	_	Gloss=the
2	grans	gran	ADJ	aq0cp0	Number=Plur	3	amod	_	Gloss=large
3	blocs	bloc	NOUN	ncmp000	Gender=Masc|Number=Plur	10	nsubj	_	ArgTem=arg1:pat|Gloss=blocks
4	que	que	PRON	pr0cn000	PronType=Rel	5	nsubj	_	ArgTem=arg0:agt|Gloss=that
5	uneixen	unir	VERB	vmip3p0	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	3	acl:relcl	_	Gloss=join
6	els	el	DET	da0mp0	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	7	det	_	Gloss=the
7	pilons	piló	NOUN	ncmp000	Gender=Masc|Number=Plur	5	obj	_	ArgTem=arg1:tem|Gloss=pylons
8	han	haver	AUX	vaip3p0	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	10	aux	_	Gloss=have
9	estat	ser	AUX	vsp00sm	Gender=Masc|Number=Sing|Tense=Past|VerbForm=Part	10	aux	_	Gloss=been
10	fabricats	fabricar	VERB	vmp00pm	Gender=Masc|Number=Plur|Tense=Past|VerbForm=Part	0	root	_	Gloss=manufactured
11	a	a	ADP	sps00	_	12	case	_	Gloss=in
12	Cadis	Cadis	PROPN	np0000l	_	10	obl	_	SpaceAfter=No|ArgTem=argM:loc|Gloss=Cádiz
13	.	.	PUNCT	fp	PunctType=Peri	10	punct	_	Gloss=.

```

* There is a productive construction in which an article governs a relative clause. Together they
  fill any slot in the superordinate clause that allows a nominal. Formally the slot is filled by
  the article, hence if the slot corresponds to an object of a verb, the article is attached as [`obj`](https://universaldependencies.org/u/dep/obj.html)
  but the clause is not attached as [`ccomp`](https://universaldependencies.org/u/dep/ccomp.html). The clause formally modifies a nominal (the article),
  in the same way in which relative clauses are constructed, so the relation between the article and
  the subordinate clause is [`acl:relcl`](https://universaldependencies.org/u/dep/acl.html). If the governing article is definite _(el, la, els, les),_
  it corresponds to English “the one”; if it is indefinite _(un, una),_ it corresponds to “one”.
  Note that the same analysis would also arise if we posited an elided noun and the promotion of the
  article to the head position; in the example below, the article in fact represents the nominal
  _els futbolistes_ “the footballers”, which can be inferred from the preceding sentence in the corpus.

```conllu
****
text = També afavoreix els que procedeixen de les excolònies espanyoles.
****
text_en = It also favors those who come from the former Spanish colonies.
1	També	també	ADV	rg	_	2	advmod	_	Gloss=also
2	afavoreix	afavorir	VERB	vmip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	0	root	_	Gloss=favors
3	els	el	DET	da0mp0	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	2	obj	_	Gloss=those
4	que	que	PRON	pr0cn000	PronType=Rel	5	nsubj	_	ArgTem=arg1:tem|Gloss=who
5	procedeixen	procedir	VERB	vmip3p0	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	3	acl:relcl	_	Gloss=come
6	de	de	ADP	sps00	_	8	case	_	Gloss=from
7	les	el	DET	da0fp0	Definite=Def|Gender=Fem|Number=Plur|PronType=Art	8	det	_	Gloss=the
8	excolònies	excolònia	NOUN	nc00000	Gender=Fem|Number=Plur	5	obl:arg	_	ArgTem=arg2:loc|Gloss=former-colonies
9	espanyoles	espanyol	ADJ	aq0fp0	Gender=Fem|Number=Plur	8	amod	_	Gloss=Spanish
10	.	.	PUNCT	fp	PunctType=Peri	2	punct	_	Gloss=.

```

* If a verb expects another predicate (i.e., clause) as complement and the subject of the subordinate
  clause is obligatorily coreferential with an argument (subject or object) of the main verb, then the
  relation between the two verbs is [`xcomp`](https://universaldependencies.org/u/dep/xcomp.html). The subordinate verb is typically (but not necessarily)
  infinitive, sometimes accompanied with a preposition selected by the main verb. Such complements are
  considered core arguments but they do not necessarily alternate with a direct nominal object; in fact,
  for certain main verbs they occur together with an object, which is the argument that the subject of
  the `xcomp` clause is coreferential with.
  * In some cases the traditional grammar may list a verb as auxiliary but it does not fit in the more
    narrow definition of auxiliaries in UD and is analyzed as the main verb of an `xcomp` construction.
  * The `xcomp` relation is also used for certain cases of secondary predication (except for optional
    depictives, for which [`advcl`](https://universaldependencies.org/u/dep/advcl.html) is used). Secondary predication is often realized using a nominal
    or an adjective that makes additional claims about the subject (how it looked during the main
    action, what it became as a result of the action etc.)
  * In some cases the traditional grammar may list a verb as a (pseudo-)copula but it cannot be a copula
    in UD (where only _ser_ and _estar_ have the copula status). Instead, the putative copula is analyzed
    as the main verb in an `xcomp` construction.

```conllu
****
text = La víctima va aconseguir fer-lo desistir en oposar resistència a mossegades.
****
text_en = The victim managed to make him give up by resisting bites.
1	La	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	víctima	víctima	NOUN	ncfs000	Gender=Fem|Number=Sing	4	nsubj	_	ArgTem=arg0:agt|Gloss=victim
3	va	anar	AUX	vaip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=PAST
4	aconseguir	aconseguir	VERB	vmn0000	VerbForm=Inf	0	root	_	Gloss=manage
5-6	fer-lo	_	_	_	_	_	_	_	_
5	fer	fer	VERB	vmn0000	VerbForm=Inf	4	xcomp	_	ArgTem=arg1:pat|Gloss=make
6	lo	ell	PRON	pp3msa00	Case=Acc|Gender=Masc|Number=Sing|Person=3|PronType=Prs	5	obj	_	ArgTem=arg1:pat|Gloss=him
7	desistir	desistir	VERB	vmn0000	VerbForm=Inf	5	xcomp	_	Gloss=give.up
8	en	en	ADP	sps00	_	9	mark	_	Gloss=by
9	oposar	oposar	VERB	vmn0000	VerbForm=Inf	4	advcl	_	ArgTem=argM:adv|Gloss=put.up
10	resistència	resistència	NOUN	ncfs000	Gender=Fem|Number=Sing	9	obj	_	ArgTem=arg1:pat|Gloss=resistence
11	a	a	ADP	sps00	_	12	case	_	Gloss=to
12	mossegades	mossegada	NOUN	ncfp000	Gender=Fem|Number=Plur	9	obl	_	SpaceAfter=No|ArgTem=argM:mnr|Gloss=bites
13	.	.	PUNCT	fp	PunctType=Peri	4	punct	_	Gloss=.

```

```conllu
****
text = L'any 1966 va començar a treballar a la Diputació.
****
text_en = In 1966 he started working at the Provincial Council.
1	L'	el	DET	da0cs0	Definite=Def|Number=Sing|PronType=Art	2	det	_	SpaceAfter=No|Gloss=the
2	any	any	NOUN	_	_	5	obl	_	ArgTem=argM:tmp|Gloss=year
3	1966	1966	NUM	_	NumForm=Digit|NumType=Card	2	nmod	_	Gloss=1966
4	va	anar	AUX	vaip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	5	aux	_	Gloss=PAST
5	començar	començar	VERB	vmn0000	VerbForm=Inf	0	root	_	Gloss=start
6	a	a	ADP	sps00	_	7	mark	_	Gloss=to
7	treballar	treballar	VERB	vmn0000	VerbForm=Inf	5	xcomp	_	Gloss=work
8	a	a	ADP	sps00	_	10	case	_	Gloss=at
9	la	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	10	det	_	Gloss=the
10	Diputació	Diputació	PROPN	np0000o	_	7	obl	_	SpaceAfter=No|ArgTem=argM:loc|Gloss=Provincial.Council
11	.	.	PUNCT	fp	PunctType=Peri	5	punct	_	Gloss=.

```

```conllu
****
text = La frontera entre una cosa i l'altra sembla clara.
****
text_en = The border between one thing and the other seems clear.
1	La	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	frontera	frontera	NOUN	ncfs000	Gender=Fem|Number=Sing	9	nsubj	_	ArgTem=arg1:tem|Gloss=border
3	entre	entre	ADP	sps00	_	5	case	_	Gloss=between
4	una	un	DET	di0fs0	Gender=Fem|Number=Sing|PronType=Ind	5	det	_	Gloss=one
5	cosa	cosa	NOUN	ncfs000	Gender=Fem|Number=Sing	2	nmod	_	Gloss=thing
6	i	i	CCONJ	cc	_	8	cc	_	Gloss=and
7	l'	el	DET	da0cs0	Definite=Def|Number=Sing|PronType=Art	8	det	_	SpaceAfter=No|Gloss=the
8	altra	altre	PRON	pi0fs000	Gender=Fem|Number=Sing|PronType=Ind	5	conj	_	Gloss=other
9	sembla	semblar	VERB	vmip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	0	root	_	Gloss=seems
10	clara	clar	ADJ	aq0fs0	Gender=Fem|Number=Sing	9	xcomp	_	SpaceAfter=No|ArgTem=arg2:atr|Gloss=clear
11	.	.	PUNCT	fp	PunctType=Peri	9	punct	_	Gloss=.

```

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 14 words</summary>

**Dedicated `dep/` pages (10)**: [`acl`](/languages/es/dep/acl), [`advcl`](/languages/es/dep/advcl), [`cc`](/languages/es/dep/cc), [`ccomp`](/languages/es/dep/ccomp), [`conj`](/languages/es/dep/conj), [`csubj:pass`](/languages/es/dep/csubj-pass), [`csubj`](/languages/es/dep/csubj), [`mark`](/languages/es/dep/mark), [`parataxis`](/languages/es/dep/parataxis), [`xcomp`](/languages/es/dep/xcomp)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 15 words</summary>

**Dedicated `dep/` pages (11)**: [`acl:relcl`](/languages/fr/dep/acl-relcl), [`acl`](/languages/fr/dep/acl), [`advcl`](/languages/fr/dep/advcl), [`cc`](/languages/fr/dep/cc), [`ccomp`](/languages/fr/dep/ccomp), [`conj`](/languages/fr/dep/conj), [`csubj:pass`](/languages/fr/dep/csubj-pass), [`csubj`](/languages/fr/dep/csubj), [`mark`](/languages/fr/dep/mark), [`parataxis`](/languages/fr/dep/parataxis), [`xcomp`](/languages/fr/dep/xcomp)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 20 words</summary>

**Dedicated `dep/` pages (16)**: [`acl:relcl`](/languages/it/dep/acl-relcl), [`acl`](/languages/it/dep/acl), [`advcl:pred`](/languages/it/dep/advcl-pred), [`advcl:relcl`](/languages/it/dep/advcl-relcl), [`advcl`](/languages/it/dep/advcl), [`cc`](/languages/it/dep/cc), [`ccomp:relcl`](/languages/it/dep/ccomp-relcl), [`ccomp:reported`](/languages/it/dep/ccomp-reported), [`ccomp`](/languages/it/dep/ccomp), [`conj`](/languages/it/dep/conj), [`csubj:pass`](/languages/it/dep/csubj-pass), [`csubj:relcl`](/languages/it/dep/csubj-relcl), [`csubj`](/languages/it/dep/csubj), [`mark`](/languages/it/dep/mark), [`parataxis`](/languages/it/dep/parataxis), [`xcomp`](/languages/it/dep/xcomp)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 17 words</summary>

**Dedicated `dep/` pages (13)**: [`acl:inf`](/languages/pt/dep/acl-inf), [`acl:relcl`](/languages/pt/dep/acl-relcl), [`acl`](/languages/pt/dep/acl), [`advcl`](/languages/pt/dep/advcl), [`cc`](/languages/pt/dep/cc), [`ccomp:speech`](/languages/pt/dep/ccomp-speech), [`ccomp`](/languages/pt/dep/ccomp), [`conj`](/languages/pt/dep/conj), [`csubj:pass`](/languages/pt/dep/csubj-pass), [`csubj`](/languages/pt/dep/csubj), [`mark`](/languages/pt/dep/mark), [`parataxis`](/languages/pt/dep/parataxis), [`xcomp`](/languages/pt/dep/xcomp)

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 14 words</summary>

**Dedicated `dep/` pages (10)**: [`acl`](/languages/ro/dep/acl), [`advcl:tcl`](/languages/ro/dep/advcl-tcl), [`advcl`](/languages/ro/dep/advcl), [`cc`](/languages/ro/dep/cc), [`ccomp:pmod`](/languages/ro/dep/ccomp-pmod), [`ccomp`](/languages/ro/dep/ccomp), [`conj`](/languages/ro/dep/conj), [`csubj:pass`](/languages/ro/dep/csubj-pass), [`csubj`](/languages/ro/dep/csubj), [`mark`](/languages/ro/dep/mark)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 7 words</summary>

**Dedicated `dep/` pages (3)**: [`acl:relcl`](/languages/lij/dep/acl-relcl), [`advcl:relcl`](/languages/lij/dep/advcl-relcl), [`csubj:pass`](/languages/lij/dep/csubj-pass)

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`acl:relcl`](/languages/oc/dep/acl-relcl)

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 6 words</summary>

**Dedicated `dep/` pages (2)**: [`acl:relcl`](/languages/scn/dep/acl-relcl), [`ccomp:reported`](/languages/scn/dep/ccomp-reported)

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 14 words</summary>

**Dedicated `dep/` pages (10)**: [`acl`](/languages/fro/dep/acl), [`advcl`](/languages/fro/dep/advcl), [`cc:nc`](/languages/fro/dep/cc-nc), [`cc`](/languages/fro/dep/cc), [`ccomp`](/languages/fro/dep/ccomp), [`conj`](/languages/fro/dep/conj), [`csubj`](/languages/fro/dep/csubj), [`mark:advmod`](/languages/fro/dep/mark-advmod), [`mark`](/languages/fro/dep/mark), [`xcomp`](/languages/fro/dep/xcomp)

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`cc:nc`](/languages/frm/dep/cc-nc)

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`acl:relcl`](/languages/pro/dep/acl-relcl)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/08-complex-clauses.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/08-complex-clauses.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat">Relative clauses (<code>acl:relcl</code> &amp; extensions)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>acl:relcl</code></td>
<td class="lang-ca lang-sep"><code>acl:relcl</code> (prose, incl. article-headed relatives)</td>
<td class="lang-es"><code>acl:relcl</code> (listed)</td>
<td class="lang-fr"><code>acl:relcl</code> (<code>dep/acl-relcl.md</code>)</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it"><code>acl:relcl</code> + <code>advcl:relcl</code>, <code>ccomp:relcl</code>, <code>csubj:relcl</code></td>
<td class="lang-pt"><code>acl:relcl</code> (finite only) + <code>acl:inf</code></td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij"><code>acl:relcl</code> + <code>advcl:relcl</code> (new in v2.19)</td>
<td class="lang-oc">Copied <code>CorAG</code> page (modern <code>oc-TTB</code> has 0 <code>acl:relcl</code>)</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn"><code>acl:relcl</code> (modeled on Italian)</td>
<td class="lang-fro"><code>acl:relcl</code> (listed)</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro"><code>acl:relcl</code> (scoped to <code>CorAG</code>, also in <code>CronOc</code>)</td>
</tr>
<tr>
<td class="col-feat">Reported speech (<code>ccomp:*</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>ccomp</code> (or <code>parataxis</code> for direct quotes)</td>
<td class="lang-ca lang-sep">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-es">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-fr">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-gl">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-it"><code>ccomp:reported</code></td>
<td class="lang-pt"><code>ccomp:speech</code> (synonymous name collision!)</td>
<td class="lang-ro">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-lij">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-oc">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-sc">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-scn"><code>ccomp:reported</code></td>
<td class="lang-fro">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-frm">Bare <code>ccomp</code> / undocumented</td>
<td class="lang-pro">Bare <code>ccomp</code> / undocumented</td>
</tr>
<tr>
<td class="col-feat"><code>xcomp</code> vs. <code>advcl</code> &amp; clausal subtypes</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>xcomp</code> (obligatory control) vs. <code>advcl</code> (adverbial)</td>
<td class="lang-ca lang-sep">Dedicated <code>### Subordination</code> section</td>
<td class="lang-es">Standard / undocumented</td>
<td class="lang-fr">Standard / undocumented</td>
<td class="lang-gl">Standard / undocumented</td>
<td class="lang-it">Adds <code>advcl:pred</code> for predicative adjuncts</td>
<td class="lang-pt">Adds <code>acl:inf</code></td>
<td class="lang-ro">Adds <code>advcl:tcl</code> &amp; <code>ccomp:pmod</code></td>
<td class="lang-lij">Standard / undocumented</td>
<td class="lang-oc">Standard / undocumented</td>
<td class="lang-sc">Standard / undocumented</td>
<td class="lang-scn">Standard / undocumented</td>
<td class="lang-fro">Standard / undocumented</td>
<td class="lang-frm">Standard / undocumented</td>
<td class="lang-pro">Standard / undocumented</td>
</tr>
<tr>
<td class="col-feat">Coordination &amp; <code>parataxis</code> subtypes</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>conj</code>, <code>cc</code>, <code>parataxis</code></td>
<td class="lang-ca lang-sep">Bare relations only</td>
<td class="lang-es">Bare relations only</td>
<td class="lang-fr"><code>conj:reform</code>, <code>parataxis:insert</code>, <code>parataxis:parenth</code></td>
<td class="lang-gl">Bare relations only</td>
<td class="lang-it"><code>conj:reform</code>, <code>parataxis:appos/discourse/hashtag/insert/nsubj/obj/parenth/restart</code></td>
<td class="lang-pt">Bare relations only</td>
<td class="lang-ro">Bare relations only</td>
<td class="lang-lij">Bare relations only</td>
<td class="lang-oc">Bare relations only</td>
<td class="lang-sc">Bare relations only</td>
<td class="lang-scn">Bare relations only</td>
<td class="lang-fro"><code>cc:nc</code> (sentence-initial conjunction)</td>
<td class="lang-frm"><code>cc:nc</code></td>
<td class="lang-pro">Bare relations only</td>
</tr>
</tbody>
</table>
</div>


## 5. Grew Query Results (51 Curated Treebanks, UD v2.19)

Expand any query suite below to inspect copyable Grew patterns, `universal.grew.fr` links, 14-language summaries, editable 51-treebank tables, and matched example sentences.

<details id="q11-relative-clauses" class="ud-texts-box grew-query-box">
<summary><strong>11. Relative clauses (<code>acl:relcl</code> &amp; <code>*:relcl</code> extensions)</strong> — 4 patterns · 60,928 matches in 12/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q11-relative-clauses.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q11-relative-clauses.csv)

Checks universal `acl:relcl` adoption (including `oc-TTB` = 0 vs. `pro-CorAG`/`pro-CronOc`) and Italian/Ligurian extensions (`advcl:relcl`, `ccomp:relcl`, `csubj:relcl`).

### Grew Queries

#### 1. `acl:relcl`

```text
pattern { N -[acl:relcl]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bacl%3Arelcl%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `advcl:relcl`

```text
pattern { X -[advcl:relcl]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Badvcl%3Arelcl%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `ccomp:relcl`

```text
pattern { X -[ccomp:relcl]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bccomp%3Arelcl%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `csubj:relcl`

```text
pattern { X -[csubj:relcl]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bcsubj%3Arelcl%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `acl:relcl` | `advcl:relcl` | `ccomp:relcl` | `csubj:relcl` | Top `V.upos` (`acl:relcl`) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **7,966** | 0 | 0 | 0 | `VERB` (7,449), `ADJ` (223), `NOUN` (209), `AUX` (37), `PROPN` (14) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **13,444** | 0 | 0 | 0 | `VERB` (12,519), `NOUN` (398), `ADJ` (370), `PRON` (51), `AUX` (40) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **6,121** | 0 | 0 | 0 | `VERB` (5,535), `NOUN` (248), `ADJ` (219), `PRON` (67), `ADV` (15) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **57** | 0 | 0 | 0 | `VERB` (54), `ADJ` (1), `PROPN` (1), `NOUN` (1) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **12,780** | **125** | 0 | 0 | `VERB` (11,797), `ADJ` (409), `NOUN` (355), `PRON` (78), `ADV` (49) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **11,885** | 0 | 0 | 0 | `VERB` (11,019), `NOUN` (398), `ADJ` (333), `PRON` (73), `PROPN` (27) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | 0 | 0 | 0 | 0 | — |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **103** | **1** | 0 | 0 | `VERB` (85), `ADJ` (8), `PRON` (4), `NOUN` (4), `PROPN` (1) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | 0 | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **87** | 0 | 0 | 0 | `VERB` (81), `ADJ` (3), `NOUN` (2), `AUX` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **132** | 0 | 0 | 0 | `VERB` (118), `NOUN` (4), `ADJ` (4), `PRON` (3), `AUX` (2) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **3,798** | 0 | 0 | 0 | `VERB` (3,515), `ADJ` (161), `NOUN` (97), `AUX` (11), `PROPN` (6) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **3,039** | **38** | 0 | 0 | `VERB` (2,751), `ADJ` (124), `NOUN` (120), `AUX` (17), `PRON` (13) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **1,516** | 0 | 0 | 0 | `VERB` (1,414), `NOUN` (51), `ADJ` (29), `PRON` (10), `ADV` (10) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **60,928** | **164** | **0** | **0** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q11-relative-clauses.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q11-relative-clauses.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>acl:relcl</code></th>
<th class="lang-ud"><code>advcl:relcl</code></th>
<th class="lang-ud"><code>ccomp:relcl</code></th>
<th class="lang-ud"><code>csubj:relcl</code></th>
<th class="lang-ud">Top <code>V.upos</code> (<code>acl:relcl</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>7,966</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>VERB</code> (7,449), <code>ADJ</code> (223), <code>NOUN</code> (209), <code>AUX</code> (37)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>3,240</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (2,950), <code>NOUN</code> (129), <code>ADJ</code> (107), <code>PRON</code> (30)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>861</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (805), <code>NOUN</code> (32), <code>ADJ</code> (23), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>520</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (472), <code>NOUN</code> (27), <code>ADJ</code> (16), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>311</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (268), <code>ADJ</code> (17), <code>NOUN</code> (8), <code>PRON</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>509</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (432), <code>ADJ</code> (29), <code>NOUN</code> (21), <code>PRON</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>301</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (256), <code>NOUN</code> (23), <code>ADJ</code> (14), <code>PRON</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>227</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (217), <code>ADJ</code> (9), <code>PROPN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>77</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (71), <code>NOUN</code> (4), <code>ADJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>75</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (64), <code>NOUN</code> (4), <code>PRON</code> (3), <code>ADJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>121</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>VERB</code> (112), <code>NOUN</code> (5), <code>ADJ</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>2,918</strong></td>
<td class="lang-frm"><strong>38</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>VERB</code> (2,639), <code>ADJ</code> (120), <code>NOUN</code> (115), <code>AUX</code> (17)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>251</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>VERB</code> (241), <code>NOUN</code> (5), <code>ADJ</code> (4), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>3,547</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>VERB</code> (3,274), <code>ADJ</code> (157), <code>NOUN</code> (92), <code>AUX</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>57</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>VERB</code> (54), <code>ADJ</code> (1), <code>PROPN</code> (1), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>3,173</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (2,996), <code>ADJ</code> (83), <code>NOUN</code> (77), <code>PRON</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>2,993</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (2,760), <code>ADJ</code> (111), <code>NOUN</code> (93), <code>PRON</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>3,250</strong></td>
<td class="lang-it"><strong>119</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (2,948), <code>ADJ</code> (125), <code>NOUN</code> (86), <code>ADV</code> (34)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>349</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (293), <code>NOUN</code> (19), <code>ADJ</code> (14), <code>PROPN</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>83</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (81), <code>NOUN</code> (1), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>531</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (497), <code>NOUN</code> (16), <code>ADJ</code> (13), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>207</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (195), <code>NOUN</code> (5), <code>PRON</code> (4), <code>AUX</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>846</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (791), <code>ADJ</code> (16), <code>AUX</code> (9), <code>NOUN</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>241</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (213), <code>ADJ</code> (13), <code>NOUN</code> (11), <code>PROPN</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>1,107</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (1,023), <code>NOUN</code> (39), <code>ADJ</code> (33), <code>PRON</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>103</strong></td>
<td class="lang-lij"><strong>1</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>VERB</code> (85), <code>ADJ</code> (8), <code>PRON</code> (4), <code>NOUN</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>402</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>VERB</code> (365), <code>NOUN</code> (21), <code>ADJ</code> (7), <code>PRON</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>1,114</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>VERB</code> (1,049), <code>NOUN</code> (30), <code>ADJ</code> (22), <code>ADV</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>2,745</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (2,539), <code>ADJ</code> (100), <code>NOUN</code> (70), <code>PRON</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>3,241</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (3,081), <code>NOUN</code> (108), <code>PRON</code> (20), <code>ADJ</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>233</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (216), <code>ADJ</code> (8), <code>NOUN</code> (7), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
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
<td class="lang-pt"><strong>2,112</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (1,922), <code>ADJ</code> (100), <code>NOUN</code> (84), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>1,907</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (1,744), <code>NOUN</code> (78), <code>ADJ</code> (56), <code>PRON</code> (17)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>977</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (906), <code>NOUN</code> (33), <code>ADJ</code> (29), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>248</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (219), <code>NOUN</code> (11), <code>ADJ</code> (8), <code>PRON</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>134</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (123), <code>ADJ</code> (5), <code>PRON</code> (4), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>288</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (269), <code>ADJ</code> (8), <code>NOUN</code> (5), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>87</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>VERB</code> (81), <code>ADJ</code> (3), <code>NOUN</code> (2), <code>AUX</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>132</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>VERB</code> (118), <code>NOUN</code> (4), <code>ADJ</code> (4), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>7,874</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (7,296), <code>ADJ</code> (240), <code>NOUN</code> (236), <code>AUX</code> (36)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>5,292</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (4,959), <code>NOUN</code> (156), <code>ADJ</code> (124), <code>PRON</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>244</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (233), <code>ADJ</code> (5), <code>NOUN</code> (4), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>34</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (31), <code>NOUN</code> (2), <code>ADJ</code> (1)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (12 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s9`): Un d' aquests casos ha estat el de els **Armats** de Manresa , que van **utilitzar** el Palau Firal durant 11 dies per a els assajos .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s1`): … por sus detractores de incontinencia verbal , enmudeció desde el **momento** en el que el Tribunal Supremo de Justicia ( TSJ ) **decidió** suspender temporalmente los …
- **`fr-GSD`** (`fr-ud-dev_00004`): L' « oasis de vie » , dans un **milieu** où **règne** l' obscurité totale et une pression hydrostatique importante , est riche et varié …
- **`gl-CTG`** (`dev-6`): As **situacións** de pobreza severa _ en as que as persoas **viven** a a marxe de a …
- **`it-ISDT`** (`isst_tanl-124`): Tutti gli esseri umani sanno di poter essere più di **ciò** che **sono** .
- **`pt-Bosque`** (`CF877-2`): Vera Lúcia Barbosa , 40 , morreu em a última quarta presa por o cinto de segurança a o **carro** em que **estava** , que caiu em o rio Tietê .
- **`lij-GLT`** (`bdl-c00-p003-s001`): Graçie de i **çetroin** , che me son **arrivæ** ; m' é arrivou ascì a vòstra lettia de a …
- **`sc-ContSar`** (`casteddu-wiki-2`): Tenit assumancu 150.000 abitadoris , intamis chi sa **Cittadi** Metropolitana sua ( chi **abarcat** is comunus de Su Masi , Assèmini , Cabuderra , …
- **`scn-STB`** (`amarasapi_1`): « Amara a mia , a stu Zuccu , e a **cu'** mi cci **purtau** ! » , arripitiva 'n sichitanza Nardu .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): Premierement , l' en doit savoir que un **homme** qui **achate** terre la puet donner a qui que il veut dedens l' an et …
- **`frm-ALTM`** (`1425_Style_1_1_1_1_1`): … Eglise de la paroisse ne les jours de toutes les **festes** que la court de l' église **cesse** , ne les vacacions de messions et l' …
- **`pro-CronOc`** (`13th_Lagrasse_1230`): Per estiers cresatz que Karles ha donada Narbona ad .I. **N'** Aymeric que **es** de los pus nobles baros de Franssa e de los pus pros segon que ey ausit comtar .

</details>

</details>

<details id="q14-xcomp-vs-advcl" class="ud-texts-box grew-query-box">
<summary><strong>14. Subordination: <code>xcomp</code> vs. <code>advcl</code>, <code>advcl:pred</code>, and <code>acl:inf</code></strong> — 4 patterns · 61,884 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q14-xcomp-vs-advcl.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q14-xcomp-vs-advcl.csv)

Compares `xcomp` vs. `advcl` frequencies and dependent UPOS distributions (plus `advcl:pred` and `acl:inf`) to spot cross-treebank divergence in control infinitives and secondary predicates.

### Grew Queries

#### 1. `xcomp`

```text
pattern { V -[xcomp]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bxcomp%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `advcl`

```text
pattern { V -[advcl]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Badvcl%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `advcl:pred`

```text
pattern { V -[advcl:pred]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Badvcl%3Apred%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `acl:inf`

```text
pattern { N -[acl:inf]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bacl%3Ainf%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `xcomp` | `advcl` | `advcl:pred` | `acl:inf` | Top `X.upos` (`xcomp`) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **4,567** | **6,918** | 0 | 0 | `VERB` (3,518), `ADJ` (825), `NOUN` (143), `DET` (24), `AUX` (19) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **9,010** | **16,807** | 0 | 0 | `VERB` (6,702), `ADJ` (1,474), `NOUN` (510), `PROPN` (189), `PRON` (51) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **8,809** | **7,000** | 0 | 0 | `VERB` (6,760), `NOUN` (877), `ADJ` (773), `PROPN` (232), `ADV` (47) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **1,172** | **1,315** | 0 | 0 | `VERB` (658), `ADJ` (318), `NOUN` (154), `PRON` (19), `PROPN` (6) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **7,577** | **15,461** | **376** | 0 | `VERB` (4,291), `ADJ` (1,923), `NOUN` (938), `PROPN` (159), `ADV` (91) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **15,992** | **15,378** | 0 | **52** | `VERB` (11,520), `ADJ` (2,980), `NOUN` (1,217), `PROPN` (116), `PRON` (58) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **5,929** | **20,730** | 0 | 0 | `VERB` (2,178), `NOUN` (1,979), `ADJ` (1,147), `PROPN` (204), `PRON` (177) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **91** | **94** | 0 | 0 | `VERB` (71), `ADJ` (9), `NOUN` (8), `PRON` (3) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **543** | **393** | 0 | 0 | `VERB` (460), `ADJ` (64), `NOUN` (14), `PRON` (4), `NUM` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **81** | **116** | 0 | 0 | `VERB` (53), `NOUN` (12), `ADJ` (9), `PROPN` (4), `ADV` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **208** | **237** | 0 | 0 | `VERB` (154), `ADJ` (34), `NOUN` (11), `PROPN` (8), `PRON` (1) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **3,343** | **5,738** | 0 | 0 | `VERB` (2,801), `NOUN` (232), `ADJ` (217), `PROPN` (79), `PRON` (8) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **2,430** | **3,318** | 0 | 0 | `VERB` (2,046), `NOUN` (159), `ADJ` (110), `PROPN` (94), `ADV` (11) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **2,132** | **2,953** | 0 | 0 | `VERB` (1,894), `ADJ` (163), `NOUN` (45), `PROPN` (25), `PRON` (4) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **61,884** | **96,458** | **376** | **52** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q14-xcomp-vs-advcl.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q14-xcomp-vs-advcl.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>xcomp</code></th>
<th class="lang-ud"><code>advcl</code></th>
<th class="lang-ud"><code>advcl:pred</code></th>
<th class="lang-ud"><code>acl:inf</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>xcomp</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>4,567</strong></td>
<td class="lang-ca"><strong>6,918</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>VERB</code> (3,518), <code>ADJ</code> (825), <code>NOUN</code> (143), <code>DET</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>4,474</strong></td>
<td class="lang-fr"><strong>3,454</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (3,098), <code>NOUN</code> (639), <code>ADJ</code> (455), <code>PROPN</code> (189)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>1,148</strong></td>
<td class="lang-fr"><strong>1,441</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (1,029), <code>ADJ</code> (54), <code>NOUN</code> (42), <code>PROPN</code> (18)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>879</strong></td>
<td class="lang-fr"><strong>617</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (732), <code>NOUN</code> (70), <code>ADJ</code> (68), <code>PROPN</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>538</strong></td>
<td class="lang-fr"><strong>437</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (473), <code>ADJ</code> (36), <code>NOUN</code> (18), <code>ADV</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>553</strong></td>
<td class="lang-fr"><strong>363</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (490), <code>ADJ</code> (33), <code>NOUN</code> (22), <code>ADV</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>464</strong></td>
<td class="lang-fr"><strong>282</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (365), <code>ADJ</code> (76), <code>NOUN</code> (15), <code>PROPN</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>401</strong></td>
<td class="lang-fr"><strong>199</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (331), <code>ADJ</code> (36), <code>NOUN</code> (29), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>242</strong></td>
<td class="lang-fr"><strong>106</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (153), <code>NOUN</code> (34), <code>ADV</code> (34), <code>PROPN</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>110</strong></td>
<td class="lang-fr"><strong>101</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (89), <code>ADJ</code> (12), <code>NOUN</code> (8), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>121</strong></td>
<td class="lang-frm"><strong>177</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>VERB</code> (114), <code>NOUN</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>2,309</strong></td>
<td class="lang-frm"><strong>3,141</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>VERB</code> (1,932), <code>NOUN</code> (152), <code>ADJ</code> (110), <code>PROPN</code> (94)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>163</strong></td>
<td class="lang-fro"><strong>401</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>VERB</code> (151), <code>ADJ</code> (11), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>3,180</strong></td>
<td class="lang-fro"><strong>5,337</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>VERB</code> (2,650), <code>NOUN</code> (231), <code>ADJ</code> (206), <code>PROPN</code> (79)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>237</strong></td>
<td class="lang-gl"><strong>366</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>VERB</code> (190), <code>ADJ</code> (35), <code>NOUN</code> (11), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>265</strong></td>
<td class="lang-gl"><strong>211</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>VERB</code> (223), <code>ADJ</code> (32), <code>NOUN</code> (9), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>670</strong></td>
<td class="lang-gl"><strong>738</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADJ</code> (251), <code>VERB</code> (245), <code>NOUN</code> (134), <code>PRON</code> (17)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>2,274</strong></td>
<td class="lang-it"><strong>3,725</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (1,324), <code>ADJ</code> (514), <code>NOUN</code> (330), <code>PROPN</code> (65)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>998</strong></td>
<td class="lang-it"><strong>3,985</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ADJ</code> (408), <code>VERB</code> (300), <code>NOUN</code> (264), <code>PROPN</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>1,459</strong></td>
<td class="lang-it"><strong>3,830</strong></td>
<td class="lang-it"><strong>376</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (782), <code>ADJ</code> (472), <code>ADV</code> (76), <code>DET</code> (49)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>248</strong></td>
<td class="lang-it"><strong>381</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (145), <code>ADJ</code> (42), <code>NOUN</code> (32), <code>PROPN</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>118</strong></td>
<td class="lang-it"><strong>110</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (82), <code>ADJ</code> (27), <code>PROPN</code> (5), <code>NOUN</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>180</strong></td>
<td class="lang-it"><strong>350</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (124), <code>ADJ</code> (44), <code>NOUN</code> (11), <code>DET</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>457</strong></td>
<td class="lang-it"><strong>698</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (280), <code>ADJ</code> (92), <code>NOUN</code> (71), <code>PROPN</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>261</strong></td>
<td class="lang-it"><strong>293</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (186), <code>ADJ</code> (37), <code>NOUN</code> (26), <code>PROPN</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>939</strong></td>
<td class="lang-it"><strong>1,242</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (648), <code>ADJ</code> (140), <code>NOUN</code> (98), <code>PROPN</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>249</strong></td>
<td class="lang-it"><strong>250</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (157), <code>ADJ</code> (45), <code>NOUN</code> (42), <code>PROPN</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>394</strong></td>
<td class="lang-it"><strong>597</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (263), <code>ADJ</code> (102), <code>NOUN</code> (15), <code>PRON</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>91</strong></td>
<td class="lang-lij"><strong>94</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>VERB</code> (71), <code>ADJ</code> (9), <code>NOUN</code> (8), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>543</strong></td>
<td class="lang-oc"><strong>393</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>VERB</code> (460), <code>ADJ</code> (64), <code>NOUN</code> (14), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>572</strong></td>
<td class="lang-pro"><strong>913</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>VERB</code> (468), <code>ADJ</code> (76), <code>PROPN</code> (15), <code>NOUN</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>1,560</strong></td>
<td class="lang-pro"><strong>2,040</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>VERB</code> (1,426), <code>ADJ</code> (87), <code>NOUN</code> (33), <code>PROPN</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>3,209</strong></td>
<td class="lang-pt"><strong>2,640</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (2,430), <code>NOUN</code> (355), <code>ADJ</code> (329), <code>PRON</code> (36)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>3,138</strong></td>
<td class="lang-pt"><strong>2,670</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>52</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADJ</code> (1,649), <code>VERB</code> (1,325), <code>NOUN</code> (136), <code>PROPN</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>387</strong></td>
<td class="lang-pt"><strong>119</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (312), <code>ADJ</code> (33), <code>NOUN</code> (23), <code>ADV</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>2,690</strong></td>
<td class="lang-pt"><strong>1,164</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (2,683), <code>ADJ</code> (3), <code>NOUN</code> (2), <code>AUX</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>2,224</strong></td>
<td class="lang-pt"><strong>3,729</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (1,411), <code>NOUN</code> (448), <code>ADJ</code> (313), <code>PROPN</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>2,354</strong></td>
<td class="lang-pt"><strong>2,325</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (1,795), <code>ADJ</code> (345), <code>NOUN</code> (167), <code>PROPN</code> (23)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>880</strong></td>
<td class="lang-pt"><strong>1,388</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (696), <code>ADJ</code> (140), <code>NOUN</code> (41), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>307</strong></td>
<td class="lang-pt"><strong>351</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (235), <code>ADJ</code> (52), <code>NOUN</code> (13), <code>AUX</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>304</strong></td>
<td class="lang-pt"><strong>288</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (226), <code>ADJ</code> (62), <code>NOUN</code> (12), <code>AUX</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>499</strong></td>
<td class="lang-pt"><strong>704</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (407), <code>ADJ</code> (54), <code>NOUN</code> (20), <code>ADV</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>1,167</strong></td>
<td class="lang-ro"><strong>3,279</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>NOUN</code> (418), <code>ADJ</code> (382), <code>VERB</code> (273), <code>ADV</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>485</strong></td>
<td class="lang-ro"><strong>1,411</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>NOUN</code> (237), <code>ADJ</code> (130), <code>VERB</code> (59), <code>ADV</code> (45)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>4,277</strong></td>
<td class="lang-ro"><strong>16,040</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>VERB</code> (1,846), <code>NOUN</code> (1,324), <code>ADJ</code> (635), <code>PROPN</code> (182)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>81</strong></td>
<td class="lang-sc"><strong>116</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>VERB</code> (53), <code>NOUN</code> (12), <code>ADJ</code> (9), <code>PROPN</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>208</strong></td>
<td class="lang-scn"><strong>237</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>VERB</code> (154), <code>ADJ</code> (34), <code>NOUN</code> (11), <code>PROPN</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>5,392</strong></td>
<td class="lang-es"><strong>9,223</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (4,366), <code>ADJ</code> (742), <code>NOUN</code> (213), <code>PRON</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>3,072</strong></td>
<td class="lang-es"><strong>7,118</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (1,893), <code>ADJ</code> (693), <code>NOUN</code> (262), <code>PROPN</code> (179)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>470</strong></td>
<td class="lang-es"><strong>180</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (371), <code>NOUN</code> (35), <code>ADJ</code> (35), <code>ADV</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>76</strong></td>
<td class="lang-es"><strong>286</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (72), <code>ADJ</code> (4)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-4-s5`): Aquest mateix vaixell **tornarà** a **atracar** a el port de Tarragona els propers dies 11 i 18 de juny .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s1`): … el que el Tribunal Supremo de Justicia ( TSJ ) **decidió** **suspender** temporalmente los comicios múltiples ante la imposibilidad " técnica " de celebrar los el …
- **`fr-GSD`** (`fr-ud-dev_00004`): … poissons , de crustacés , de poulpes dans des zones **pensées** jusqu' alors **désertiques** .
- **`gl-TreeGal`** (`7`): … con a democracia e con o dereito de todas as **persoas** e pobos a **vivir** en liberdade é irrenunciábel , e convencidos de que o dereito …
- **`it-ISDT`** (`isst_tanl-124`): Tutti gli esseri umani **sanno** di poter essere **più** di ciò che sono .
- **`pt-Bosque`** (`CF876-6`): Pelo menos três acontecimentos **podem** ser **destacados** por o seu papel indutor de transformações :
- **`ro-RRT`** (`dev-1`): … Blocului Victoria , deși nu destul de repede pentru a **împiedica** un vârtej de praf și nisip să **pătrundă** o dată cu el .
- **`lij-GLT`** (`bdl-c00-p005-s001`): … , e che quand' a vëgne à Milan a s' **incarrega** de **tegnî** vòstra figgia in cà sò , de dâ ghe a mente e de …
- **`oc-TTB`** (`Linguistica_Occitana_languedocien.conllu.s4`): Mas nos **anam** **concentrar** aicí sus la basa textuala que permetrà de recampar de matèria viva , e …
- **`sc-ContSar`** (`casteddu-wiki-8`): Est puru su **centru** economicu e de s' industria , ca **tenit** unu portu de is prus de importu …
- **`scn-STB`** (`amarasapi_5`): Nuḍḍu di li dui si la **fidava** a **parrari** , l' ùnici scrusci èranu i so ciati allintati e u ticchi-tacchi di lu muturi ca si stava rifriddannu .
- **`fro-ALTM`** (`1314_Atir_1_1_3_1_1`): Item , l' en doit savoir , puis que fame est mariée , que l' en n' est pas **tenu** a **respondre** li de partie .
- **`frm-ALTM`** (`1425_Style_1_1_1_1_1`): Il **est** à **noter** que l' en ne plaide en aucunes festes de Nostre Dame à IX …
- **`pro-CronOc`** (`13th_Lagrasse_1230`): Per estiers cresatz que Karles ha donada Narbona ad .I. N' Aymeric que es de los pus nobles baros de Franssa e de los pus pros segon que ey **ausit** **comtar** .

</details>

</details>
