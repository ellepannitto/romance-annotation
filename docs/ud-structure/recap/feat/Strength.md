# `Strength` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/index.html)

## UD General Definition

> *Language-specific feat page — **`Strength`** is not part of the universal UD inventory (see [UD General `feat` index ↗](https://universaldependencies.org/u/feat/index.html)).*

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q03-clitic-features">03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)</a></li></ul></div>

**Documented in 1/14 curated varieties**: [`ro`](/languages/ro/feat/Strength)

No dedicated `feat/Strength.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Romanian** | `ro` | Tier 1 | strong or weak form of pronoun | 133 | 0 | [`ro/feat/Strength`](/languages/ro/feat/Strength) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Strength.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Strength.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Romanian (<code>ro</code>)</strong> — 129 words</summary>

*Shortdef: strong or weak form of pronoun* · [Open original page](/languages/ro/feat/Strength)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Strong">Strong</a></td>
  <td><a href="#Weak">Weak</a></td>
</tr>
</table>

Personal [pronouns](u-pos/PRON) in Romanian have long, stressed forms, and short, clitic forms. The long
forms are also called strong and the clitics are called weak.

Note that in Slavic languages, the same phenomenon is annotated using another language-specific
feature, [Variant](cs-feat/Variant) (`Variant=Short` denotes the weak, clitic form).

**<a name="Strong">`Strong`</a>: strong, stressed, independent form of personal pronoun**

**Examples**

* _<b>mine</b>_ “me”, _<b>tine</b>_ “you”, _<b>el, lui</b>_ “him”, _<b>ea</b>_ “her”, _<b>noi</b>_ “us”, _<b>voi</b>_ “you”, _<b>ei, ele, lor</b>_ “them”, _<b>sine</b>_ “oneself”

**<a name="Weak">`Weak`</a>: weak, unstressed, clitic form of personal pronoun**

**Examples**

* _<b>mă</b>_ “me”, _<b>te</b>_ “you”, _<b>-l</b>_ “him”, _<b>o</b>_ “her”, _<b>ne</b>_ “us”, _<b>vă</b>_ “you”, _<b>-i, le</b>_ “them”, _<b>să, s-</b>_ “oneself”

</details>

</details>
