# `aux` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/aux_.html)

## UD General Definition

**`aux`** — *auxiliary* ([UD General ↗](https://universaldependencies.org/u/dep/aux_.html))

> An `aux` (auxiliary) of a clause is a function word associated with a verbal predicate that
> expresses categories such as tense, mood, aspect, voice or evidentiality. It is often a verb 
> (which may have non-auxiliary uses as well) but many languages have nonverbal TAME markers and these
> are also treated as instances of `aux`.
>
> **New from v2:** Auxiliaries used to construct the passive [voice](https://universaldependencies.org/u/feat/Voice.html) are now also labeled `aux`,
> although we strongly encourage the use of the subtype `aux:pass` in languages that have a grammaticalized (periphrastic)
> passive.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q04-aux-and-modals">04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) &amp; stale auxpass</a></li></ul></div>

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/aux_), [`fr`](/languages/fr/dep/aux_), [`it`](/languages/it/dep/aux_), [`pt`](/languages/pt/dep/aux_), [`ro`](/languages/ro/dep/aux_), [`fro`](/languages/fro/dep/aux_)

No dedicated `dep/aux_.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | auxiliary | 75 | 1 | [`es/dep/aux_`](/languages/es/dep/aux_) |
| **French** | `fr` | Tier 1 | auxiliary | 197 | 4 | [`fr/dep/aux_`](/languages/fr/dep/aux_) |
| **Italian** | `it` | Tier 1 | auxiliary | 149 | 5 | [`it/dep/aux_`](/languages/it/dep/aux_) |
| **Portuguese** | `pt` | Tier 1 | auxiliary | 122 | 3 | [`pt/dep/aux_`](/languages/pt/dep/aux_) |
| **Romanian** | `ro` | Tier 1 | auxiliary | 55 | 1 | [`ro/dep/aux_`](/languages/ro/dep/aux_) |
| **Old French** | `fro` | Tier 3 | auxiliary | 330 | 3 | [`fro/dep/aux_`](/languages/fro/dep/aux_) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/aux_.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/aux_.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 69 words</summary>

*Shortdef: auxiliary* · [Open original page](/languages/es/dep/aux_)

An auxiliary of a clause is a non-main verb of the clause, e.g., a modal auxiliary, or a form of "estar", "ser" or "haber" in a periphrastic tense.

Spanish modal auxiliaries include (Butt and Benjamin, 2013):

- poder
- saber
- querer
- soler
- deber
- haber (que, de)


```sdparse
Regan ha muerto . \n Regan has died .
aux(muerto, ha)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 188 words</summary>

*Shortdef: auxiliary* · [Open original page](/languages/fr/dep/aux_)

An auxiliary of a clause is a [non-main verb](u-pos/AUX) of the clause.

All French corpora uses 3 auxiliaries: _être_, _avoir_ and _faire_.
Only **UD_French-ParTUT** uses a few other modal verbs as auxiliaries: _pouvoir_, _vouloir_, _aller_.

The dependency `aux` is used in **UD_French-Spoken** and in **UD_French-FTB** for tense auxiliaries only.
**UD_French-ParTUT** uses the dependency `aux` for tense and for modal verbs.
Tense auxiliaries are annotated with the [`aux:tense`](https://universaldependencies.org/languages/fr/dep/aux-tense) relations in the four other French treebanks.

For the passive [voice](u-feat/Voice), the relation is not labeled `aux` but [`aux:pass`](https://universaldependencies.org/languages/fr/dep/aux-pass).
For the causative auxiliary _faire_, the relation is [`aux:caus`](https://universaldependencies.org/languages/fr/dep/aux-caus).

In French, both _être_ and _avoir_ can be used as tense auxiliaries.

```sdparse
Quelles conséquences cela a -t-il eu ? \n What consequences did this have ?
aux(eu, a)
```

```sdparse
c'est l'esprit qui a peut-être changé \n it's the spirit that may have changed
aux(changé,a)
```

```sdparse
je suis restée à Paris \n I stayed in Paris
aux(restée,Paris)
```

In **UD_French-ParTUT**, a few other lemma are used as auxiliaries:
```sdparse
On peut nager dans le lac \n One can swim in the lake
aux(nager, peut)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 139 words</summary>

*Shortdef: auxiliary* · [Open original page](/languages/it/dep/aux_)

An auxiliary of a clause is a non-main verb of the clause. In Italian the two main auxiliary verbs are form of *essere* (to be), *avere* (to have); in periphrastic tenses with the progressive form is used the verb *stare* instead. Modals are also marked as auxiliary (*fare* to do, *sapere* to know, *volere* to want, *potere* to can or *dovere* must). 

* auxiliary *avere*

```sdparse
hanno sparato a sangue freddo
aux(sparato, hanno)
```

* auxiliary *essere*

```sdparse
il sequestro era avvenuto
aux(avvenuto, era)
```

* auxiliary *stare*

```sdparse
stavano realizzando un serbatoio
aux(realizzando, stavano)
```

* modal auxiliaries

```sdparse
non l' hanno potuto ascoltare
aux(ascoltare, potuto)
```
```sdparse
dovrà sparire la figura
aux(sparire, dovrà)
```

Note that the auxiliary verb used to construct the passive voice is not labeled <code>aux</code> but [`aux:pass`](https://universaldependencies.org/languages/it/dep/aux-pass).

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 114 words</summary>

*Shortdef: auxiliary* · [Open original page](/languages/pt/dep/aux_)

An auxiliary of a clause is a [non-main verb](u-pos/AUX) of the
clause, e.g., a modal auxiliary, or a form of _ser, fazer_ or _ter_ in a
periphrastic tense.

Note that in Portuguese, verbs as "começar", "acabar", "terminar" are analysed as aspectualizers of the main verb (following [ROCIO, S. Começar e acabar: aspestualizadores em processo de gramaticalização](http://acervodigital.ufpr.br/bitstream/handle/1884/37207/R%20-%20T%20-%20SIRLEI%20DO%20ROCIO%20CAVALLI.pdf?sequence=3), then they should be tagged as `aux`.

Exception: Auxiliary verb used to construct the passive
[voice](u-feat/Voice) is not labeled `aux` but `auxpass`.

```sdparse
músicos talvez tenham estudado um pouco demais
aux(estudado, tenham)
```
```sdparse
O mesmo não se pode dizer
aux(dizer, pode)
```

```sdparse
Acabou assinando com o Interscope
aux(assinando, Acabou)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 49 words</summary>

*Shortdef: auxiliary* · [Open original page](/languages/ro/dep/aux_)

An auxiliary of a clause is a non-main verb of the clause.

```sdparse
Aș vrea o portocală . \n Would-I want an orange .
aux(vrea, Aș)
```

Exception: The auxiliary verb used to construct the passive voice is not labeled 'aux', but 'auxpass'.

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 307 words</summary>

*Shortdef: auxiliary* · [Open original page](/languages/fro/dep/aux_)

An `aux` (auxiliary) of a clause is a function word associated with a verbal predicate that expresses categories such as tense, mood, aspect, voice or evidentiality. 

```conllu
**visual-style 4 3 aux	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Il	_	PRON	PROper	_	4	nsubj	_	_
2	les	_	PRON	PROper	_	4	obj	_	_
3	ad	_	VERB	VERcjg	_	4	aux	_	_
4	prises	_	VERB	VERppe	_	0	root	_	_

```

Auxiliares used to construct the passive voice are also labeled aux:pass.

```conllu
**visual-style 11 4 aux:pass	color:blue**
**visual-style 9	bgColor:blue**
**visual-style 9	fgColor:white**
**visual-style 11	bgColor:blue**
**visual-style 11	fgColor:white**
1	car	_	CCONJ	CONcoo	_	4	cc:nc	_	_
2	il	_	PRON	PROimp	_	4	expl	_	_
3	n'	_	ADV	ADVneg	_	4	advmod	_	_
4	a	_	VERB	VERcjg	_	0	root	_	_
5	çaienz	_	ADV	ADVgen	_	4	advmod	_	_
6	home	_	NOUN	NOMcom	_	4	obj	_	_
7	qui	_	PRON	PROrel	_	11	nsubj	_	_
8	n'	_	ADV	ADVneg	_	11	advmod	_	_
9	ait	_	AUX	VERcjg	_	11	aux:pass	_	_
10	esté	_	VERB	VERppe	_	11	cop	_	_
11	serviz	_	VERB	VERppe	_	6	acl:relcl	_	_

```

In Old French, modal verbs are considered as semi-auxiliaries.
These semi-auxiliaries include voloir, devoir, povoir, savoir, soloir.

```conllu
**visual-style 4 3 aux	color:blue**
**visual-style 3	bgColor:blue**
**visual-style 3	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Mais	_	CCONJ	CONcoo	_	4	cc:nc	_	_
2	je	_	PRON	PROper	_	4	nsubj	_	_
3	doi	_	VERB	VERcjg	_	4	aux	_	_
4	plorer	_	VERB	VERinf	_	0	root	_	_

```

</details>

</details>
