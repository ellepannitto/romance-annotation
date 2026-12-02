# 1.5. Typos and other errors in underlying text

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Basic principles · [UD General Guideline ↗](https://universaldependencies.org/u/overview/typos.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a></li></ul></div>


## 1. UD General Reference

> UD preserves original surface text without silently correcting it: spelling/orthographic errors are marked with `Typo=Yes` (and optional `CorrectForm` in `MISC`), erroneously split words use `goeswith`, and spoken speech disfluencies/repairs use `reparandum`.

Official UD page: [https://universaldependencies.org/u/overview/typos.html](https://universaldependencies.org/u/overview/typos.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 5/14 curated varieties** · Silent in: `ca`, `gl`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| - **Catalan** | `ca` | Tier 1 | — | — | — | 0 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | — | — | [2 `dep/`](/languages/es/dep/) | 298 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | — | — | [4 `dep/`](/languages/fr/dep/) | 359 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | — | — | [4 `dep/`](/languages/it/dep/) | 559 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | — | — | [2 `dep/`](/languages/pt/dep/) | 106 | [Docs](/languages/pt/) |
| - **Romanian** | `ro` | Tier 1 | — | — | — | 0 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | — | — | [1 `feat/`](/languages/lij/feat/) | 205 | [Docs](/languages/lij/) |
| - **Occitan** | `oc` | Tier 2 | — | — | — | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| - **Sicilian** | `scn` | Tier 2 | — | — | — | 0 | [Docs](/languages/scn/) |
| - **Old French** | `fro` | Tier 3 | — | — | — | 0 | [Docs](/languages/fro/) |
| - **Middle French** | `frm` | Tier 3 | — | — | — | 0 | [Docs](/languages/frm/) |
| - **Old Occitan** | `pro` | Tier 3 | — | — | — | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/05-typos.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/05-typos.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 288 words</summary>

**Source: `dep/discourse-filler.md`** ([open full Spanish docs](/languages/es/))

The `discourse:filler` subtype of the [`discourse`](https://universaldependencies.org/u/dep/discourse.html) relation is used in spoken data for sounds
that have no syntactic or semantic function (they correspond to a pause rather than a real word).
The filler is attached to the head of the phrase in which it occurs.

```sdparse
Yo le suelo decir a mi hermano : Joe , cuidao , eh . \n I him use-to say to my brother : Joe , careful , eh .
discourse:filler(cuidao, eh-13)
```



**Source: `dep/reparandum.md`** ([open full Spanish docs](/languages/es/))

We use `reparandum` to indicate disfluencies overridden in a speech repair. The disfluency is the dependent of the
repair. Such cases, though, do not appear in the AnCora, GSD or PUD treebanks of written Spanish.

Incomplete words that are later corrected and pronounced in their entirety.

```sdparse
Tengo dos pe , perros en casa \n I have two d , dogs at home
reparandum(perros, pe)
```

```sdparse
¿ Y qué anim , qué más animales tenían ? \n And what anim , what more animals did they have ?
reparandum(animales, anim-4)
```

Word replacements or self-corrections during speech.

```sdparse
Pero de ternera no , con , de cerdo . \n But not veal , with , but pork .
reparandum(con, no)
```

```sdparse
Hay una fuente muy buena y él va , él iba a lavar allí . \n There is a very good fountain and he goes , he was going to wash there .
reparandum(iba, va)
```

Repetition of words or entire clauses.

```sdparse
Yo tenía , yo tenía una casa en la montaña . \n I had , I had a house in the mountains .
reparandum(tenía-5, tenía-2)
```

**Dedicated `dep/` pages (2)**: [`discourse:filler`](/languages/es/dep/discourse-filler), [`reparandum`](/languages/es/dep/reparandum)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 342 words</summary>

**Source: `dep/conj-reform.md`** ([open full French docs](/languages/fr/))

The relation `conj:reform` is used in spoken data, when the speaker reformulates an utterance.
The first element is a complete utterance (for incomplete utterances, the relation `reparandum` is used).
The second element is a reformulation of the first.

```sdparse
en fait j' habite dans une maison en banlieue , la banlieue parisienne \n Actually, I live in a house in the suburbs—the Paris suburbs
conj:reform(banlieue-9, banlieue-12)
```


**Source: `dep/discourse-filler.md`** ([open full French docs](/languages/fr/))

The `discourse:filler` subtype of the [`discourse`](https://universaldependencies.org/languages/fr/dep/discourse) relation is used in spoken data for speaker sounds acting as filled pauses to prolong planning time (they correspond to a pause rather than a real word).

```sdparse
alors, euh, c'est pas compliqué . \n then, um, it's not complicated 
discourse:filler(alors,euh)
```

```sdparse
je vais traverser, euh, le boulevard Gambetta . \n I'm going to cross, um, Gambetta Boulevard
discourse:filler(traverser,euh)
```
**Source: `dep/goeswith.md`** ([open full French docs](/languages/fr/))

This relation links two parts of a word that are separated in text that is not well edited, or due to tokenization errors.


|                      |        UD_French-GSD |    UD_French-Sequoia |        UD_French-FQB |        UD_French-PUD |     UD_French-ParTUT |        UD_French-FTB |     UD_French-Spoken |
|----------------------|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|
|             goeswith | [34](http://match.grew.fr/?corpus=UD_French-GSD@2.7&relation=goeswith) [0.01%] | [2](http://match.grew.fr/?corpus=UD_French-Sequoia@2.7&relation=goeswith) [0.00%] | [1](http://match.grew.fr/?corpus=UD_French-FQB@2.7&relation=goeswith) [0.00%] | [3](http://match.grew.fr/?corpus=UD_French-PUD@2.7&relation=goeswith) [0.01%] | [1](http://match.grew.fr/?corpus=UD_French-ParTUT@2.7&relation=goeswith) [0.00%] |      **===========** |      **===========** |

This relation is rarely used in the French treebank.
Most of the times, it is used in cases where the `-` character is missing in the original text like in *lui même* (should be *lui-même*).

```sdparse
Nous avons testé le restaurant ce week end \n We tested this restaurant this week-end
goeswith(week,end)
```

**Source: `dep/reparandum.md`** ([open full French docs](/languages/fr/))

The `reparandum` relation is used to indicate disfluencies overridden in a speech repair.
The disfluency is the dependent of the repair.

Currently this construction is not annotated in the French treebank (but there are probably no attested uses).

```sdparse
Va à droi- à gauche . \n Go to the righ- to the left .
nmod(Va, gauche)
reparandum(gauche, droi-)
case(droi-, à-2)
```
**Dedicated `dep/` pages (4)**: [`conj:reform`](/languages/fr/dep/conj-reform), [`discourse:filler`](/languages/fr/dep/discourse-filler), [`goeswith`](/languages/fr/dep/goeswith), [`reparandum`](/languages/fr/dep/reparandum)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 541 words</summary>

**Source: `dep/conj-reform.md`** ([open full Italian docs](/languages/it/))

The specialization is used in KIParla, a corpus of spoken Italian, for reformulations: the speaker repeats or rephrases an expression, usually to specify or correct it, and the second expression is attached to the first. No coordinating conjunction is involved and the two expressions refer to the same thing. Unlike [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), the first expression is not abandoned: it remains part of the utterance.

```conllu
****
text = le mando una mail oggi quindi oggi stesso e
1	le	le	PRON	_	_	2	iobj	_	_
2	mando	mandare	VERB	_	_	0	root	_	_
3	una	uno	DET	_	_	4	det	_	_
4	mail	mail	NOUN	_	_	2	obj	_	_
5	oggi	oggi	ADV	_	_	2	advmod	_	_
6	quindi	quindi	ADV	_	_	2	advmod	_	_
7	oggi	oggi	ADV	_	_	5	conj:reform	_	_
8	stesso	stesso	ADJ	_	_	7	amod	_	_
9	e	e	CCONJ	_	_	2	cc	_	_
```
**Source: `dep/discourse-filler.md`** ([open full Italian docs](/languages/it/))

The specialization is used in KIParla, a corpus of spoken Italian, for fillers: filled pauses (*eh*, *ehm*) and function words (typically *e*) that fill a pause while the speaker plans the continuation and do not contribute to the syntax of the clause. The filler is attached to the word it precedes.

It differs from [`discourse`](https://universaldependencies.org/languages/it/dep/discourse), which covers discourse particles and markers with a pragmatic function (*allora*, *appunto*, *diciamo*), and from [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), which marks material that is repaired.

```conllu
****
text = eh sì
1	eh	eh	INTJ	_	_	2	discourse:filler	_	_
2	sì	sì	ADV	_	_	0	root	_	_
```

```conllu
****
text = e no questo è suo
1	e	e	CCONJ	_	_	2	discourse:filler	_	_
2	no	no	ADV	_	_	0	root	_	_
3	questo	questo	PRON	_	_	5	nsubj	_	_
4	è	essere	AUX	_	_	5	cop	_	_
5	suo	suo	DET	_	_	2	conj	_	_
```
**Source: `dep/goeswith.md`** ([open full Italian docs](/languages/it/))

<code>goeswith</code> is used in (very few) cases of not well-edited text.

```sdparse
1 ° gennaio
goeswith(1, °)
amod(gennaio, 1)
```
```sdparse
Sta sera tempesta più grande di ieri
goeswith(Sta, sera)
```
**Source: `dep/parataxis-restart.md`** ([open full Italian docs](/languages/it/))

The specialization is used in KIParla, a corpus of spoken Italian, when the speaker abandons a construction and restarts it. The head of the restarted material is attached to the head of the abandoned construction. The abandoned part is kept in the tree and the restart is not syntactically integrated into it. It differs from [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), which marks a single repaired word or phrase, and from [parataxis:parenth](parataxis-parenth), where the main clause continues after the inserted material.

```conllu
****
text = io ho da verb~ dovrei riuscire
1	io	io	PRON	_	_	2	nsubj	_	_
2	ho	avere	VERB	_	_	0	root	_	_
3	da	da	ADP	_	_	4	mark	_	_
4	verb~	verb~	X	_	_	2	xcomp	_	Interrupted=Yes
5	dovrei	dovere	AUX	_	_	6	aux	_	_
6	riuscire	riuscire	VERB	_	_	2	parataxis:restart	_	_
```
**Dedicated `dep/` pages (4)**: [`conj:reform`](/languages/it/dep/conj-reform), [`discourse:filler`](/languages/it/dep/discourse-filler), [`goeswith`](/languages/it/dep/goeswith), [`parataxis:restart`](/languages/it/dep/parataxis-restart)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 100 words</summary>

**Source: `dep/goeswith.md`** ([open full Portuguese docs](/languages/pt/))

This relation links two parts of a word that are separated in text
that is not well edited.
The head is in some sense the “main” part, often the second part.

```sdparse
Computa dor é um aparelho .
goeswith(Computa, dor)
```
**Source: `dep/reparandum.md`** ([open full Portuguese docs](/languages/pt/))

We use `reparandum` to indicate disfluencies overridden in a speech
repair. The disfluency is the dependent of the repair.

```sdparse
Vá para a direi- para a esquerda .
nmod(Vá, esquerda)
reparandum(esquerda, direi-)
case(direi-, para-2)
det(direi-, a-3)
case(esquerda, para-5)
det(esquerda, a-6)
```

**Dedicated `dep/` pages (2)**: [`goeswith`](/languages/pt/dep/goeswith), [`reparandum`](/languages/pt/dep/reparandum)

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

Editable CSV source on GitHub: [`data/ud-structure/05-typos.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/05-typos.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat"><code>Typo=Yes</code> feature page</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>Typo=Yes</code> + optional <code>CorrectForm</code> in <code>MISC</code></td>
<td class="lang-ca lang-sep">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-es">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-fr">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-gl">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-it">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-pt">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-ro">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-lij">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-oc">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-sc">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-scn">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-fro">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-frm">No dedicated <code>feat/Typo.md</code></td>
<td class="lang-pro">No dedicated <code>feat/Typo.md</code></td>
</tr>
<tr>
<td class="col-feat"><code>goeswith</code> documented</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Erroneously split word tokens</td>
<td class="lang-ca lang-sep">-</td>
<td class="lang-es">-</td>
<td class="lang-fr">Yes (<code>dep/goeswith.md</code>)</td>
<td class="lang-gl">-</td>
<td class="lang-it">Yes (<code>dep/goeswith.md</code>)</td>
<td class="lang-pt">Yes (<code>dep/goeswith.md</code>)</td>
<td class="lang-ro">-</td>
<td class="lang-lij">-</td>
<td class="lang-oc">-</td>
<td class="lang-sc">-</td>
<td class="lang-scn">-</td>
<td class="lang-fro">-</td>
<td class="lang-frm">-</td>
<td class="lang-pro">-</td>
</tr>
<tr>
<td class="col-feat"><code>reparandum</code> &amp; spoken repairs</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>reparandum</code> for speech disfluencies</td>
<td class="lang-ca lang-sep">-</td>
<td class="lang-es"><code>reparandum</code></td>
<td class="lang-fr"><code>reparandum</code> + <code>conj:reform</code> + <code>discourse:filler</code></td>
<td class="lang-gl">-</td>
<td class="lang-it"><code>conj:reform</code> + <code>parataxis:restart</code> + <code>discourse:filler</code> (new in v2.19)</td>
<td class="lang-pt"><code>reparandum</code></td>
<td class="lang-ro">-</td>
<td class="lang-lij">-</td>
<td class="lang-oc">-</td>
<td class="lang-sc">-</td>
<td class="lang-scn">-</td>
<td class="lang-fro">-</td>
<td class="lang-frm">-</td>
<td class="lang-pro">-</td>
</tr>
<tr>
<td class="col-feat">Register / non-standard <code>Style</code> feature</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Language-specific extension</td>
<td class="lang-ca lang-sep">-</td>
<td class="lang-es">-</td>
<td class="lang-fr">-</td>
<td class="lang-gl">-</td>
<td class="lang-it">-</td>
<td class="lang-pt">-</td>
<td class="lang-ro">-</td>
<td class="lang-lij">Dedicated <code>feat/Style.md</code> (new in v2.19)</td>
<td class="lang-oc">-</td>
<td class="lang-sc">-</td>
<td class="lang-scn">-</td>
<td class="lang-fro">-</td>
<td class="lang-frm">-</td>
<td class="lang-pro">-</td>
</tr>
</tbody>
</table>
</div>
