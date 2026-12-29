# 2.4. Comparative constructions

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Annotation guidelines · [UD General Guideline ↗](https://universaldependencies.org/u/overview/comparatives.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:<ul><li><a href="#/ud-structure/09-comparatives?id=q12-comparatives-and-degree">12. Comparative constructions (advcl:cmp &amp; Degree=Cmp|Sup|Abs)</a> <em>(embedded below in §5)</em></li></ul></div>


## 1. UD General Reference

> UD has a dedicated guideline (`u/overview/comparatives.html`) analyzing comparative standards as `advcl` (or `obl`) dependents of the comparative adjective/adverb, with comparative markers (*than* / *que* / *che* / *di* / *decât*) attached via `mark` or `case`, and morphological degree marked via `Degree=Cmp|Sup|Abs`.

Official UD page: [https://universaldependencies.org/u/overview/comparatives.html](https://universaldependencies.org/u/overview/comparatives.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 6/14 curated varieties** · Silent in: `gl`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Morphology › Degree and Polarity (mention)` | — | — | 29 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Morphology › Degree and Polarity (mention)` | — | [1 `feat/`](/languages/es/feat/) | 453 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | — | [`specific-syntax.md`](/languages/fr/specific-syntax) | — | 310 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | `Morphology › Features (mention)` | — | [1 `dep/`](/languages/it/dep/), [1 `feat/`](/languages/it/feat/) | 227 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | — | — | [1 `feat/`](/languages/pt/feat/) | 326 | [Docs](/languages/pt/) |
| - **Romanian** | `ro` | Tier 1 | — | — | — | 0 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | — | — | [1 `feat/`](/languages/lij/feat/) | 247 | [Docs](/languages/lij/) |
| - **Occitan** | `oc` | Tier 2 | — | — | — | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| - **Sicilian** | `scn` | Tier 2 | — | — | — | 0 | [Docs](/languages/scn/) |
| - **Old French** | `fro` | Tier 3 | — | — | — | 0 | [Docs](/languages/fro/) |
| - **Middle French** | `frm` | Tier 3 | — | — | — | 0 | [Docs](/languages/frm/) |
| - **Old Occitan** | `pro` | Tier 3 | — | — | — | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/09-comparatives.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/09-comparatives.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (6 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 43 words</summary>

**Source: `index.md` — Morphology › Degree and Polarity (relevant lines)** ([open full Catalan docs](/languages/ca/))

The absolute superlative is marked morphologically on adjectives.
  Otherwise, the comparative and superlative of most adjectives is formed periphrastically,
  and `Degree=Cmp` is only used with a few irregular forms.

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 467 words</summary>

**Source: `feat/Degree.md`** ([open full Spanish docs](/languages/es/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Abs">Abs</a></td>
  <td><a href="#Cmp">Cmp</a></td>
  <td><a href="#Dim">Dim</a></td>
  <td><a href="#Sup">Sup</a></td>
</tr>
</table>

Degree of comparison is an inflectional feature of some adverbs in Spanish.

In Spanish, comparative and superlative degrees are often constructed syntactically rather than through inflection. The comparative is typically formed by placing "más" (more) or "menos" (less) before the adjective or adverb, and "que" (than) after it. The superlative, on the other hand, is formed by placing "el/la/los/las más" (the most) or "el/la/los/las menos" (the least) before the adjective or adverb. However, the Universal Dependencies scheme does not tag these constructions.

Instead, only four specific adverbs — "más", "menos", "máximo", and "mínimo" — receive the Degree feature in the UD scheme. These are standalone adverbs that can express degree without additional context, hence their categorization. In this case the UD scheme prioritizes tagging words that inherently carry comparative or superlative meaning, rather than syntactic constructions that create these meanings.


****
<a name="Cmp">`Cmp`</a>: comparative

Comparative degree in Spanish is used to compare two entities. The adverbs _más_ "more" and _menos_ "less" are tagged
with the degree value `Cmp`.

****
Example:

* _<b>Más</b> rápido que yo._ "More quickly than me."
* _<b>Menos</b> rápido que yo._ "Less quickly than me."


****
<a name="Sup">`Sup`</a>: superlative

Superlative degree in Spanish is used to express the highest or lowest degree of a quality within a set or group. The
adverbs _máximo_ "most" and _mínimo_ "least" are tagged with the degree value `Sup`.

****
Example:

* _Corre al máximo._ "Runs at the most."
* _Corre al mínimo._ "Runs at the least."


****
<a name="Abs">`Abs`</a>: absolute superlative

The absolutive degree expresses morphologically that the studied quality of
the given object is so strong that there is hardly any other object
exceeding it. The quality is not actually compared to any particular
set of objects.

****
Example:

* _guapo_ "handsome"; _<b>guapísimo</b>_ "<b>indescribably handsome</b>"

****
<a name="Dim">`Dim`</a>: diminutive

The diminutive degree in Spanish is used to express a lesser degree or a smaller version of something,
either physically or in intensity. It often conveys feelings of affection, tenderness, or endearment.
In nouns and adjectives this is commonly achieved by adding suffixes like _-ito, -ita, -illo, -illa._
Additional regional suffixes also used for creating diminutive forms are _-ico, -ica, -ín,_ and _-ino._
These suffixes can also be used in adverbs and verbs, especially in Latin American varieties and with various semantic implications.

****
Example:

* _casa_ "house"; <b>casita</b> "<b>little house</b>"
* _triste_ "sad"; <b>tristecito</b> "<b>slightly sad</b>"


**Source: `index.md` — Morphology › Degree and Polarity (relevant lines)** ([open full Spanish docs](/languages/es/))

The absolute superlative is marked morphologically on adjectives.
  Otherwise, the comparative and superlative of most adjectives is formed periphrastically,
  and `Degree=Cmp` is only used with a few irregular forms.

**Dedicated `feat/` pages (1)**: [`Degree`](/languages/es/feat/Degree)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 313 words</summary>

**Source: `specific-syntax.md` (matched section)** ([open full French docs](/languages/fr/))

****
Superlatives

Superlative constructions, _le/la/les plus ADJ_, are annotated as follows:
The head of the construction is the noun. It governs the adjective with the usual `fr-dep/amod` link and the determiner with a `fr-dep/det` link. The _plus_ is annotated with an `fr-dep/advmod` and is a dependant of the adjective.
The noun modifier introduced by the preposition _de_ is attached to the noun even though the noun modifier seems more attached to the superlative: _la plus haute tour du château_ can easily become _la tour la plus haute du château_.

```sdparse
Dans ce rayon se trouvent les plus beaux livres de la bibliothèque . \n On this shelf one can find the most beautiful books in the whole library.
det(livres,les)
amod(livres,beaux)
advmod(beaux,plus)
nmod(livres,bibliothèque)
case(bibliothèque,de)
```

When the superlative is post-posed, the determiner is a dependant of the adjective:

```sdparse
Il aime manger dans les restaurants les plus réputés. \n He likes to eat in the most renowned restaurants.
det(restaurants-6,les-5)
amod(restaurants-6,réputés.-9)
advmod(réputés.-9,plus-8)
det(réputés.-9,les-7)
```

When the superlative is in a `fr-dep/cop` relation (and the noun is not present in the superlative construction), the head of the superlative construction is the adjective:

```sdparse
Ces produits sont les plus vendus. \n These products are best-sellers
det(vendus.,les)
cop(vendus.,sont)
nsubj(vendus.,produits)
```

****
Comparatives

In comparative constructions, the adjective is the head. It governs the comparative adverb (_plus_, _moins_, _aussi_ etc.) with an `fr-dep/advmod` link. The comparison element introduced by _que_ is analyzed with [fr-dep/advcl] and is a dependent of the adjective. _que_ is analyzed with `fr-dep/mark`.
N.B.: Here is the [universal page](https://universaldependencies.org/u/overview/comparatives.html) for the analysis of comparatives

```sdparse
Mathilde est plus gentille que tu ne le penses. \n Mathilde is kinder than you think.
nsubj(gentille,Mathilde)
cop(gentille,est)
advmod(gentille,plus)
advcl(gentille,penses.)
mark(penses.,que)
```

```sdparse
Patrick est aussi courageux que Pierre . \n Patrick is as brave as Pierre.
nsubj(courageux-4,Patrick-1)
cop(courageux-4,est-2)
advmod(courageux-4,aussi-3)
advcl(courageux-4,Pierre-6)
mark(Pierre-6,que-5)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 238 words</summary>

**Source: `dep/advcl-cmp.md`** ([open full Italian docs](/languages/it/))

Comparative clause

```sdparse
che è occulto come in erba l' angue .
advcl:cmp(occulto, angue)
```
**Source: `feat/Degree.md`** ([open full Italian docs](/languages/it/))

Degree of comparison is used as an inflectional feature of some
[adjectives](u-pos/ADJ) and [adverbs](u-pos/ADV).

****
<a name="Cmp">`Cmp`</a>: comparative, second degree

The quality of one object is compared to the same quality of another
object.

****
Examples

* _Luigi è migliore di me_ "Luigi is better than me"
* _Il prezzo è inferiore_ "The price is lower"

****
<a name="Sup">`Sup`</a>: superlative, third degree

The quality of one object is compared to the same quality of all other
objects within a set.

Italian does not seem to have single words for 'relative'
superlatives, such as [en] "youngest". One would say instead:

****
Examples

* _Luigi è il più giovane_ "Luigi is the most young"

****
<a name="Abs">`Abs`</a>: absolute superlative

The quality of the given object is so strong that there is hardly any other object
exceeding it. The quality is not actually compared to any particular
set of objects.

****
Examples

* _bellissimo_ "very beatiful", _massimo_ "maximum", _malissimo_ "very badly", _ottimo_ "optimum"

**Source: `index.md` — Morphology › Features (relevant lines)** ([open full Italian docs](/languages/it/))

* Adjectives agree with nouns (in both attributive and predicate position) with respect to the features [`Gender`](https://universaldependencies.org/it/feat/Gender) and [`Number`](https://universaldependencies.org/it/feat/Number). In addition, many adjectives inflect for [`Degree`](https://universaldependencies.org/it/feat/Degree) (comparative and superlative).

**Dedicated `dep/` pages (1)**: [`advcl:cmp`](/languages/it/dep/advcl-cmp)

**Dedicated `feat/` pages (1)**: [`Degree`](/languages/it/feat/Degree)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 326 words</summary>

**Source: `feat/Degree.md`** ([open full Portuguese docs](/languages/pt/))

For the purposes of annotation, we acknowledge three values: absolute superlative, augmentative and diminutive.

Besides Absolute Superlative for [adjectives](u-pos/ADJ) and [adverbs](u-pos/ADV), Portuguese can express diminutive and augmentative meanings by adding suffixes to words with the POS tags: [nouns](u-pos/NOUN), [proper nouns](u-pos/PROPN), [pronouns](u-pos/PRON), [adjectives](u-pos/ADJ), [adverbs](u-pos/ADV), and [verbs](u-pos/VERB) (non-finite forms).

****
<a name="Abs">`Abs`</a>: absolute superlative

In Portuguese, suffixes "íssimo(a)", "érrimo(a)", "ésimo(a)" added to the ADJ and ADV tags indicate that the quality of an object or an action is very strong in terms of size, intensity or excellence. This is called Absolute Superlative .

****
Examples

*  _ela é <b>poderosíssima</b> na empresa_
*  _o bebê é <b>lindésimo</b>_
*  _deram uma festa <b>chiquérrima</b>_
*  _correu <b>rapidíssimo</b>_


****
<a name="Dim">`Dim`</a>: diminutive

The suffixes mostly used for diminutives are "inho(a)", "zinho(a)". Others are "ito(a)", "ulo(a)", "culo(a)", "ote"', "im". These suffixes are used to construe meanings, not only of smallness of an object or quality, but also of intimacy or endearment. They can also construe pejorative meanings. 

****
Examples

*  _<b>Risquinho</b> na sobrancelha cresce depois?_ NOUN
*  _Conheça a história de <b>Joãozinho</b> e Maria._ PROPN
*  _Assobiava <b>baixinho</b>._  ADV
*  _Festa com café da manhã incluso, tudo <b>organizadinho</b> pela nossa equipe._ VERB (past participle)
*  _Aumentei o som e sai <b>dançandinho</b>._ VERB (gerund)
*  _Peça para a picanha vir bem passada se não vem bem <b>palidazinha</b>._ ADJ


****
<a name="Aug">`Aug`</a>: augmentative

This feature is used to express that something exceeds normal proportion in terms of size, intensity or excellence. The suffixes mostly used for augmentatives are "ão", "ona", "aço(a)".

****
Examples

*  _João comprou um <b>apartamentão</b>._ NOUN
*  _A casa da minha avó tinha um <b>varandão</b> imenso._ NOUN
*  _O filme foi <b>ignoradaço</b> pela turma._ VERB (past participle)
*  _Me lembro que foi <b>comentadaço</b> pela net afora._  VERB (past participle)
*  _Deu certo e foi <b>rapidaço</b>._ ADJ
*  _Tomo um banho <b>rapidão</b>._ ADV
*  _Uma doença rara, com um nome <b>complicadão</b>._ ADJ

**Dedicated `feat/` pages (1)**: [`Degree`](/languages/pt/feat/Degree)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 247 words</summary>

**Source: `feat/Degree.md`** ([open full Ligurian docs](/languages/lij/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Abs">Abs</a></td>
  <td><a href="#Aug">Aug</a></td>
  <td><a href="#Cmp">Cmp</a></td>
  <td><a href="#Dim">Dim</a></td>
</tr>
</table>

`Degree` marks forms that morphologically express comparative, absolute superlative, diminutive, or augmentative meaning. `Degree=Pos` is not used: positive forms are unmarked.

Lexicalised derivatives are not marked for `Degree` when their meaning is no longer diminutive or augmentative.

****
<a name="Cmp">`Cmp`</a>: comparative

`Cmp` is used with morphological comparatives of adjectives and adverbs.

Analytic comparisons with _ciù_ do not introduce `Degree=Cmp`: neither _ciù_ nor the positive adjective or adverb receives the feature.

****
Examples

* _bon_ “good”; _<b>megio</b>_ “better” (`ADJ`)
* _e seu condiçioin van delongo <b>megio</b>_ “his condition keeps getting better.” (`ADV`)

****
<a name="Abs">`Abs`</a>: absolute superlative

The absolute superlative is normally formed with the suffix _-iscimo_. It occurs chiefly with adjectives and adverbs; forms of _tantiscimo_ can also function as determiners or pronouns.

****
Examples

* _o l’é <b>belliscimo</b>_ “it is very beautiful” (`ADJ`)
* _<b>beniscimo</b>!_ “very well!” (`ADV`)
* _<b>tantiscime</b> oe_ “very many hours” (`DET`)

****
<a name="Dim">`Dim`</a>: diminutive

`Dim` marks diminutive nouns, including affective uses.

****
Examples

_Tambuetto_ receives `Degree=Dim` when it means “little drum”, but no `Degree` when it means “tambourine”. Analogously, _ommetto_ receives `Degree=Dim` when it means “little man”, but no `Degree` when it means “coat hanger”.

****
<a name="Aug">`Aug`</a>: augmentative

`Aug` marks augmentative nouns.

****
Example

* _e scignoe, e scignoriñe e e <b>scignoroñe</b>_ “the ladies, the young ladies, and the big ladies” (`NOUN`)
**Dedicated `feat/` pages (1)**: [`Degree`](/languages/lij/feat/Degree)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/09-comparatives.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/09-comparatives.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat">Syntactic trees for comparative clauses</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Standard as <code>advcl</code> / <code>obl</code> under comparative adj/adv</td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es">Undocumented</td>
<td class="lang-fr">Detailed in <code>specific-syntax.md</code> (<code>advcl</code>/<code>obl</code>, links UD general)</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Dedicated <code>dep/advcl-cmp.md</code> (<code>advcl:cmp</code> subtype)</td>
<td class="lang-pt">Undocumented</td>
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
<td class="col-feat">Morphological <code>Degree</code> feature</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>Degree=Pos|Cmp|Sup|Abs</code></td>
<td class="lang-ca lang-sep"><code>Pos</code>, <code>Cmp</code>, <code>Abs</code> (in <code>index.md</code>)</td>
<td class="lang-es"><code>feat/Degree.md</code> (<code>Cmp</code>, <code>Abs</code>)</td>
<td class="lang-fr">Undocumented</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it"><code>feat/Degree.md</code> (<code>Abs</code>, <code>Cmp</code>)</td>
<td class="lang-pt"><code>feat/Degree.md</code></td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij"><code>feat/Degree.md</code> (new in v2.19)</td>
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

<details id="q12-comparatives-and-degree" class="ud-texts-box grew-query-box">
<summary><strong>12. Comparative constructions (<code>advcl:cmp</code> &amp; <code>Degree=Cmp|Sup|Abs</code>)</strong> — 4 patterns · 775 matches in 1/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q12-comparatives-and-degree.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q12-comparatives-and-degree.csv)

Verifies syntactic `advcl:cmp` usage (documented only in Italian) alongside morphological `Degree=Cmp`, `Degree=Abs`, and `Degree=Sup` across all 51 treebanks.

### Grew Queries

#### 1. `advcl:cmp`

```text
pattern { X -[advcl:cmp]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Badvcl%3Acmp%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `Degree=Cmp`

```text
pattern { X [Degree=Cmp] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BDegree%3DCmp%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `Degree=Abs`

```text
pattern { X [Degree=Abs] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BDegree%3DAbs%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `Degree=Sup`

```text
pattern { X [Degree=Sup] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BDegree%3DSup%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `advcl:cmp` | `Degree=Cmp` | `Degree=Abs` | `Degree=Sup` | Top `X.upos` (`advcl:cmp`) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | 0 | **2,556** | 0 | 0 | — |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | 0 | **5,029** | **99** | **259** | — |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | 0 | 0 | 0 | 0 | — |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | 0 | **35** | 0 | **5** | — |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **775** | **1,019** | **417** | **38** | `VERB` (505), `ADJ` (95), `ADV` (95), `DET` (38), `NOUN` (25) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | 0 | 0 | **130** | 0 | — |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | 0 | **67** | 0 | **43** | — |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | 0 | **6** | **2** | 0 | — |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | 0 | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | 0 | 0 | 0 | 0 | — |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | 0 | **5** | **1** | 0 | — |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | 0 | 0 | 0 | 0 | — |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | 0 | 0 | 0 | 0 | — |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | 0 | 0 | 0 | 0 | — |
| **Total (51 treebanks)** | **51** | **6,696,323** | **775** | **8,717** | **649** | **345** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q12-comparatives-and-degree.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q12-comparatives-and-degree.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>advcl:cmp</code></th>
<th class="lang-ud"><code>Degree=Cmp</code></th>
<th class="lang-ud"><code>Degree=Abs</code></th>
<th class="lang-ud"><code>Degree=Sup</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>advcl:cmp</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>2,556</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>35</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>5</strong></td>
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
<td class="lang-it">0</td>
<td class="lang-it"><strong>356</strong></td>
<td class="lang-it"><strong>106</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>269</strong></td>
<td class="lang-it"><strong>101</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>775</strong></td>
<td class="lang-it"><strong>268</strong></td>
<td class="lang-it"><strong>31</strong></td>
<td class="lang-it"><strong>16</strong></td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (505), <code>ADJ</code> (95), <code>ADV</code> (95), <code>DET</code> (38)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it"><strong>21</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>11</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>12</strong></td>
<td class="lang-it"><strong>13</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>96</strong></td>
<td class="lang-it"><strong>5</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>4</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>84</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>14</strong></td>
<td class="lang-it"><strong>22</strong></td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>9</strong></td>
<td class="lang-it"><strong>25</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>6</strong></td>
<td class="lang-lij"><strong>2</strong></td>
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
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>6</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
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
<td class="lang-pt"><strong>124</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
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
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>30</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>28</strong></td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>37</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>15</strong></td>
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
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>5</strong></td>
<td class="lang-scn"><strong>1</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>2,783</strong></td>
<td class="lang-es"><strong>52</strong></td>
<td class="lang-es"><strong>174</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>2,059</strong></td>
<td class="lang-es"><strong>43</strong></td>
<td class="lang-es"><strong>79</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>145</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es"><strong>5</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>42</strong></td>
<td class="lang-es"><strong>3</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (1 examples)</summary>

- **`it-Old`** (`OldItalian_Dante_Inferno-1009`): E io li aggiunsi : « E morte di tua schiatta » ; per ch' elli , accumulando duol con duolo , se ne **gio** come **persona** trista e matta .

</details>

</details>
