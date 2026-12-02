# `Number` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Number.html)

## UD General Definition

**`Number`** — *number* ([UD General ↗](https://universaldependencies.org/u/feat/Number.html))

**Universal values:** `Coll`, `Count`, `Dual`, `Grpa`, `Grpl`, `Inv`, `Pauc`, `Plur`, `Ptan`, `Sing`, `Tri`

> `Number` is usually an inflectional feature of [nouns](https://universaldependencies.org/u/pos/NOUN.html) and,
> depending on language, other parts of speech ([pronouns](https://universaldependencies.org/u/pos/PRON.html),
> [adjectives](https://universaldependencies.org/u/pos/ADJ.html), [determiners](https://universaldependencies.org/u/pos/DET.html), [numerals](https://universaldependencies.org/u/pos/NUM.html),
> [verbs](https://universaldependencies.org/u/pos/VERB.html)) that mark agreement with nouns.
>
> In languages where noun phrases are pluralized using a specific function
> word (pluralizer), this function word is tagged `DET` and `Number=Plur`
> is its lexical feature.

**Documented in 4/14 curated varieties**: [`es`](/languages/es/feat/Number), [`fr`](/languages/fr/feat/Number), [`it`](/languages/it/feat/Number), [`pt`](/languages/pt/feat/Number)

No dedicated `feat/Number.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | number | 296 | 0 | [`es/feat/Number`](/languages/es/feat/Number) |
| **French** | `fr` | Tier 1 | number | 66 | 0 | [`fr/feat/Number`](/languages/fr/feat/Number) |
| **Italian** | `it` | Tier 1 | number | 68 | 0 | [`it/feat/Number`](/languages/it/feat/Number) |
| **Portuguese** | `pt` | Tier 1 | number | 84 | 0 | [`pt/feat/Number`](/languages/pt/feat/Number) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Number.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Number.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 286 words</summary>

*Shortdef: number* · [Open original page](/languages/es/feat/Number)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Sing">Sing</a></td>
  <td><a href="#Plur">Plur</a></td>
</tr>
</table>

In Spanish, `Number` is an inflectional feature of [nouns](NOUN) , and other parts of speech ([adjectives](ADJ), [auxiliaries](AUX), [determiners](DET), [numerals](NUM), [pronouns](PRON), [verbs](VERB)) that mark agreement with nouns.

Spanish distinguishes two `Number` values: `singular`,  and `plural`. It's important to note that in Spanish grammar, concordance or agreement is a critical concept. This means that adjectives, determiners, and pronouns must match the number (and gender) of the noun they refer to.


**<a name="Sing">`Sing`</a>: singular number**

Singular number is used when the speaker wants to refer to one countable entity. It is the unmarked form of number in Spanish.

**Examples**

* _El gato_ "The cat"
* _Un libro_ "A book"


**<a name="Plur">`Plur`</a>: plural number**

**Examples**

* _Los gatos_ "The cats"
* _Libros_ "Books"

In spoken Spanish, one of the dialectal distinctions is based on the elision, aspiration, or maintenance of the sound -s, which is the plural morpheme. This is particularly common in some regional accents, such as in parts of Andalusia and the Caribbean, where the final -s might be dropped. This phenomenon is often referred to as "s-aspiration" or "s-elision".

However, if there is phonological transcription, the number can be inferred from the pronoun, determiner, or the context. Nevertheless, the words might still be tagged with the Number feature as it corresponds grammatically, regardless of the actual pronunciation.

**Examples**

* _Lo' coche'_ [loˈko.tʃe] "The cars"
* _Mi' zapato'_ [misaˈpa.to] "My shoes"

In the examples provided, the apostrophe indicates elision of the final -s in informal or regional speech. Despite this phonetic change, the words would still be tagged as plural in analysis due to their grammatical and contextual function.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 57 words</summary>

*Shortdef: number* · [Open original page](/languages/fr/feat/Number)

`Number` in French is either singular or plural.
It occurs with nouns, adjectives, pronouns, determiners and verbs.

**<a name="Sing">`Sing`</a>: singular number**

A singular noun denotes one person, animal or thing.

**Examples**

* _<b>année</b>_ “year”

**<a name="Plur">`Plur`</a>: plural number**

A plural noun denotes several persons, animals or things.

**Examples**

* _<b>années</b>_ “years”

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 59 words</summary>

*Shortdef: number* · [Open original page](/languages/it/feat/Number)

`Number` is an inflectional feature of [nouns](u-pos/NOUN),
[pronouns](u-pos/PRON),[adjectives](u-pos/ADJ), [determiners](u-pos/DET) and
[verbs](u-pos/VERB).

**<a name="Sing">`Sing`</a>: singular number**

A singular noun denotes one person, animal or thing.

**Examples**

* _casa_ "house", _io compro_ "I buy"

**<a name="Plur">`Plur`</a>: plural number**

A plural noun denotes several persons, animals or things.

**Examples**

* _case_ "houses", _noi compriamo_ "we buy"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 75 words</summary>

*Shortdef: number* · [Open original page](/languages/pt/feat/Number)

`Number` is usually an inflectional feature of [nouns](u-pos/NOUN) and  other parts of speech ([pronouns](u-pos/PRON),
[adjectives](u-pos/ADJ), [determiners](u-pos/DET), [numerals](u-pos/NUM),
[verbs](u-pos/VERB)) that mark agreement with nouns.

**<a name="Sing">`Sing`</a>: singular number**

A singular expression denotes one person, animal or thing.

**Examples**

*  _<b>carro</b>_
   _<b>meu carro bonito parado</b>_
   _<b>este carro quebrado</b>_



**<a name="Plur">`Plur`</a>: plural number**

A plural expression denotes several persons, animals or things.

**Examples**

*  _<b>carros</b>_
 _<b>meus carros bonitos parados</b>_
   _<b>estes carros quebrados</b>_

</details>

</details>
