# `obl:arg` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/obl-arg.html)

## UD General Definition

**`obl:arg`** — *oblique argument* ([UD General ↗](https://universaldependencies.org/u/dep/obl-arg.html))

> The relation `obl:arg` is used for oblique arguments and distinguishes them from
> adjuncts, which use the plain `obl` relation. It is thus possible to preserve
> the notion of _object_ as it is defined in the traditional grammar of some
> languages, where it essentially follows the distinction between arguments and
> adjuncts (which is otherwise not reflected in the main UD relation types — see the
> discussion [here](https://universaldependencies.org/u/../../u/overview/syntax.html#avoiding-an-argumentadjunct-distinction)).
> A Czech example:

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q02-iobj-vs-obl-arg">02. Indirect objects: iobj vs. obl:arg &amp; nominal iobj</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`fr`](/languages/fr/dep/obl-arg), [`lij`](/languages/lij/dep/obl-arg)

No dedicated `dep/obl-arg.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | argument | 63 | 2 | [`fr/dep/obl-arg`](/languages/fr/dep/obl-arg) |
| **Ligurian** | `lij` | Tier 2 | oblique argument | 245 | 2 | [`lij/dep/obl-arg`](/languages/lij/dep/obl-arg) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/obl-arg.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/obl-arg.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 56 words</summary>

*Shortdef: argument* · [Open original page](/languages/fr/dep/obl-arg)

The relation `obl:arg` is used for oblique arguments.

An example from **UD_French-Rhapsodie**:

```sdparse
elle dit bonjour à Sanata . \n she says hello to Sanata.
obl:arg(dit, Sanata)
case(Sanata, à)
```

An example from **UD_French-GSD**:

```sdparse
L' expédition dispose de deux bateaux \n The expedition has two ships
obl:arg(dispose, bateaux)
```

</details>

<details open>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 239 words</summary>

*Shortdef: oblique argument* · [Open original page](/languages/lij/dep/obl-arg)

The `obl:arg` relation is used for oblique nominal arguments selected by a verb or adjective. This includes oblique arguments introduced by causative and permissive constructions.

In _a l’à parlou de politica inte unn’intervista_ “she spoke about politics in an interview”, _de politica_ specifies the topic and takes `obl:arg`, whereas _inte unn’intervista_ gives the setting and takes [`obl`](https://universaldependencies.org/u/dep/obl.html):

```conllu
1	a	o	PRON	_	_	4	nsubj	_	Gloss=she
2	l’	l'	PART	_	_	4	dep	_	SpaceAfter=No
3	à	avei	AUX	_	_	4	aux	_	Gloss=has
4	parlou	parlâ	VERB	_	_	0	root	_	Gloss=spoken
5	de	de	ADP	_	_	6	case	_	Gloss=about
6	politica	politica	NOUN	_	_	4	obl:arg	_	Gloss=politics
7	inte	inte	ADP	_	_	9	case	_	Gloss=in
8	unn’	un	DET	_	_	9	det	_	Gloss=an|SpaceAfter=No
9	intervista	intervista	NOUN	_	_	4	obl	_	Gloss=interview

```

<a id="adjectival-complement"></a>

Adjectives also take oblique arguments, as in _piñe d’ægua_ “full of water”:

```conllu
1	case	casa	NOUN	_	_	0	root	_	Gloss=houses
2	piñe	pin	ADJ	_	_	1	amod	_	Gloss=full
3	d’	de	ADP	_	_	4	case	_	Gloss=of|SpaceAfter=No
4	ægua	ægua	NOUN	_	_	2	obl:arg	_	Gloss=water

```

For an agent attached to a passive participle, see the example under [obl:agent](/languages/lij/dep/obl-agent#passive-participle).

Oblique modifiers take [`obl`](https://universaldependencies.org/u/dep/obl.html). Passive agents take [`obl:agent`](https://universaldependencies.org/languages/lij/dep/obl-agent), and dative clitic arguments take [`iobj`](https://universaldependencies.org/languages/lij/dep/iobj).

</details>

</details>
