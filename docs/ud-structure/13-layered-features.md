# 3.3. Layered features

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Documentation of tags, features and relations · [UD General Guideline ↗](https://universaldependencies.org/u/overview/feat-layers.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q09-layered-features">09. Layered features ([psor], [lex], [cxtx])</a></li></ul></div>


## 1. UD General Reference

> Layered features (`Feature[layer]=Value`, `u/overview/feat-layers.html`) allow a single token to carry two values of the same feature — most commonly possessor vs. possessee agreement (`Number[psor]`, `Gender[psor]`, `Person[psor]`) on possessive determiners/pronouns.

Official UD page: [https://universaldependencies.org/u/overview/feat-layers.html](https://universaldependencies.org/u/overview/feat-layers.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 4/14 curated varieties** · Silent in: `gl`, `it`, `pt`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Morphology › Pronouns, Determiners, Quantifiers (mention)` | — | — | 7 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Morphology › Pronouns, Determiners, Quantifiers (mention)`, `Syntax › Core Arguments, Oblique Arguments and Adjuncts (mention)` | — | [1 `feat/`](/languages/es/feat/) | 188 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Morphology › Pronouns, Determiners, Quantifiers (mention)` | — | [2 `feat/`](/languages/fr/feat/) | 242 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| - **Italian** | `it` | Tier 1 | — | — | — | 0 | [Docs](/languages/it/) |
| - **Portuguese** | `pt` | Tier 1 | — | — | — | 0 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Morphology › Pronouns, Determiners, Quantifiers (mention)`, `Morphology › Other Features (mention)` | — | — | 27 | [Docs](/languages/ro/) |
| - **Ligurian** | `lij` | Tier 2 | — | — | — | 0 | [Docs](/languages/lij/) |
| - **Occitan** | `oc` | Tier 2 | — | — | — | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| - **Sicilian** | `scn` | Tier 2 | — | — | — | 0 | [Docs](/languages/scn/) |
| - **Old French** | `fro` | Tier 3 | — | — | — | 0 | [Docs](/languages/fro/) |
| - **Middle French** | `frm` | Tier 3 | — | — | — | 0 | [Docs](/languages/frm/) |
| - **Old Occitan** | `pro` | Tier 3 | — | — | — | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/13-layered-features.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/13-layered-features.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (4 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 21 words</summary>

**Source: `index.md` — Morphology › Pronouns, Determiners, Quantifiers (relevant lines)** ([open full Catalan docs](/languages/ca/))

* There is one [layered feature](https://universaldependencies.org/u/overview/feat-layers.html), [Number[psor]]().

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 219 words</summary>

**Source: `feat/Number-psor.md`** ([open full Spanish docs](/languages/es/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Sing">Sing</a></td>
  <td><a href="#Plur">Plur</a></td>
</tr>
</table>

Possessive [pronouns](PRON) and [determiners](DET) may have two different numbers: that of the possessed object (in
agreement with the modified noun, inflectional feature) and that of the possessor (inherent, lexical feature). The
`Number[psor]` feature denotes the possessor's number.


****
<a name="Sing">`Sing`</a>: singular possessor

In Spanish, specific possessive determiners are used for singular possessors in the first and second person. The
third-person possessive, _su_, is common for singular and plural possessors.

****
Examples

* _Mi libro_ "My book"
* _Mis libros_ "My books"
* _Tu coche_ "Your (singular) car"
* _Su casa_ "His/Her house"


****
<a name="Plur">`Plur`</a>: plural possessor

Similarly, when the possessor is plural, other specific determiners are used in the first and second person.

****
Examples

* _Nuestro libro_ "Our book"
* _Nuestros libros_ "Our books"
* _Vuestro coche_ "Your (plural) car"
* _Su casa_ "Their house"

**Source: `index.md` — Morphology › Pronouns, Determiners, Quantifiers (relevant lines)** ([open full Spanish docs](/languages/es/))

* There is one [layered feature](https://universaldependencies.org/u/overview/feat-layers.html), [Number[psor]]().

**Source: `index.md` — Syntax › Core Arguments, Oblique Arguments and Adjuncts (relevant lines)** ([open full Spanish docs](/languages/es/))

1	Mi	mi	DET	_	Number=Sing|Number[psor]=Sing|Person=1|Poss=Yes|PronType=Prs	2	det	_	Gloss=my
1	Mi	mi	DET	_	Number=Sing|Number[psor]=Sing|Person=1|Poss=Yes|PronType=Prs	2	det	_	Gloss=my

**Dedicated `feat/` pages (1)**: [`Number:psor`](/languages/es/feat/Number-psor)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 252 words</summary>

**Source: `feat/Number-psor.md`** ([open full French docs](/languages/fr/))

Possessive [determiners](DET) may have two different numbers: that of the possessed object (in agreement with the modifying noun, inflectional feature) and that of the possessor (inherent, lexical feature). The `Number[psor]` feature denotes the possessor's number.

****
<a name="Sing">`Sing`</a>: singular possessor

****
Examples

* [fr] _<b>mon</b> ballon_ “my balloon” `Number[psor]=Sing|Number=Sing`
* [fr] _<b>mes</b> ballons_ “my balloons” `Number[psor]=Sing|Number=Plur`

****
<a name="Plur">`Plur`</a>: plural possessor

****
Examples

* [fr] _<b>notre</b> ballons_ “our balloon” `Number[psor]=Plur|Number=Sing`
* [fr] _<b>nos</b> ballons_ “our balloons” `Number[psor]=Plur|Number=Plur`

**Source: `feat/Person-psor.md`** ([open full French docs](/languages/fr/))

The `Number[psor]` feature denotes the possessor's number of possessive [determiners](DET).

****
<a name="1">`1`</a>: first person possessor

****
Examples

* [fr] _<b>mon</b> ballon_ “my balloon” `Person[psor]=1`
* [fr] _<b>mes</b> ballons_ “my balloons” `Person[psor]=1`

****
<a name="2">`2`</a>: second person possessor

****
Examples

* [fr] _<b>ton</b> ballon_ “your balloon” `Person[psor]=2`
* [fr] _<b>tes</b> ballons_ “your balloons” `Person[psor]=2`

****
<a name="3">`3`</a>: third person possessor

****
Examples

* [fr] _<b>son</b> ballon_ “her/his balloon” `Person[psor]=3`
* [fr] _<b>ses</b> ballons_ “her/his balloons” `Person[psor]=3`

**Source: `index.md` — Morphology › Pronouns, Determiners, Quantifiers (relevant lines)** ([open full French docs](/languages/fr/))

- [layered features](https://universaldependencies.org/u/overview/feat-layers.html) [Number[psor]]() and [Person[psor]]() are used on possessive personal determiners to indicate possessor related features.
 - `Number[cxtx]` and `Gender[cxtx]` when the corresponding feature is not morphologically marked but can be inferred from the context.
 - `Number[lex]` and `Gender[lex]` when the corresponding feature is lexical and not morphological , such as the [`Gender`](https://universaldependencies.org/languages/fr/feat/Gender) of nouns
 - `Tense[denom]`, which is used for denominative features (associated with `VerbForm=Part`).

**Dedicated `feat/` pages (2)**: [`Number:psor`](/languages/fr/feat/Number-psor), [`Person:psor`](/languages/fr/feat/Person-psor)

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 54 words</summary>

**Source: `index.md` — Morphology › Pronouns, Determiners, Quantifiers (relevant lines)** ([open full Romanian docs](/languages/ro/))

* There are two layered features, [Gender[psor]]() and [Number[psor]](). They appear with certain possessive

**Source: `index.md` — Morphology › Other Features (relevant lines)** ([open full Romanian docs](/languages/ro/))

* Besides the layered features listed above, there are several other language-specific features:

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/13-layered-features.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/13-layered-features.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat">Possessor layers (<code>[psor]</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>Number[psor]</code>, <code>Gender[psor]</code>, <code>Person[psor]</code></td>
<td class="lang-ca lang-sep"><code>Number[psor]</code></td>
<td class="lang-es"><code>Number[psor]</code> (<code>feat/Number-psor.md</code>)</td>
<td class="lang-fr"><code>Number[psor]</code>, <code>Person[psor]</code> (dedicated pages)</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Undocumented</td>
<td class="lang-pt">Undocumented</td>
<td class="lang-ro"><code>Number[psor]</code>, <code>Gender[psor]</code></td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Lexical vs. contextual layers (<code>[lex]</code>/<code>[cxtx]</code>/<code>[denom]</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Not part of universal UD layer set</td>
<td class="lang-ca lang-sep">Not used</td>
<td class="lang-es">Not used</td>
<td class="lang-fr"><code>Gender[lex]</code>, <code>Number[lex]</code>, <code>Gender[cxtx]</code>, <code>Number[cxtx]</code>, <code>Tense[denom]</code> (SUD-derived TBs since v2.17)</td>
<td class="lang-gl">Not used</td>
<td class="lang-it">Not used</td>
<td class="lang-pt">Not used</td>
<td class="lang-ro">Not used</td>
<td class="lang-lij">Not used</td>
<td class="lang-oc">Not used</td>
<td class="lang-sc">Not used</td>
<td class="lang-scn">Not used</td>
<td class="lang-fro">Not used</td>
<td class="lang-frm">Not used</td>
<td class="lang-pro">Not used</td>
</tr>
</tbody>
</table>
</div>
