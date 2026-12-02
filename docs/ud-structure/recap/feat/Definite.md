# `Definite` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Definite.html)

## UD General Definition

**`Definite`** — *definiteness or state* ([UD General ↗](https://universaldependencies.org/u/feat/Definite.html))

**Universal values:** `Com`, `Cons`, `Def`, `Ind`, `Spec`

> Definiteness is typically a feature of nouns, adjectives and
> articles. Its value distinguishes whether we are talking about
> something known and concrete, or something general or unknown. It can
> be marked on definite and indefinite [articles](https://universaldependencies.org/u/pos/DET.html), or
> directly on [nouns](https://universaldependencies.org/u/pos/NOUN.html), [adjectives](https://universaldependencies.org/u/pos/ADJ.html) etc.  In
> Arabic, definiteness is also called the "state".

**Documented in 4/14 curated varieties**: [`es`](/languages/es/feat/Definite), [`fr`](/languages/fr/feat/Definite), [`it`](/languages/it/feat/Definite), [`pt`](/languages/pt/feat/Definite)

No dedicated `feat/Definite.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | definite | 366 | 0 | [`es/feat/Definite`](/languages/es/feat/Definite) |
| **French** | `fr` | Tier 1 | definiteness or state | 41 | 0 | [`fr/feat/Definite`](/languages/fr/feat/Definite) |
| **Italian** | `it` | Tier 1 | definiteness or state | 55 | 0 | [`it/feat/Definite`](/languages/it/feat/Definite) |
| **Portuguese** | `pt` | Tier 1 | definiteness or state | 73 | 0 | [`pt/feat/Definite`](/languages/pt/feat/Definite) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Definite.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Definite.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 357 words</summary>

*Shortdef: definite* · [Open original page](/languages/es/feat/Definite)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Def">Def</a></td>
  <td><a href="#Ind">Ind</a></td>
</tr>
</table>

In Spanish, definiteness is used to specify whether we are referring to a particular entity that is identifiable to the listener/reader or to a more general, unspecified category of entities. It's a feature that is visible in [determiners](DET).


**<a name="Def">`Def`</a>: definite**

Definte articles are used when we talk about specific items, individuals, or concepts that both the speaker and the listener are aware of. The definite articles in Spanish are "el", "la", "los", and "las". They correspond to "the" in English and they indicate that the speaker believes the listener/reader can identify the entity being referred to.

**Examples:**

* _El gato está en la caja._ "The cat is in the box."
* _Las manzanas son rojas._ "The apples are red."

In these examples, the speaker assumes that the listener/reader knows which specific cat or apples they are referring to.
"el" "la" "los" "las"


**<a name="Ind">`Ind`</a>: indefinite**

Indefinite articles, on the other hand, are used when we talk about items, individuals, or concepts in a general or non-specific sense. The indefinite articles in Spanish are "un" and "una", corresponding to "a" or "an" in English.

**Examples:**

* _Un gato está en una caja._ "A cat is in a box."
* _Necesito un lápiz._ "I need a pencil."

In these cases, the speaker is not referring to a specific cat or pencil that the listener/reader would be expected to identify. Rather, any cat or any pencil would fit the criteria.


It's important to note that in AnCora treebank, "lo" is given the Definite feature, which may seem confusing since it's not a determiner but a pronoun.

In Spanish, "lo" is often used as a direct object pronoun to replace a noun that has already been specified. For example:

* _Vi el coche. Lo compré._ "I saw the car. I bought it."

In this example, "lo" is used to replace "el coche" (the car) in the second sentence. This use of "lo" might show definiteness because it refers back to a specific, concrete object (the car) that has been previously mentioned.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 34 words</summary>

*Shortdef: definiteness or state* · [Open original page](/languages/fr/feat/Definite)

In French, the `Definite` feature is marked only on the [determiners](en-pos/DET).

**<a name="Ind">`Ind`</a>: indefinite**

**Examples**

* _un, une_

**<a name="Def">`Def`</a>: definite**

**Examples**

* _le, la, les_

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 48 words</summary>

*Shortdef: definiteness or state* · [Open original page](/languages/it/feat/Definite)

The feature `Definite` is marked to identify definite and indefinite [articles](u-pos/DET).

**<a name="Ind">`Ind`</a>: indefinite**

**Examples**

* _<b>un</b> cane_ "a dog"
* _<b>una</b> bella giornata_ "a good day"

**<a name="Def">`Def`</a>: definite**

**Examples**

* _<b>il</b> cane_ "the dog"
* _<b>gli</b> altri_ "others"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 66 words</summary>

*Shortdef: definiteness or state* · [Open original page](/languages/pt/feat/Definite)

Definiteness is typically a feature of nouns, adjectives and
articles. Its value distinguishes whether we are talking about
something known and concrete, or something general or unknown. In Portuguese, this feature applies only to determiners.
It can be marked on definite and indefinite [articles](pt-pos/DET).

**<a name="Ind">`Ind`</a>: indefinite**

**Examples**

*  _<b>um</b> cachorro_

**<a name="Def">`Def`</a>: definite**

**Examples**

*  _<b>o</b> cachorro_

</details>

</details>
