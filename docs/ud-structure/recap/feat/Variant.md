# `Variant` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/index.html)

## UD General Definition

> *Language-specific feat page — **`Variant`** is not part of the universal UD inventory (see [UD General `feat` index ↗](https://universaldependencies.org/u/feat/index.html)).*

**Documented in 1/14 curated varieties**: [`ro`](/languages/ro/feat/Variant)

No dedicated `feat/Variant.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Romanian** | `ro` | Tier 1 | non-standard morphological form | 158 | 0 | [`ro/feat/Variant`](/languages/ro/feat/Variant) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Variant.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Variant.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Romanian (<code>ro</code>)</strong> — 151 words</summary>

*Shortdef: non-standard morphological form* · [Open original page](/languages/ro/feat/Variant)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Long">Long</a></td>
  <td><a href="#Short">Short</a></td>
</tr>
</table>

**<a name="Long">`Long`</a>: long form**

`Variant=Long` distinguishes long forms of infinitives and negative imperatives in nonstandard Romanian.

**Examples**

* _nu vă <b>teamereți</b> de ceia ce omoară trupul_ “do not fear those that kill the body” (old long form)
* _nu vă temeți de cei ce omoară trupul_ “do not fear those that kill the body” (newer form)

**<a name="Short">`Short`</a>: short form**

Clitics are often written in a contracted form, with some characters omitted, and attached via
a hyphen to a neighboring word. Such form is annotated as `Variant=Short`. Note that this is not
the same as [`Strength`](https://universaldependencies.org/languages/ro/feat/Strength)`=Weak`, although the two features interact.

**Examples**

* _sine_ “oneself” `Case=Acc|Strength=Strong` (strong form of the reflexive pronoun)
* _se_ “oneself” `Case=Acc|Strength=Weak` (weak but full form of the reflexive pronoun)
* _<b>s-, -se, se-</b>_ “oneself” `Case=Acc|Strength=Weak|Variant=Short`

</details>

</details>
