# 3.5. MISC attributes

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Documentation of tags, features and relations · [UD General Guideline ↗](https://universaldependencies.org/misc.html)

## 1. UD General Reference

> The 10th CoNLL-U column (`MISC`) stores token-level annotations outside core morphosyntax: `SpaceAfter=No`, `Gloss=...`, `Translit=...`, `CorrectForm=...`, `Lang=...`, coreference/entity markup, and (historically) `ExtPos` (now promoted to `FEATS`).

Official UD page: [https://universaldependencies.org/misc.html](https://universaldependencies.org/misc.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 6/14 curated varieties** · Silent in: `gl`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Syntax › Core Arguments, Oblique Arguments and Adjuncts (mention)`, `Syntax › Subordination (mention)` | — | — | 1,450 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Syntax › Core Arguments, Oblique Arguments and Adjuncts (mention)` | — | — | 430 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | — | — | [1 `feat/`](/languages/fr/feat/) | 272 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | — | — | [1 `feat/`](/languages/it/feat/) | 300 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | `Morphology › Multiword expressions`, `Morphology › Tags (mention)` | — | [1 `feat/`](/languages/pt/feat/) | 312 | [Docs](/languages/pt/) |
| - **Romanian** | `ro` | Tier 1 | — | — | — | 0 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | — | — | [1 `feat/`](/languages/lij/feat/) | 205 | [Docs](/languages/lij/) |
| - **Occitan** | `oc` | Tier 2 | — | — | — | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| - **Sicilian** | `scn` | Tier 2 | — | — | — | 0 | [Docs](/languages/scn/) |
| - **Old French** | `fro` | Tier 3 | — | — | — | 0 | [Docs](/languages/fro/) |
| - **Middle French** | `frm` | Tier 3 | — | — | — | 0 | [Docs](/languages/frm/) |
| - **Old Occitan** | `pro` | Tier 3 | — | — | — | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/15-misc-attributes.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/15-misc-attributes.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (6 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 1,479 words</summary>

**Source: `index.md` — Syntax › Core Arguments, Oblique Arguments and Adjuncts (relevant lines)** ([open full Catalan docs](/languages/ca/))

1	En	en	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	Jordi	Jordi	PROPN	_	Gender=Masc|Number=Sing	4	nsubj	_	Gloss=George
3	va	anar	AUX	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=PAST
4	matar	matar	VERB	_	VerbForm=Inf	0	root	_	Gloss=kill
5	el	el	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	6	det	_	Gloss=the
6	drac	drac	NOUN	_	Gender=Masc|Number=Sing	4	obj	_	Gloss=dragon|SpaceAfter=No
1	En	en	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	Jordi	Jordi	PROPN	_	Gender=Masc|Number=Sing	5	nsubj	_	Gloss=George
3	el	ell	PRON	_	Case=Acc|Gender=Masc|Number=Sing|Person=3|PronType=Prs	5	obj	_	Gloss=him
4	va	anar	AUX	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	5	aux	_	Gloss=PAST
5	matar	matar	VERB	_	VerbForm=Inf	0	root	_	Gloss=kill|SpaceAfter=No
1	Els	el	DET	_	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	2	det	_	Gloss=the
2	perjudicis	perjudici	NOUN	_	Gender=Masc|Number=Plur	4	obj	_	Gloss=damages
3	els	ell	PRON	_	Case=Acc|Number=Plur|Person=3|PronType=Prs	4	expl	_	Gloss=them
4	pateixen	patir	VERB	_	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	0	root	_	Gloss=suffer|SpaceAfter=No
5	els	el	DET	_	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	6	det	_	Gloss=the
6	compradors	comprador	NOUN	_	Gender=Masc|Number=Plur	4	nsubj	_	Gloss=buyers|SpaceAfter=No
1	En	en	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	Pere	Pere	PROPN	_	Gender=Masc|Number=Sing	4	nsubj	_	Gloss=Pere
3	va	anar	AUX	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=PAST
4	regalar	regalar	VERB	_	VerbForm=Inf	0	root	_	Gloss=give
5	un	un	DET	_	Definite=Ind|Gender=Masc|Number=Sing|PronType=Art	6	det	_	Gloss=a
6	llibre	llibre	NOUN	_	Gender=Masc|Number=Sing	4	obj	_	Gloss=book
7	a	a	ADP	_	_	9	case	_	Gloss=to
8	la	el	DET	_	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	9	det	_	Gloss=the
9	Maria	Maria	PROPN	_	Gender=Fem|Number=Sing	4	obl:arg	_	Gloss=Maria|SpaceAfter=No
1	En	en	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	Pere	Pere	PROPN	_	Gender=Masc|Number=Sing	5	nsubj	_	Gloss=Pere
3	li	ell	PRON	_	Case=Dat|Number=Sing|Person=3|PronType=Prs	5	obl:arg	_	Gloss=her
4	va	anar	AUX	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	5	aux	_	Gloss=PAST
5	regalar	regalar	VERB	_	VerbForm=Inf	0	root	_	Gloss=give
6	un	un	DET	_	Definite=Ind|Gender=Masc|Number=Sing|PronType=Art	7	det	_	Gloss=a
7	llibre	llibre	NOUN	_	Gender=Masc|Number=Sing	5	obj	_	Gloss=book|SpaceAfter=No

**Source: `index.md` — Syntax › Subordination (relevant lines)** ([open full Catalan docs](/languages/ca/))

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
1	La	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	professora	professora	NOUN	ncfs000	Gender=Fem|Number=Sing	5	nsubj	_	ArgTem=arg0:agt|Gloss=teacher
3	ho	ell	PRON	pp3nn000	Case=Acc|Gender=Neut|Number=Sing|Person=3|PronType=Prs	5	obj	_	ArgTem=arg2:pat|Gloss=it
4	ha	haver	AUX	vaip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	5	aux	_	Gloss=has
5	reiterat	reiterar	VERB	vmp00sm	Gender=Masc|Number=Sing|Tense=Past|VerbForm=Part	0	root	_	SpaceAfter=No|Gloss=reiterated
6	.	.	PUNCT	fp	PunctType=Peri	5	punct	_	Gloss=.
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
1	La	el	DET	da0fs0	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	víctima	víctima	NOUN	ncfs000	Gender=Fem|Number=Sing	4	nsubj	_	ArgTem=arg0:agt|Gloss=victim
3	va	anar	AUX	vaip3s0	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	4	aux	_	Gloss=PAST
4	aconseguir	aconseguir	VERB	vmn0000	VerbForm=Inf	0	root	_	Gloss=manage
5	fer	fer	VERB	vmn0000	VerbForm=Inf	4	xcomp	_	ArgTem=arg1:pat|Gloss=make
6	lo	ell	PRON	pp3msa00	Case=Acc|Gender=Masc|Number=Sing|Person=3|PronType=Prs	5	obj	_	ArgTem=arg1:pat|Gloss=him
7	desistir	desistir	VERB	vmn0000	VerbForm=Inf	5	xcomp	_	Gloss=give.up
8	en	en	ADP	sps00	_	9	mark	_	Gloss=by
9	oposar	oposar	VERB	vmn0000	VerbForm=Inf	4	advcl	_	ArgTem=argM:adv|Gloss=put.up
10	resistència	resistència	NOUN	ncfs000	Gender=Fem|Number=Sing	9	obj	_	ArgTem=arg1:pat|Gloss=resistence
11	a	a	ADP	sps00	_	12	case	_	Gloss=to
12	mossegades	mossegada	NOUN	ncfp000	Gender=Fem|Number=Plur	9	obl	_	SpaceAfter=No|ArgTem=argM:mnr|Gloss=bites
13	.	.	PUNCT	fp	PunctType=Peri	4	punct	_	Gloss=.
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

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 447 words</summary>

**Source: `index.md` — Syntax › Core Arguments, Oblique Arguments and Adjuncts (relevant lines)** ([open full Spanish docs](/languages/es/))

1	Jorge	Jorge	PROPN	_	Gender=Masc|Number=Sing	2	nsubj	_	Gloss=George
2	mató	matar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Past|VerbForm=Fin	0	root	_	Gloss=killed
3	a	a	ADP	_	_	5	case	_	Gloss=to
4	el	el	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	5	det	_	Gloss=the
5	dragón	dragón	NOUN	_	Gender=Masc|Number=Sing	2	obj	_	Gloss=dragon|SpaceAfter=No
1	Jorge	Jorge	PROPN	_	Gender=Masc|Number=Sing	3	nsubj	_	Gloss=George
2	lo	él	PRON	_	Case=Acc|Gender=Masc|Number=Sing|Person=3|PronType=Prs	3	obj	_	Gloss=him
3	mató	matar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Past|VerbForm=Fin	0	root	_	Gloss=killed|SpaceAfter=No
1	El	el	DET	_	Definite=Def|Gender=Masc|Number=Sing|PronType=Art	2	det	_	Gloss=the
2	límite	límite	NOUN	_	Gender=Masc|Number=Sing	5	dislocated	_	Gloss=border
3	sur	sur	NOUN	_	Gender=Masc|Number=Sing	2	nmod	_	Gloss=south
4	lo	él	PRON	_	Case=Acc|Gender=Masc|Number=Sing|Person=3|PronType=Prs	5	obj	_	Gloss=him
5	forma	formar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Pres|VerbForm=Fin	0	root	_	Gloss=forms|SpaceAfter=No
6	la	el	DET	_	Definite=Def|Gender=Fem|Number=Sing|PronType=Art	7	det	_	Gloss=the
7	costa	costa	NOUN	_	Gender=Fem|Number=Sing	5	nsubj	_	Gloss=coast|SpaceAfter=No
1	Pedro	Pedro	PROPN	_	Gender=Masc|Number=Sing	3	nsubj	_	Gloss=Pedro
2	la	él	PRON	_	Case=Acc|Gender=Fem|Number=Sing|Person=3|PronType=Prs	3	expl	_	Gloss=her
3	ayudaba	ayudar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Imp|VerbForm=Fin	0	root	_	Gloss=helped
4	a	a	ADP	_	_	5	case	_	Gloss=to
5	ella	él	PRON	_	Case=Acc|Gender=Fem|Number=Sing|Person=3|PronType=Prs	3	obj	_	Gloss=her|SpaceAfter=No
1	Mi	mi	DET	_	Number=Sing|Number[psor]=Sing|Person=1|Poss=Yes|PronType=Prs	2	det	_	Gloss=my
2	padre	padre	NOUN	_	Gender=Masc|Number=Sing	4	nsubj	_	Gloss=father
3	no	no	PART	_	Polarity=Neg	4	advmod	_	Gloss=not
4	alquilará	alquilar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Fut|VerbForm=Fin	0	root	_	Gloss=will.rent
5	su	su	DET	_	Number=Sing|Person=3|Poss=Yes|PronType=Prs	6	det	_	Gloss=his
6	tierra	tierra	NOUN	_	Gender=Fem|Number=Sing	4	obj	_	Gloss=land
7	a	a	ADP	_	_	9	case	_	Gloss=to
8	los	el	DET	_	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	9	det	_	Gloss=the
9	irlandeses	irlandés	NOUN	_	Gender=Masc|Number=Plur	4	obl:arg	_	Gloss=Irish|SpaceAfter=No
1	Mi	mi	DET	_	Number=Sing|Number[psor]=Sing|Person=1|Poss=Yes|PronType=Prs	2	det	_	Gloss=my
2	padre	padre	NOUN	_	Gender=Masc|Number=Sing	5	nsubj	_	Gloss=father
3	no	no	PART	_	Polarity=Neg	5	advmod	_	Gloss=not
4	les	él	PRON	_	Case=Dat|Number=Plur|Person=3|PronType=Prs	5	obl:arg	_	Gloss=them
5	alquilará	alquilar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Fut|VerbForm=Fin	0	root	_	Gloss=will.rent
6	su	su	DET	_	Number=Sing|Person=3|Poss=Yes|PronType=Prs	7	det	_	Gloss=his
7	tierra	tierra	NOUN	_	Gender=Fem|Number=Sing	5	obj	_	Gloss=land|SpaceAfter=No
1	Pedro	Pedro	PROPN	_	Gender=Masc|Number=Sing	3	nsubj	_	Gloss=Pedro
2	le	él	PRON	_	Case=Dat|Number=Sing|Person=3|PronType=Prs	3	expl	_	Gloss=her
3	dio	dar	VERB	_	Mood=Ind|Number=Sing|Person=3|Tense=Past|VerbForm=Fin	0	root	_	Gloss=gave
4	un	un	DET	_	Definite=Ind|Gender=Masc|Number=Sing|PronType=Art	5	det	_	Gloss=a
5	libro	libro	NOUN	_	Gender=Masc|Number=Sing	3	obj	_	Gloss=book
6	a	a	ADP	_	_	7	case	_	Gloss=to
7	María	María	PROPN	_	Gender=Fem|Number=Sing	3	obl:arg	_	Gloss=María|SpaceAfter=No

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 272 words</summary>

**Source: `feat/ExtPos.md`** ([open full French docs](/languages/fr/))

This feature indicates, for the head of a [fixed expression](https://universaldependencies.org/u/dep/fixed.html), 
the effective UPOS of the full expression when it differs from the UPOS of the word itself.
Occasionally, `ExtPos` is used even if `ExtPos` = `upos`.

`ExtPos` is used in the [SUD](https://surfacesyntacticud.org/) framework.
It is kept in FEATS in the UD conversion.

****
<a name="ADJ">`ADJ`</a>: adjective-like expression

****
Examples

* _<b>hors pair</b>_ (_hors_ = `ADP`) "unequalled"

****
<a name="ADP">`ADP`</a>: adposition-like expression

****
Examples

* _<b>Il y a</b> un an_ (_Il_ = `PRON`) "One year <b>ago</b>"

****
<a name="ADV">`ADV`</a>: adverb-like expression

****
Examples

* _Que demander <b>de plus</b>_ (_de_ = `ADP`) "what more could you ask for"

****
<a name="CCONJ">`CCONJ`</a>: coordinating conjunction-like expression

****
Examples

* _<b>ainsi que</b>_ (_ainsi_ = `ADV`) "as well as"

****
<a name="DET">`DET`</a>: determiner-like expression

****
Examples

* _le volcan émet <b>de la</b> vapeur_ (_de_ = `ADP`) "volcano emits steam"

****
<a name="INTJ">`INTJ`</a>: interjection-like expression

****
Examples

* _<b>Eh bien</b>_ (Eh = `INTJ`) "Well"

****
<a name="NOUN">`NOUN`</a>: noun-like expression

****
Examples

* _<b>ras le bol</b>_ (_ras_ = `ADJ`) "fed up"

****
<a name="NUM">`NUM`</a>: numeral-like expression

****
Examples

* _<b>k</b>_ (k = `SYM`) "_k_" (mathematical symbol)

****
<a name="PRON">`PRON`</a>: pronoun-like expression

****
Examples

* _<b>peu</b> de temps après_ (_peu_ = `ADV`) "shortly after"

****
<a name="PROPN">`PROPN`</a>: proper noun-like expression

****
Examples

* _C'est le créateur de <b>The Tenth</b>_ (_The_ = `X`) "He is the creator of The Tenth"

****
<a name="SCONJ">`SCONJ`</a>: subordinator-like expression

****
Examples

* _<b>bien que</b>_ (bien = `ADV`) "although"

****
<a name="VERB">`VERB`</a>: subordinator-like expression

****
Examples

* _(<b>cf.</b> Carte Zeno)_ (cf. = `X`) "(see Zeno card)"

**Dedicated `feat/` pages (1)**: [`ExtPos`](/languages/fr/feat/ExtPos)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 280 words</summary>

**Source: `feat/ExtPos.md`** ([open full Italian docs](/languages/it/))

This feature indicates the effective UPOS of an expression when it differs from the UPOS of the head word.

In Italian, only heads of a [`fixed`](https://universaldependencies.org/it/dep/fixed.html) relation employ the feature, though in the future it may be broadened.

`ExtPos` is also used in the [SUD](https://surfacesyntacticud.org/) framework.

****
<a name="ADP">`ADP`</a>: adposition-like expression

****
Examples

* _voglio un gatto <b>invece di</b> un cane_ (_invece_ = `ADV`)
* _<b>prima delle</b> 6 di ieri mattina_ (_prima_ = `ADV`)
* _<b>grazie a</b> un amico_ (_grazie_ = `NOUN`)
* _<b>riguardo a</b> questo_ (_riguardo_ = `NOUN`)
* _<b>prima di</b> dedicarsi alla terza età_ (_prima_ = `ADV`)
****
<a name="ADV">`ADV`</a>: adverb-like expression

****
Examples

* _il "collegato", <b>vale a dire</b> il cuore della Finanziaria_ (_vale_ = `VERB`)
* _<b>man mano</b> che avanzo verso la mèta_ (_man_ = `NOUN`)
* _<b>per di più</b> non era interessato_ (_per_ = `ADP`)

****
<a name="CCONJ">`CCONJ`</a>: coordinating conjunction-like expression

****
Examples

* _Pere <b>oltre che</b> mele_ (_oltre_ = `ADV`)


****
<a name="NOUN">`NOUN`</a>: noun-like expression

****
Examples

* _in un <b>faccia a faccia</b> tra i due_ (_faccia_ = `NOUN`)
* _si interrogarono sul <b>da farsi</b>_ (_da_ = `ADP`)


****
<a name="PRON">`PRON`</a>: pronoun-like expression

****
Examples

* _ci vuole <b>di più</b>_ (_di_ = `ADP`)
* _<b>noi altri</b> non siamo d'accordo_ (_noi_ = `PRON`)


****
<a name="SCONJ">`SCONJ`</a>: subordinating conjunction-like expression

****
Examples

* _<b>anche se</b> è dura_ (_anche_ = `ADV`)
* _<b>a meno che</b> non me lo chieda_ (_a_ = `ADP`)
* _<b>salvo che</b> non si arrenda_ (_salvo_ = `ADP`)
* _<b>da quando</b> lo ha scoperto non ne fa più a meno_ (_da_ = `ADP`)


****
<a name="INTJ">`INTJ`</a>: interjection-like expression

****
Examples

* _<b>mamma mia</b>_

**Dedicated `feat/` pages (1)**: [`ExtPos`](/languages/it/feat/ExtPos)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 333 words</summary>

**Source: `index.md` — Multiword expressions** ([open full Portuguese docs](/languages/pt/))

As documented in [1], the indication of the POS tags in the case of 'fixed' MWEs is particularly relevant, as these ex-pressions are
crystallized in such way that their components can have completely different POStags from the total expression.  Having the information about the POS-tag of the entire MWE inthe MISC field helps to justify some dependency relations. We use adopted the `MWEPOS=VAL` for such cases, where val is any valid value for the UPOSTAG field.

**Source: `feat/ExtPos.md`** ([open full Portuguese docs](/languages/pt/))

This feature indicates, for the head of a [fixed expression](https://universaldependencies.org/en/dep/fixed.html), the
effective UPOS of the full expression when it differs from the UPOS of
the word itself. 

`ExtPos` is used in the [SUD](https://surfacesyntacticud.org/)
framework and appears in the MISC column of some UD treebanks. Its
inclusion in FEATS is currently specific to some treebanks, and only
heads of the `fixed` relation, though in the future it may be
broadened.

Uses in the Bosque treebank need to be double-checked, many cases of
non-fixed relations should not use this feature.

****
<a name="PROPN">`PROPN`</a>: proper noun

****
Examples

* _<b>Fulano de Tal</b>_


****
<a name="AUX">`AUX`</a>: verbal phrase expression

****
Examples

* _<b>vir a ter</b>_


****
<a name="NOUN">`NOUN`</a>: noun-noun expression

****
Examples

* _<b>ponto fraco</b>_


****
<a name="SCONJ">`SCONJ`</a>: subordinator-like expression

****
Examples

* _<b>sem que</b>_


****
<a name="ADV">`ADV`</a>: adverbial expression

****
Examples

* _<b>cerca de</b>_


****
<a name="ADP">`ADP`</a>: adposition-like expression

****
Examples

* _<b>apesar de</b>_


****
<a name="CCONJ">`CCONJ`</a>: coordinating conjunction-like expression

****
Examples

* _<b>no entanto</b>_


****
<a name="INTJ">`INTJ`</a>: interjection expression

****
Examples

* _como <b>é que</b>_


****
<a name="ADJ">`ADJ`</a>: adjectival expression

****
Examples

* _<b>além</b>-Pirinéus_


****
<a name="NUM">`NUM`</a>: numbers

****
Examples

* _<b>meia duzia</b>_

****
<a name="PRON">`PRON`</a>: compound pronoun

****
Examples

* _<b>O que</b> você quer?_

* _Esse é o número para <b>o qual</b> eu telefonei._


**Source: `index.md` — Morphology › Tags (relevant lines)** ([open full Portuguese docs](/languages/pt/))

possible. Moreover, we are using MWEPOS in the Misc field to specify

**Dedicated `feat/` pages (1)**: [`ExtPos`](/languages/pt/feat/ExtPos)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 205 words</summary>

**Source: `feat/Style.md`** ([open full Ligurian docs](/languages/lij/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Expr">Expr</a></td>
  <td><a href="#Vrnc">Vrnc</a></td>
</tr>
</table>

`Style` marks expressive spellings and vernacular forms.

****
<a name="Expr">`Expr`</a>: expressive

`Style=Expr` marks unconventional spellings used to represent pronunciation for expressive effect. These include reductions associated with rapid, casual or slurred speech, such as the indefinite articles _’n_ (for _un_) and _’na_ (for _unna_) and the preposition _p’_ (for _pe_). The corresponding unmarked form is recorded in `CorrectForm` in the `MISC` column. These spellings are not marked `Typo=Yes`.

Ordinary elisions used across written registers do not receive `Style=Expr`. These include _d’_ (for _de_ or _da_), _ch’_ (for _che_), _quand’_ (for _quande_) and _dond’_ (for _donde_).

****
Examples

* _arriva <b>’n</b> mæ amigo_ “a friend of mine is coming” (`CorrectForm=un`)
* _te diggo <b>’na</b> cösa_ “let me tell you one thing” (`CorrectForm=unna`)

****
<a name="Vrnc">`Vrnc`</a>: vernacular

`Style=Vrnc` marks local or vernacular forms that differ from the reference koinè based on urban Genoese. The corresponding reference form is recorded in the project-specific `CommonForm` attribute in the `MISC` column, rather than in `CorrectForm`. Note that vernacular variation alone does not trigger `Typo=Yes`.

****
Examples

* _eiva_ “had” (`Style=Vrnc`, `CommonForm=aiva`)
* _lasciao_ “left” (`Style=Vrnc`, `CommonForm=lasciou`)
**Dedicated `feat/` pages (1)**: [`Style`](/languages/lij/feat/Style)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/15-misc-attributes.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/15-misc-attributes.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat"><code>ExtPos</code> / <code>MWEPOS</code> documented</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>ExtPos</code> promoted to <code>FEATS</code></td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es">Undocumented</td>
<td class="lang-fr"><code>feat/ExtPos.md</code></td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it"><code>feat/ExtPos.md</code></td>
<td class="lang-pt"><code>MWEPOS</code> in <code>index.md</code> + <code>feat/ExtPos.md</code></td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Spoken / Coref / Variation <code>MISC</code> attributes</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Standard <code>MISC</code> keys (<code>Lang</code>, <code>CorrectForm</code>, <code>Entity</code>)</td>
<td class="lang-ca lang-sep">CorefUD entities in <code>ca-AnCora</code> (README only)</td>
<td class="lang-es">CorefUD entities in <code>es-AnCora</code> (README only)</td>
<td class="lang-fr">Undocumented</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it"><code>Lang</code>, <code>Variety</code>, <code>Nonce</code>, <code>ExtUPOS</code>, <code>ExtLemma</code> in <code>KIParlaForest</code> README</td>
<td class="lang-pt">Undocumented</td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij">Style/MISC notes in v2.19 pages</td>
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
