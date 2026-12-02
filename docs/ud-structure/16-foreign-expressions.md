# 3.6. Foreign expressions and code-switching

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Documentation of tags, features and relations · [UD General Guideline ↗](https://universaldependencies.org/foreign.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a></li></ul></div>


## 1. UD General Reference

> UD recommends tagging unassimilated multi-word foreign phrases as `X` with `Foreign=Yes` linked via `flat:foreign`, while embedded code-switched clauses with full internal syntax retain their native POS/relations and mark language switches (`Lang=...` in `MISC`).

Official UD page: [https://universaldependencies.org/foreign.html](https://universaldependencies.org/foreign.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 6/14 curated varieties** · Silent in: `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Syntax › Subordination (mention)` | — | — | 16 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Morphology › Tags (mention)` | — | [1 `feat/`](/languages/es/feat/), [1 `pos/`](/languages/es/pos/) | 156 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Syntax › Relations Overview (mention)` | — | [1 `dep/`](/languages/fr/dep/), [1 `pos/`](/languages/fr/pos/) | 145 | [Docs](/languages/fr/) |
| ✓ **Galician** | `gl` | Tier 1 | `Syntax (mention)` | — | — | 9 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | `Morphology › Tags (mention)`, `Syntax (mention)` | — | [1 `feat/`](/languages/it/feat/), [1 `dep/`](/languages/it/dep/), [1 `pos/`](/languages/it/pos/) | 360 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | `Morphology › Tags (mention)` | — | — | 17 | [Docs](/languages/pt/) |
| - **Romanian** | `ro` | Tier 1 | — | — | — | 0 | [Docs](/languages/ro/) |
| - **Ligurian** | `lij` | Tier 2 | — | — | — | 0 | [Docs](/languages/lij/) |
| - **Occitan** | `oc` | Tier 2 | — | — | — | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| - **Sicilian** | `scn` | Tier 2 | — | — | — | 0 | [Docs](/languages/scn/) |
| - **Old French** | `fro` | Tier 3 | — | — | — | 0 | [Docs](/languages/fro/) |
| - **Middle French** | `frm` | Tier 3 | — | — | — | 0 | [Docs](/languages/frm/) |
| - **Old Occitan** | `pro` | Tier 3 | — | — | — | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/16-foreign-expressions.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/16-foreign-expressions.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (6 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 28 words</summary>

**Source: `index.md` — Syntax › Subordination (relevant lines)** ([open full Catalan docs](/languages/ca/))

it corresponds to English “the one”; if it is indefinite _(un, una),_ it corresponds to “one”.

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 168 words</summary>

**Source: `feat/Foreign.md`** ([open full Spanish docs](/languages/es/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Yes">Yes</a></td>
</tr>
</table>


The Foreign feature marks tokens that are not native to the text's language. These can include borrowed words, code-switching, or entire phrases in another language. In the context of the Spanish Universal Dependencies treebank, the Foreign feature would be applied to words that are not part of the Spanish language but appear in the text.

****
<a name="Yes">`Yes`</a>: it is foreign

Boolean feature. Is this a foreign word?

****
Examples

* _Voy a hacer hiking este fin de semana._ "I'm going to go hiking this weekend."
**Source: `pos/X.md`** ([open full Spanish docs](/languages/es/))

****
Definition

The `X` tag is used for words that for some reason cannot be assigned a real part-of-speech category.
**Source: `index.md` — Morphology › Tags (relevant lines)** ([open full Spanish docs](/languages/es/))

* _estar_ “to be” for the progressive (_mis hijos están estudiando inglés_ “my children are studying English”)

**Dedicated `feat/` pages (1)**: [`Foreign`](/languages/es/feat/Foreign)

**Dedicated `pos/` pages (1)**: [`X`](/languages/es/pos/X)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 157 words</summary>

**Source: `dep/flat-foreign.md`** ([open full French docs](/languages/fr/))

We use `flat:foreign` to label sequences of foreign words.
These are given a linear analysis: the head is the first token in the foreign phrase.

It applies to quoted foreign text incorporated in a sentence/discourse
of the host language.

```sdparse
C'est le créateur de The Tenth \n He is the creator of The Tenth
flat:foreign(The, Tenth)
```
**Source: `pos/X.md`** ([open full French docs](/languages/fr/))

****
Definition

The tag X is used for words that for some reason cannot be assigned a real part-of-speech category.

<b>Note:</b> Some acronyms and foreign words which could be assigned a real part-of-speech category have not yet been fixed and are still marked as `X`.


****
Examples

- _etc_
**Source: `index.md` — Syntax › Relations Overview (relevant lines)** ([open full French docs](/languages/fr/))

| flat:foreign | 131 | 1075 |  | 3 | 113 | 6 | 136 |

**Dedicated `dep/` pages (1)**: [`flat:foreign`](/languages/fr/dep/flat-foreign)

**Dedicated `pos/` pages (1)**: [`X`](/languages/fr/pos/X)

</details>

<details>
<summary><strong>Galician (<code>gl</code>)</strong> — 19 words</summary>

**Source: `index.md` — Syntax (relevant lines)** ([open full Galician docs](/languages/gl/))

* [`flat:foreign`](https://universaldependencies.org/u/dep/flat.html) for foreign complex names with different structures.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 379 words</summary>

**Source: `feat/Foreign.md`** ([open full Italian docs](/languages/it/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Yes">Yes</a></td>
</tr>
</table>

Boolean feature. Is this a foreign word? Not a loan word and not a
foreign name but a genuinely foreign word appearing inside native
text, e.g. inside direct speech, titles of books etc. This feature
would apply either to the `u-pos/X` part of speech (unanalyzable token), or
to other parts of speech if we know and are willing to annotate the
class to which the word belongs in its original language.


****
<a name="Yes">`Yes`</a>: it is foreign

Example: 

* _Nel 1630 Ferdinando Secondo emise un vero proprio corpus legislativo chiamato <b>Statuta Valachorum</b>._
* _Capri, Procida, Ischia, Giglio, Eolie e Ponza <b>off limits</b> per i turisti con la macchina._
**Source: `dep/flat-foreign.md`** ([open full Italian docs](/languages/it/))

The `flat:foreign` relation is a specialization of `flat` used for foreign phrases, which cannot be given a compositional analysis.

Phrases are annotated in a flat, head-initial structure, in which all words in the phrase modify the first one using the <code>flat:foreign</code> label.

```sdparse
pro capite
flat:foreign(pro, capite)
```

```sdparse
vertical work station
flat:foreign(vertical, work)
flat:foreign(vertical, station)
```

```sdparse
c' est très facile
flat:foreign(c', est)
flat:foreign(c', très)
flat:foreign(c', facile)
```
**Source: `pos/X.md`** ([open full Italian docs](/languages/it/))

****
Definition

The tag `X` is used for words that for some reason cannot be assigned
a real part-of-speech category.

Note that the universal guidelines recommend the usage of `X` for cases of code-switching where it is not possible (or meaningful) to analyze the intervening language grammatically (and where the dependency relation _foreign_ is
typically used in the syntactic analysis). The PoS tag in Italian for such cases is SW (foreign noun) and is mapped into X in the conversion.

This usage does not extend to ordinary loan words where it is assigned a normal
part-of-speech. 


****
Examples

* <b>tout court</b>
* <b>res nullius</b>
* <b>pro capite</b>
**Source: `index.md` — Morphology › Tags (relevant lines)** ([open full Italian docs](/languages/it/))

* The use of [`PART`](https://universaldependencies.org/languages/it/pos/PART) is limited to possessive markers in English names: [en] ‘s. Examples: *Wendy 's*, *McDonald 's*.

**Source: `index.md` — Syntax (relevant lines)** ([open full Italian docs](/languages/it/))

* [`flat:foreign`](https://universaldependencies.org/languages/it/dep/flat-foreign) for non-first words in quoted foreign phrases

**Dedicated `feat/` pages (1)**: [`Foreign`](/languages/it/feat/Foreign)

**Dedicated `dep/` pages (1)**: [`flat:foreign`](/languages/it/dep/flat-foreign)

**Dedicated `pos/` pages (1)**: [`X`](/languages/it/pos/X)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 29 words</summary>

**Source: `index.md` — Morphology › Tags (relevant lines)** ([open full Portuguese docs](/languages/pt/))

* _estar_ “to be” for the progressive (_meus filhos estão estudando inglês_ “my children are studying English”)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/16-foreign-expressions.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/16-foreign-expressions.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat"><code>Foreign=Yes</code> feature page</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>Foreign=Yes</code> on foreign tokens</td>
<td class="lang-ca lang-sep">No <code>feat/Foreign.md</code></td>
<td class="lang-es">Yes (<code>feat/Foreign.md</code>)</td>
<td class="lang-fr">No <code>feat/Foreign.md</code></td>
<td class="lang-gl">No <code>feat/Foreign.md</code></td>
<td class="lang-it">Yes (<code>feat/Foreign.md</code>)</td>
<td class="lang-pt">No <code>feat/Foreign.md</code></td>
<td class="lang-ro">No <code>feat/Foreign.md</code></td>
<td class="lang-lij">No <code>feat/Foreign.md</code></td>
<td class="lang-oc">No <code>feat/Foreign.md</code></td>
<td class="lang-sc">No <code>feat/Foreign.md</code></td>
<td class="lang-scn">No <code>feat/Foreign.md</code></td>
<td class="lang-fro">No <code>feat/Foreign.md</code></td>
<td class="lang-frm">No <code>feat/Foreign.md</code></td>
<td class="lang-pro">No <code>feat/Foreign.md</code></td>
</tr>
<tr>
<td class="col-feat"><code>flat:foreign</code> relation documented</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>flat:foreign</code> for multi-word foreign phrases</td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es">Undocumented</td>
<td class="lang-fr">Yes (<code>dep/flat-foreign.md</code>)</td>
<td class="lang-gl">Mentioned (<code>TreeGal</code>/<code>PUD</code> only)</td>
<td class="lang-it">Yes (<code>dep/flat-foreign.md</code>)</td>
<td class="lang-pt">Undocumented</td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij">Under <code>dep/flat.md</code></td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Code-switching edge cases documented</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Keep native syntax + mark language switch</td>
<td class="lang-ca lang-sep">Not discussed</td>
<td class="lang-es"><code>iobj</code> allowed only in English code-switching</td>
<td class="lang-fr">Not discussed</td>
<td class="lang-gl">Not discussed</td>
<td class="lang-it"><code>PART</code> restricted to English possessive <code>&#x27;s</code></td>
<td class="lang-pt">Not discussed</td>
<td class="lang-ro">Not discussed</td>
<td class="lang-lij">Not discussed</td>
<td class="lang-oc">Not discussed</td>
<td class="lang-sc">Not discussed</td>
<td class="lang-scn">Not discussed</td>
<td class="lang-fro">Not discussed</td>
<td class="lang-frm">Not discussed</td>
<td class="lang-pro">Not discussed</td>
</tr>
</tbody>
</table>
</div>
