# `Gender` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Gender.html)

## UD General Definition

**`Gender`** — *gender* ([UD General ↗](https://universaldependencies.org/u/feat/Gender.html))

**Universal values:** `Com`, `Fem`, `Masc`, `Neut`

> `Gender` is usually a lexical feature of [nouns](https://universaldependencies.org/u/pos/NOUN.html) and inflectional feature
> of other parts of speech ([pronouns](https://universaldependencies.org/u/pos/PRON.html),
> [adjectives](https://universaldependencies.org/u/pos/ADJ.html), [determiners](https://universaldependencies.org/u/pos/DET.html), [numerals](https://universaldependencies.org/u/pos/NUM.html),
> [verbs](https://universaldependencies.org/u/pos/VERB.html)) that mark agreement with
> nouns. In English gender affects only the choice of the personal
> pronoun _(he / she / it)_ and the feature is usually not encoded in
> English tagsets.
>
> See also the related feature of `Animacy`.
>
> African languages have an analogous feature of [noun classes](NounClass): there
> might be separate grammatical categories for flat objects, long thin
> objects etc.

**Documented in 4/14 curated varieties**: [`es`](/languages/es/feat/Gender), [`fr`](/languages/fr/feat/Gender), [`it`](/languages/it/feat/Gender), [`pt`](/languages/pt/feat/Gender)

No dedicated `feat/Gender.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | gender | 232 | 0 | [`es/feat/Gender`](/languages/es/feat/Gender) |
| **French** | `fr` | Tier 1 | gender | 88 | 0 | [`fr/feat/Gender`](/languages/fr/feat/Gender) |
| **Italian** | `it` | Tier 1 | gender | 67 | 0 | [`it/feat/Gender`](/languages/it/feat/Gender) |
| **Portuguese** | `pt` | Tier 1 | gender | 93 | 0 | [`pt/feat/Gender`](/languages/pt/feat/Gender) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Gender.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Gender.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 223 words</summary>

*Shortdef: gender* · [Open original page](/languages/es/feat/Gender)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Masc">Masc</a></td>
  <td><a href="#Fem">Fem</a></td>
</tr>
</table>

In Spanish Gender is a lexical feature of [nouns](NOUN) and [proper nouns](PROPN), and an inflectional feature of other parts of speech ([adjectives](ADJ), [verbs](VERB), [auxiliary](AUX), [pronouns](PRON), [determiners](DET) and [numerals](NUM)) that mark agreement with nouns.

Nouns, adjectives, pronouns, determiners, and numerals inflect for masculine or feminine gender. This inflection often involves an _-a_ for feminine and _-o_ for masculine ending for nouns and adjectives, though there are exceptions and some adjectives do not inflect for gender at all. The question whether such adjectives should have the `Gender` feature empty, or should receive `Masc` or `Fem` according to their syntactic neighborhood (the modified noun) is discussed in [Issue 1231](https://github.com/UniversalDependencies/docs/issues/1231).

Furthermore, masculine gender is used as a generic form in many contexts. The grammatical concept of gender in Spanish involves agreement (concordance) between different elements of a sentence. This means that adjectives, determiners, and pronouns must match the gender of the noun they refer to.


**<a name="Masc">`Masc`</a>: masculine gender**

**Examples**

* _El gato negro_ "The black cat"
* _Un libro grande_ "A big book"
* _Su hermano mayor_ "His older brother"


**<a name="Fem">`Fem`</a>: feminine gender**

**Examples**

* _La gata negra_ "The black female cat"
* _Una manzana grande_ "A big apple"
* _Su hermana mayor_ "Her older sister"

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 79 words</summary>

*Shortdef: gender* · [Open original page](/languages/fr/feat/Gender)

The possible values for `Gender` in French is masculine or feminine.
It occurs with nouns, adjectives, past participles, determiners and pronouns.

**<a name="Masc">`Masc`</a>: masculine gender**

Nouns denoting male persons are masculine. Other nouns may be also
grammatically masculine, without any relation to sex.

**Examples**

* _<b>château</b>_ "castle"

**<a name="Fem">`Fem`</a>: feminine gender**

Nouns denoting female persons are feminine. Other nouns may be also
grammatically feminine, without any relation to sex.

**Examples**

* _<b>fille</b>_ "girl"

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 58 words</summary>

*Shortdef: gender* · [Open original page](/languages/it/feat/Gender)

**<a name="Masc">`Masc`</a>: masculine gender**

Nouns denoting male persons are masculine. Other nouns may be also
grammatically masculine, without any relation to sex.

**Examples**

* _<b>castello</b>_ "castle"

**<a name="Fem">`Fem`</a>: feminine gender**

Nouns denoting female persons are feminine. Other nouns may be also
grammatically feminine, without any relation to sex.

**Examples**

* _<b>nave</b>_ "ship"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 84 words</summary>

*Shortdef: gender* · [Open original page](/languages/pt/feat/Gender)

`Gender` is usually a lexical feature of [nouns](u-pos/NOUN) and inflectional feature
of other parts of speech ([pronouns](u-pos/PRON),
[adjectives](u-pos/ADJ), [determiners](u-pos/DET), [numerals](u-pos/NUM),
[verbs](u-pos/VERB)) that mark agreement with
nouns.

**<a name="Masc">`Masc`</a>: masculine gender**

Nouns denoting male persons are masculine. Other nouns may be also
grammatically masculine, without any relation to sex.

**Examples**

*  _<b>castelo</b>_ "castle"

**<a name="Fem">`Fem`</a>: feminine gender**

Nouns denoting female persons are feminine. Other nouns may be also
grammatically feminine, without any relation to sex.

**Examples**

* _<b>casa</b>_ "house"

</details>

</details>
