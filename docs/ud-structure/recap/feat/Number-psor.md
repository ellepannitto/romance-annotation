# `Number[psor]` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Number-psor.html)

## UD General Definition

**`Number[psor]`** — *possessor’s number* ([UD General ↗](https://universaldependencies.org/u/feat/Number-psor.html))

> Possessives may have two different numbers: that of the possessed object (number agreement with
> modified noun) and that of the possessor. The `Number[psor]` feature captures the possessor's number.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/13-layered-features?id=q09-layered-features">09. Layered features ([psor], [lex], [cxtx])</a> <em>(3.3 Layered features)</em></li></ul></div>

**Documented in 2/14 curated varieties**: [`es`](/languages/es/feat/Number-psor), [`fr`](/languages/fr/feat/Number-psor)

No dedicated `feat/Number-psor.md` page in: `ca`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | possessor’s number | 161 | 0 | [`es/feat/Number-psor`](/languages/es/feat/Number-psor) |
| **French** | `fr` | Tier 1 | possessor’s number | 88 | 0 | [`fr/feat/Number-psor`](/languages/fr/feat/Number-psor) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Number-psor.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Number-psor.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 153 words</summary>

*Shortdef: possessor’s number* · [Open original page](/languages/es/feat/Number-psor)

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


**<a name="Sing">`Sing`</a>: singular possessor**

In Spanish, specific possessive determiners are used for singular possessors in the first and second person. The
third-person possessive, _su_, is common for singular and plural possessors.

**Examples**

* _Mi libro_ "My book"
* _Mis libros_ "My books"
* _Tu coche_ "Your (singular) car"
* _Su casa_ "His/Her house"


**<a name="Plur">`Plur`</a>: plural possessor**

Similarly, when the possessor is plural, other specific determiners are used in the first and second person.

**Examples**

* _Nuestro libro_ "Our book"
* _Nuestros libros_ "Our books"
* _Vuestro coche_ "Your (plural) car"
* _Su casa_ "Their house"

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 80 words</summary>

*Shortdef: possessor’s number* · [Open original page](/languages/fr/feat/Number-psor)

Possessive [determiners](DET) may have two different numbers: that of the possessed object (in agreement with the modifying noun, inflectional feature) and that of the possessor (inherent, lexical feature). The `Number[psor]` feature denotes the possessor's number.

**<a name="Sing">`Sing`</a>: singular possessor**

**Examples**

* [fr] _<b>mon</b> ballon_ “my balloon” `Number[psor]=Sing|Number=Sing`
* [fr] _<b>mes</b> ballons_ “my balloons” `Number[psor]=Sing|Number=Plur`

**<a name="Plur">`Plur`</a>: plural possessor**

**Examples**

* [fr] _<b>notre</b> ballons_ “our balloon” `Number[psor]=Plur|Number=Sing`
* [fr] _<b>nos</b> ballons_ “our balloons” `Number[psor]=Plur|Number=Plur`

</details>

</details>
