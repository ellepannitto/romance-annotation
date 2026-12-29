# `Person[psor]` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Person-psor.html)

## UD General Definition

**`Person[psor]`** — *possessor’s person* ([UD General ↗](https://universaldependencies.org/u/feat/Person-psor.html))

> Person[psor]
> is possessor's person, marked e.g. on Hungarian nouns. These noun
> forms would be translated to English as possessive pronoun + noun.
>
> This layered feature is conveniently used for possessive inflections
> of nouns, although nouns normally do not have a `Person` feature,
> meaning that no other layers are needed. Nevertheless, the possessive
> morphology typically also includes `Number`, which must be multi-layered
> on nouns, and we thus have `Person[psor]` together with `Number[psor]`.
>
> This layered feature is normally not used with possessive pronouns.
> They traditionally have just simple `Person`.
> (And in some languages, possessive pronouns are actually identical to
> personal pronouns in the genitive case.)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/13-layered-features?id=q09-layered-features">09. Layered features ([psor], [lex], [cxtx])</a> <em>(3.3 Layered features)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/feat/Person-psor)

No dedicated `feat/Person-psor.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | possessor’s person | 87 | 0 | [`fr/feat/Person-psor`](/languages/fr/feat/Person-psor) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Person-psor.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Person-psor.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 77 words</summary>

*Shortdef: possessor’s person* · [Open original page](/languages/fr/feat/Person-psor)

The `Number[psor]` feature denotes the possessor's number of possessive [determiners](DET).

**<a name="1">`1`</a>: first person possessor**

**Examples**

* [fr] _<b>mon</b> ballon_ “my balloon” `Person[psor]=1`
* [fr] _<b>mes</b> ballons_ “my balloons” `Person[psor]=1`

**<a name="2">`2`</a>: second person possessor**

**Examples**

* [fr] _<b>ton</b> ballon_ “your balloon” `Person[psor]=2`
* [fr] _<b>tes</b> ballons_ “your balloons” `Person[psor]=2`

**<a name="3">`3`</a>: third person possessor**

**Examples**

* [fr] _<b>son</b> ballon_ “her/his balloon” `Person[psor]=3`
* [fr] _<b>ses</b> ballons_ “her/his balloons” `Person[psor]=3`

</details>

</details>
