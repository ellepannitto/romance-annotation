# `Reflex` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Reflex.html)

## UD General Definition

**`Reflex`** — *reflexive* ([UD General ↗](https://universaldependencies.org/u/feat/Reflex.html))

**Universal values:** `Yes`

> Boolean feature, typically of [pronouns](https://universaldependencies.org/u/pos/PRON.html) or
> [determiners](https://universaldependencies.org/u/pos/DET.html). It tells whether the word is reflexive,
> i.e. refers to the subject of its clause.
>
> While many tagsets would have "reflexive" as one of the various
> pronoun types, this feature is intentionally separate from
> `PronType`.
> When used with pronouns and determiners, it should be combined
> with `PronType=Prs`, regardless whether they really distinguish
> the `Person` feature (in some languages they do, in others they
> do not).
>
> Note that forms that are canonically reflexive sometimes have other functions in the
> language, too. The feature `Reflex=Yes` denotes the word type, not its actual function
> in context (which can be distinguished by dependency relation types). Hence the feature
> is not restricted to situations where the word is used truly reflexively.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/07-simple-clauses?id=q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a> <em>(2.2 Simple clauses)</em></li></ul></div>

**Documented in 3/14 curated varieties**: [`es`](/languages/es/feat/Reflex), [`fr`](/languages/fr/feat/Reflex), [`it`](/languages/it/feat/Reflex)

No dedicated `feat/Reflex.md` page in: `ca`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | reflexive | 111 | 0 | [`es/feat/Reflex`](/languages/es/feat/Reflex) |
| **French** | `fr` | Tier 1 | reflexive | 73 | 0 | [`fr/feat/Reflex`](/languages/fr/feat/Reflex) |
| **Italian** | `it` | Tier 1 | reflexive | 52 | 0 | [`it/feat/Reflex`](/languages/it/feat/Reflex) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Reflex.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Reflex.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 104 words</summary>

*Shortdef: reflexive* · [Open original page](/languages/es/feat/Reflex)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Yes">Yes</a></td>
</tr>
</table>

Reflexiveness is a lexical feature of some [pronouns](PRON) and [determiners](DET). It tells whether the word is reflexive,
i.e. refers to the subject of its clause.


**<a name="Yes">`Yes`</a>: it is reflexive**

In Spanish, reflexive pronouns are used when the subject of the verb is doing the action to itself. Reflexive pronouns in Spanish include: "me", "te", "se", "nos", "os", "se".

**Examples**

* _Yo <b>me</b> lavo._ "I wash myself."
* _Él <b>se</b> viste._ "He dresses himself."
* _Nosotros <b>nos</b> vemos en el espejo._ "We see ourselves in the mirror."

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 66 words</summary>

*Shortdef: reflexive* · [Open original page](/languages/fr/feat/Reflex)

In **UD_French-GSD** and **UD_French-Sequoia**, reflexive pronouns are marked with the feature `Reflex=Yes`.

**<a name="Yes">`Yes`</a>: it is reflexive**

Note that there is no `No` value. If the word is not reflexive, the
`Reflex` feature will just not be mentioned in the `FEAT`
column. (Which means that empty value has the `No` meaning.)

**Examples**

* _lui-même, elle-même, eux-mêmes, elles-mêmes, moi-même, nous-mêmes, soi-même_

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 45 words</summary>

*Shortdef: reflexive* · [Open original page](/languages/it/feat/Reflex)

Boolean feature of [pronouns](u-pos/PRON). It tells whether the word is reflexive,
i.e. refers to the subject of its clause.

**<a name="Yes">`Yes`</a>: it is reflexive**

Reflexive pronouns are a subset of clitic pronouns.

**Examples**

* reflexive personal pronouns: _se, si_;

</details>

</details>
