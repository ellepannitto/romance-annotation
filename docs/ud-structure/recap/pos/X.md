# `X` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/X.html)

## UD General Definition

**`X`** — *other* ([UD General ↗](https://universaldependencies.org/u/pos/X.html))

> The tag `X` is used for words that for some reason cannot be assigned
> a real part-of-speech category. It should be used very restrictively.
> Cases include:
>
> - __Unintelligible material:__ For example, gibberish or words that cannot
> be fully transcribed.
>
> - __Word fragments:__ This includes truncated words (as in speech) as well as
> non-initial parts of a `goeswith` sequence.
> Depending on a language's tokenization practices, it may also apply to
> normally bound affixes that have been split off.
>
> - __Unanalyzed foreign words:__ Cases of code-switching where it is not possible 
> (or meaningful) to analyze the intervening language grammatically. 
> See the page on [Foreign Expressions and Code-Switching](/foreign.html).
> Note that this usage does not extend to ordinary loan words:
> e.g., in _he put on a large sombrero_, _sombrero_ is an ordinary `NOUN`.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a></li></ul></div>

**Documented in 3/14 curated varieties**: [`es`](/languages/es/pos/X), [`fr`](/languages/fr/pos/X), [`it`](/languages/it/pos/X)

No dedicated `pos/X.md` page in: `ca`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | other | 31 | 0 | [`es/pos/X`](/languages/es/pos/X) |
| **French** | `fr` | Tier 1 | other | 60 | 0 | [`fr/pos/X`](/languages/fr/pos/X) |
| **Italian** | `it` | Tier 1 | other | 118 | 0 | [`it/pos/X`](/languages/it/pos/X) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/X.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/X.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 25 words</summary>

*Shortdef: other* · [Open original page](/languages/es/pos/X)

**Definition**

The `X` tag is used for words that for some reason cannot be assigned a real part-of-speech category.

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 53 words</summary>

*Shortdef: other* · [Open original page](/languages/fr/pos/X)

**Definition**

The tag X is used for words that for some reason cannot be assigned a real part-of-speech category.

<b>Note:</b> Some acronyms and foreign words which could be assigned a real part-of-speech category have not yet been fixed and are still marked as `X`.


**Examples**

- _etc_

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 111 words</summary>

*Shortdef: other* · [Open original page](/languages/it/pos/X)

**Definition**

The tag `X` is used for words that for some reason cannot be assigned
a real part-of-speech category.

Note that the universal guidelines recommend the usage of `X` for cases of code-switching where it is not possible (or meaningful) to analyze the intervening language grammatically (and where the dependency relation _foreign_ is
typically used in the syntactic analysis). The PoS tag in Italian for such cases is SW (foreign noun) and is mapped into X in the conversion.

This usage does not extend to ordinary loan words where it is assigned a normal
part-of-speech. 


**Examples**

* <b>tout court</b>
* <b>res nullius</b>
* <b>pro capite</b>

</details>

</details>
