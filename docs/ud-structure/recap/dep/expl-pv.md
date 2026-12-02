# `expl:pv` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/expl-pv.html)

## UD General Definition

**`expl:pv`** — *reflexive clitic with an inherently reflexive verb* ([UD General ↗](https://universaldependencies.org/u/dep/expl-pv.html))

> Reflexive pronouns (see the feature `Reflex`) usually replace objects of verbs.
> However, some verbs are inherently reflexive (also called pronominal verbs in some grammatical traditions),
> i.e. the verb always occurs with a reflexive prounoun, and the pronoun cannot be replaced
> by a non-reflexive pronoun.
>
> With these verbs, the reflexive pronoun is attached as `expl:pv` instead of `obj`.
>
> For example, in Czech:

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a></li></ul></div>

**Documented in 1/14 curated varieties**: [`lij`](/languages/lij/dep/expl-pv)

No dedicated `dep/expl-pv.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Ligurian** | `lij` | Tier 2 | reflexive clitic in a pronominal construction | 271 | 3 | [`lij/dep/expl-pv`](/languages/lij/dep/expl-pv) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/expl-pv.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/expl-pv.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 268 words</summary>

*Shortdef: reflexive clitic in a pronominal construction* · [Open original page](/languages/lij/dep/expl-pv)

The `expl:pv` relation is used for a reflexive clitic that forms part of an inherently reflexive or pronominal verb and does not have a separate argument role.

```conllu
1	mæ	mæ	DET	_	_	2	det	_	Gloss=my
2	moæ	moæ	NOUN	_	_	5	nsubj	_	Gloss=mother
3	a	o	PRON	_	_	5	expl	_	Gloss=she
4	s’	se	PRON	_	_	5	expl:pv	_	Gloss=REFL|SpaceAfter=No
5	avvexiña	avvexinâ	VERB	_	_	0	root	_	Gloss=approaches

```

With verbs of eating and drinking, `expl:pv` also marks reflexive clitics that emphasise the action or its completion. In _me l’ò bevuo_ “I drank it up”, _me_ takes `expl:pv` and _l’_ is the object.

```conllu
1	me	me	PRON	_	_	4	expl:pv	_	Gloss=REFL
2	l’	ô	PRON	_	_	4	obj	_	Gloss=it|SpaceAfter=No
3	ò	avei	AUX	_	_	4	aux	_	Gloss=I-have
4	bevuo	beive	VERB	_	_	0	root	_	Gloss=drunk-up

```

A clitic expressing an actual beneficiary, by contrast, takes [`iobj`](https://universaldependencies.org/languages/lij/dep/iobj):

```conllu
1	m’	me	PRON	_	_	3	iobj	_	Gloss=for-myself|SpaceAfter=No
2	ea	ëse	AUX	_	_	3	aux	_	Gloss=I-had
3	accattou	accattâ	VERB	_	_	0	root	_	Gloss=bought
4	un	un	DET	_	_	6	det	_	Gloss=an
5	vegio	vegio	ADJ	_	_	6	amod	_	Gloss=old
6	giachê	giachê	NOUN	_	_	3	obj	_	Gloss=jacket

```

This relation is limited to reflexive clitics. Other clitics in lexicalised pronominal verbs are analysed according to their syntactic function; a non-reflexive clitic with no separate syntactic function takes [`expl`](https://universaldependencies.org/languages/lij/dep/expl).

</details>

</details>
