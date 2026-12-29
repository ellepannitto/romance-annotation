# `Degree` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Degree.html)

## UD General Definition

**`Degree`** — *degree* ([UD General ↗](https://universaldependencies.org/u/feat/Degree.html))

**Universal values:** `Abs`, `Aug`, `Cmp`, `Dim`, `Equ`, `Pos`, `Sup`

> Degree of comparison is typically an inflectional feature of some
> [adjectives](https://universaldependencies.org/u/pos/ADJ.html) and [adverbs](https://universaldependencies.org/u/pos/ADV.html). A different flavor of degree
> is diminutives and augmentatives, which often apply to [nouns](https://universaldependencies.org/u/pos/NOUN.html)
> but are not restricted to them.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/09-comparatives?id=q12-comparatives-and-degree">12. Comparative constructions (advcl:cmp &amp; Degree=Cmp|Sup|Abs)</a> <em>(2.4 Comparative constructions)</em></li></ul></div>

**Documented in 4/14 curated varieties**: [`es`](/languages/es/feat/Degree), [`it`](/languages/it/feat/Degree), [`pt`](/languages/pt/feat/Degree), [`lij`](/languages/lij/feat/Degree)

No dedicated `feat/Degree.md` page in: `ca`, `fr`, `gl`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | degree of comparison | 424 | 0 | [`es/feat/Degree`](/languages/es/feat/Degree) |
| **Italian** | `it` | Tier 1 | degree of comparison | 171 | 0 | [`it/feat/Degree`](/languages/it/feat/Degree) |
| **Portuguese** | `pt` | Tier 1 | degree | 326 | 0 | [`pt/feat/Degree`](/languages/pt/feat/Degree) |
| **Ligurian** | `lij` | Tier 2 | degree and evaluative modification | 247 | 0 | [`lij/feat/Degree`](/languages/lij/feat/Degree) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Degree.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Degree.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 413 words</summary>

*Shortdef: degree of comparison* · [Open original page](/languages/es/feat/Degree)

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


**<a name="Cmp">`Cmp`</a>: comparative**

Comparative degree in Spanish is used to compare two entities. The adverbs _más_ "more" and _menos_ "less" are tagged
with the degree value `Cmp`.

**Example:**

* _<b>Más</b> rápido que yo._ "More quickly than me."
* _<b>Menos</b> rápido que yo._ "Less quickly than me."


**<a name="Sup">`Sup`</a>: superlative**

Superlative degree in Spanish is used to express the highest or lowest degree of a quality within a set or group. The
adverbs _máximo_ "most" and _mínimo_ "least" are tagged with the degree value `Sup`.

**Example:**

* _Corre al máximo._ "Runs at the most."
* _Corre al mínimo._ "Runs at the least."


**<a name="Abs">`Abs`</a>: absolute superlative**

The absolutive degree expresses morphologically that the studied quality of
the given object is so strong that there is hardly any other object
exceeding it. The quality is not actually compared to any particular
set of objects.

**Example:**

* _guapo_ "handsome"; _<b>guapísimo</b>_ "<b>indescribably handsome</b>"

**<a name="Dim">`Dim`</a>: diminutive**

The diminutive degree in Spanish is used to express a lesser degree or a smaller version of something,
either physically or in intensity. It often conveys feelings of affection, tenderness, or endearment.
In nouns and adjectives this is commonly achieved by adding suffixes like _-ito, -ita, -illo, -illa._
Additional regional suffixes also used for creating diminutive forms are _-ico, -ica, -ín,_ and _-ino._
These suffixes can also be used in adverbs and verbs, especially in Latin American varieties and with various semantic implications.

**Example:**

* _casa_ "house"; <b>casita</b> "<b>little house</b>"
* _triste_ "sad"; <b>tristecito</b> "<b>slightly sad</b>"

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 162 words</summary>

*Shortdef: degree of comparison* · [Open original page](/languages/it/feat/Degree)

Degree of comparison is used as an inflectional feature of some
[adjectives](u-pos/ADJ) and [adverbs](u-pos/ADV).

**<a name="Cmp">`Cmp`</a>: comparative, second degree**

The quality of one object is compared to the same quality of another
object.

**Examples**

* _Luigi è migliore di me_ "Luigi is better than me"
* _Il prezzo è inferiore_ "The price is lower"

**<a name="Sup">`Sup`</a>: superlative, third degree**

The quality of one object is compared to the same quality of all other
objects within a set.

Italian does not seem to have single words for 'relative'
superlatives, such as [en] "youngest". One would say instead:

**Examples**

* _Luigi è il più giovane_ "Luigi is the most young"

**<a name="Abs">`Abs`</a>: absolute superlative**

The quality of the given object is so strong that there is hardly any other object
exceeding it. The quality is not actually compared to any particular
set of objects.

**Examples**

* _bellissimo_ "very beatiful", _massimo_ "maximum", _malissimo_ "very badly", _ottimo_ "optimum"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 315 words</summary>

*Shortdef: degree* · [Open original page](/languages/pt/feat/Degree)

For the purposes of annotation, we acknowledge three values: absolute superlative, augmentative and diminutive.

Besides Absolute Superlative for [adjectives](u-pos/ADJ) and [adverbs](u-pos/ADV), Portuguese can express diminutive and augmentative meanings by adding suffixes to words with the POS tags: [nouns](u-pos/NOUN), [proper nouns](u-pos/PROPN), [pronouns](u-pos/PRON), [adjectives](u-pos/ADJ), [adverbs](u-pos/ADV), and [verbs](u-pos/VERB) (non-finite forms).

**<a name="Abs">`Abs`</a>: absolute superlative**

In Portuguese, suffixes "íssimo(a)", "érrimo(a)", "ésimo(a)" added to the ADJ and ADV tags indicate that the quality of an object or an action is very strong in terms of size, intensity or excellence. This is called Absolute Superlative .

**Examples**

*  _ela é <b>poderosíssima</b> na empresa_
*  _o bebê é <b>lindésimo</b>_
*  _deram uma festa <b>chiquérrima</b>_
*  _correu <b>rapidíssimo</b>_


**<a name="Dim">`Dim`</a>: diminutive**

The suffixes mostly used for diminutives are "inho(a)", "zinho(a)". Others are "ito(a)", "ulo(a)", "culo(a)", "ote"', "im". These suffixes are used to construe meanings, not only of smallness of an object or quality, but also of intimacy or endearment. They can also construe pejorative meanings. 

**Examples**

*  _<b>Risquinho</b> na sobrancelha cresce depois?_ NOUN
*  _Conheça a história de <b>Joãozinho</b> e Maria._ PROPN
*  _Assobiava <b>baixinho</b>._  ADV
*  _Festa com café da manhã incluso, tudo <b>organizadinho</b> pela nossa equipe._ VERB (past participle)
*  _Aumentei o som e sai <b>dançandinho</b>._ VERB (gerund)
*  _Peça para a picanha vir bem passada se não vem bem <b>palidazinha</b>._ ADJ


**<a name="Aug">`Aug`</a>: augmentative**

This feature is used to express that something exceeds normal proportion in terms of size, intensity or excellence. The suffixes mostly used for augmentatives are "ão", "ona", "aço(a)".

**Examples**

*  _João comprou um <b>apartamentão</b>._ NOUN
*  _A casa da minha avó tinha um <b>varandão</b> imenso._ NOUN
*  _O filme foi <b>ignoradaço</b> pela turma._ VERB (past participle)
*  _Me lembro que foi <b>comentadaço</b> pela net afora._  VERB (past participle)
*  _Deu certo e foi <b>rapidaço</b>._ ADJ
*  _Tomo um banho <b>rapidão</b>._ ADV
*  _Uma doença rara, com um nome <b>complicadão</b>._ ADJ

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 237 words</summary>

*Shortdef: degree and evaluative modification* · [Open original page](/languages/lij/feat/Degree)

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

**<a name="Cmp">`Cmp`</a>: comparative**

`Cmp` is used with morphological comparatives of adjectives and adverbs.

Analytic comparisons with _ciù_ do not introduce `Degree=Cmp`: neither _ciù_ nor the positive adjective or adverb receives the feature.

**Examples**

* _bon_ “good”; _<b>megio</b>_ “better” (`ADJ`)
* _e seu condiçioin van delongo <b>megio</b>_ “his condition keeps getting better.” (`ADV`)

**<a name="Abs">`Abs`</a>: absolute superlative**

The absolute superlative is normally formed with the suffix _-iscimo_. It occurs chiefly with adjectives and adverbs; forms of _tantiscimo_ can also function as determiners or pronouns.

**Examples**

* _o l’é <b>belliscimo</b>_ “it is very beautiful” (`ADJ`)
* _<b>beniscimo</b>!_ “very well!” (`ADV`)
* _<b>tantiscime</b> oe_ “very many hours” (`DET`)

**<a name="Dim">`Dim`</a>: diminutive**

`Dim` marks diminutive nouns, including affective uses.

**Examples**

_Tambuetto_ receives `Degree=Dim` when it means “little drum”, but no `Degree` when it means “tambourine”. Analogously, _ommetto_ receives `Degree=Dim` when it means “little man”, but no `Degree` when it means “coat hanger”.

**<a name="Aug">`Aug`</a>: augmentative**

`Aug` marks augmentative nouns.

**Example**

* _e scignoe, e scignoriñe e e <b>scignoroñe</b>_ “the ladies, the young ladies, and the big ladies” (`NOUN`)

</details>

</details>
