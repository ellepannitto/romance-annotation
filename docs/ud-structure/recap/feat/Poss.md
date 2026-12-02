# `Poss` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Poss.html)

## UD General Definition

**`Poss`** — *possessive* ([UD General ↗](https://universaldependencies.org/u/feat/Poss.html))

**Universal values:** `Yes`

> Boolean feature of pronouns, determiners or adjectives.  It tells
> whether the word is possessive.
>
> While many tagsets would have "possessive" as one of the various
> pronoun types, this feature is intentionally separate from
> `PronType`, as it is orthogonal to pronominal types. Several of the
> pronominal types can be optionally possessive, and adjectives can too.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`es`](/languages/es/feat/Poss), [`it`](/languages/it/feat/Poss)

No dedicated `feat/Poss.md` page in: `ca`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | possessive | 104 | 0 | [`es/feat/Poss`](/languages/es/feat/Poss) |
| **Italian** | `it` | Tier 1 | possessive | 67 | 0 | [`it/feat/Poss`](/languages/it/feat/Poss) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Poss.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Poss.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 97 words</summary>

*Shortdef: possessive* · [Open original page](/languages/es/feat/Poss)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Yes">Yes</a></td>
</tr>
</table>


**<a name="Yes">`Yes`</a>: it is possessive**

In Spanish, possessive pronouns and determiners indicate ownership or a relationship of belonging between the possessor and the possessed. They agree in gender and number with the noun they modify.

Spanish possessive pronouns and determiners include:
"mi" (my), "tu" (your), "su" (his, her, your formal, their), "nuestro/a" (our), "vuestro/a" (your plural)

**Examples**

* _Es mi libro._ "It's my book."
* _Es tu coche._ "It's your [singular] car."
* _Son sus zapatos._ "These are his/her/your[polite]/their shoes."

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 60 words</summary>

*Shortdef: possessive* · [Open original page](/languages/it/feat/Poss)

Boolean feature of pronouns or adjectives. It tells whether the word is possessive.

**<a name="Yes">`Yes`</a>: it is possessive**

**Examples**

* Possessive pronouns: _La <b>sua</b> è migliore_ "Hers is better", _I <b>suoi</b> sono felici_ "Her/his [parents] are happy"
* Possessive adjectives: _La <b>sua</b> scuola è migliore_ "Her/his school is better", _I <b>loro</b> amici_ "Their friends".

</details>

</details>
