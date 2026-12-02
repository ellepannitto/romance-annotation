# `Style` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Style.html)

## UD General Definition

**`Style`** — *style or sublanguage to which this word form belongs* ([UD General ↗](https://universaldependencies.org/u/feat/Style.html))

**Universal values:** `Arch`, `Coll`, `Expr`, `Form`, `Rare`, `Slng`, `Vrnc`, `Vulg`

> This may be a lexical feature (some words-lemmas are archaic, some are colloquial) or a morphological feature
> (inflectional patterns may systematically change between dialects or styles).
> English pronouns offer a useful case study: _<b>thou</b>_ is archaic;
> _<b>whom</b>_ is often somewhat formal; _<b>ya</b>_ is colloquial, used in a casual/familiar way (_See <b>ya</b>!_);
> _<b>y'all</b>_ is vernacular (especially associated with certain regions);
> and <b>wtf</b> is arguably an expressive variant of the pronoun _what_ in contexts where a nominal is required
> (_<b>Wtf</b> are you doing?!_).
>
> Besides real morphology, the choices that make a particular word form
> belong to a different style may also be orthographic.
>
> This feature could be used in many languages but only a few choose to actually annotate it.
> Seen in Bulgarian, Czech, Danish, English, Finnish and Hungarian.

**Documented in 1/14 curated varieties**: [`lij`](/languages/lij/feat/Style)

No dedicated `feat/Style.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `pt`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Ligurian** | `lij` | Tier 2 | style | 205 | 0 | [`lij/feat/Style`](/languages/lij/feat/Style) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Style.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Style.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 196 words</summary>

*Shortdef: style* · [Open original page](/languages/lij/feat/Style)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Expr">Expr</a></td>
  <td><a href="#Vrnc">Vrnc</a></td>
</tr>
</table>

`Style` marks expressive spellings and vernacular forms.

**<a name="Expr">`Expr`</a>: expressive**

`Style=Expr` marks unconventional spellings used to represent pronunciation for expressive effect. These include reductions associated with rapid, casual or slurred speech, such as the indefinite articles _’n_ (for _un_) and _’na_ (for _unna_) and the preposition _p’_ (for _pe_). The corresponding unmarked form is recorded in `CorrectForm` in the `MISC` column. These spellings are not marked `Typo=Yes`.

Ordinary elisions used across written registers do not receive `Style=Expr`. These include _d’_ (for _de_ or _da_), _ch’_ (for _che_), _quand’_ (for _quande_) and _dond’_ (for _donde_).

**Examples**

* _arriva <b>’n</b> mæ amigo_ “a friend of mine is coming” (`CorrectForm=un`)
* _te diggo <b>’na</b> cösa_ “let me tell you one thing” (`CorrectForm=unna`)

**<a name="Vrnc">`Vrnc`</a>: vernacular**

`Style=Vrnc` marks local or vernacular forms that differ from the reference koinè based on urban Genoese. The corresponding reference form is recorded in the project-specific `CommonForm` attribute in the `MISC` column, rather than in `CorrectForm`. Note that vernacular variation alone does not trigger `Typo=Yes`.

**Examples**

* _eiva_ “had” (`Style=Vrnc`, `CommonForm=aiva`)
* _lasciao_ “left” (`Style=Vrnc`, `CommonForm=lasciou`)

</details>

</details>
