# `Foreign` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Foreign.html)

## UD General Definition

**`Foreign`** — *is this a foreign word?* ([UD General ↗](https://universaldependencies.org/u/feat/Foreign.html))

**Universal values:** `Yes`

> Boolean feature. Is this a foreign word? Not a loan word and not a
> foreign name but a genuinely foreign word appearing inside native
> text, e.g. inside direct speech, titles of books etc. This feature
> would apply either to the `u-pos/X` part of speech (unanalyzable token), or
> to other parts of speech if we know and are willing to annotate the
> class to which the word belongs in its original language.
>
> See discussion at [Foreign Expressions and Code-Switching](/foreign.html).
>
> **Historical Note:** This feature is new in UD version 2. It was used as a language-specific addition in several treebanks in version 1 but it was not considered boolean and three values were foreseen. Since the additional values were used extremely rarely, they are not part of the universal definition of this feature in UD v2.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`es`](/languages/es/feat/Foreign), [`it`](/languages/it/feat/Foreign)

No dedicated `feat/Foreign.md` page in: `ca`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | foreign word | 108 | 0 | [`es/feat/Foreign`](/languages/es/feat/Foreign) |
| **Italian** | `it` | Tier 1 | is this a foreign word? | 130 | 0 | [`it/feat/Foreign`](/languages/it/feat/Foreign) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Foreign.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Foreign.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 102 words</summary>

*Shortdef: foreign word* · [Open original page](/languages/es/feat/Foreign)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Yes">Yes</a></td>
</tr>
</table>


The Foreign feature marks tokens that are not native to the text's language. These can include borrowed words, code-switching, or entire phrases in another language. In the context of the Spanish Universal Dependencies treebank, the Foreign feature would be applied to words that are not part of the Spanish language but appear in the text.

**<a name="Yes">`Yes`</a>: it is foreign**

Boolean feature. Is this a foreign word?

**Examples**

* _Voy a hacer hiking este fin de semana._ "I'm going to go hiking this weekend."

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 128 words</summary>

*Shortdef: is this a foreign word?* · [Open original page](/languages/it/feat/Foreign)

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


**<a name="Yes">`Yes`</a>: it is foreign**

Example: 

* _Nel 1630 Ferdinando Secondo emise un vero proprio corpus legislativo chiamato <b>Statuta Valachorum</b>._
* _Capri, Procida, Ischia, Giglio, Eolie e Ponza <b>off limits</b> per i turisti con la macchina._

</details>

</details>
