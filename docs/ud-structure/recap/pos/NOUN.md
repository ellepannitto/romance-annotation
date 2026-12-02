# `NOUN` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/NOUN.html)

## UD General Definition

**`NOUN`** — *noun* ([UD General ↗](https://universaldependencies.org/u/pos/NOUN.html))

> Nouns are a part of speech typically denoting a person, place, thing,
> animal or idea.
>
> The `NOUN` tag is intended for common nouns only. See `PROPN` for
> proper nouns and `PRON` for pronouns.
>
> Note that some verb forms such as _gerunds_ and _infinitives_ may
> share properties and usage of nouns and verbs. Depending on language
> and context, they may be classified as either `VERB` or `NOUN`.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q10-participles-and-gerunds">10. Participles &amp; gerunds (VERB vs. ADJ vs. NOUN)</a></li><li><a href="#/grew-results/q17-dom-and-nominal-case">17. Differential Object Marking (DOM) &amp; nominal Case</a></li></ul></div>

**Documented in 6/14 curated varieties**: [`ca`](/languages/ca/pos/NOUN), [`es`](/languages/es/pos/NOUN), [`fr`](/languages/fr/pos/NOUN), [`it`](/languages/it/pos/NOUN), [`pt`](/languages/pt/pos/NOUN), [`fro`](/languages/fro/pos/NOUN)

No dedicated `pos/NOUN.md` page in: `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Catalan** | `ca` | Tier 1 | noun | 76 | 0 | [`ca/pos/NOUN`](/languages/ca/pos/NOUN) |
| **Spanish** | `es` | Tier 1 | noun | 274 | 0 | [`es/pos/NOUN`](/languages/es/pos/NOUN) |
| **French** | `fr` | Tier 1 | noun | 51 | 0 | [`fr/pos/NOUN`](/languages/fr/pos/NOUN) |
| **Italian** | `it` | Tier 1 | noun | 71 | 0 | [`it/pos/NOUN`](/languages/it/pos/NOUN) |
| **Portuguese** | `pt` | Tier 1 | noun | 71 | 0 | [`pt/pos/NOUN`](/languages/pt/pos/NOUN) |
| **Old French** | `fro` | Tier 3 | noun | 42 | 0 | [`fro/pos/NOUN`](/languages/fro/pos/NOUN) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/NOUN.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/NOUN.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 69 words</summary>

*Shortdef: noun* · [Open original page](/languages/ca/pos/NOUN)

**Definition**

Nouns are a part of speech typically denoting a person, place, thing, animal or idea.

The `NOUN` tag is intended for common nouns only. See [`PROPN`](https://universaldependencies.org/u/pos/PROPN.html) for proper nouns and [`PRON`](https://universaldependencies.org/u/pos/PRON.html) for pronouns.

Spanish nouns have the lexical feature `ca-feat/Gender`. Furthermore, the nouns inflect for `ca-feat/Number`.

**Examples**

- _noia_ “girl”
- _gat_ “cat”
- _arbre_ “tree”
- _aire_ “air”
- _bellesa_ “beauty”

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 267 words</summary>

*Shortdef: noun* · [Open original page](/languages/es/pos/NOUN)

**Definition**

Nouns are a part of speech typically denoting a person, place, thing, animal or idea.

The `NOUN` tag is intended for common nouns only. See [`PROPN`](https://universaldependencies.org/languages/es/pos/PROPN) for proper nouns and [`PRON`](https://universaldependencies.org/languages/es/pos/PRON) for pronouns.

Spanish nouns have the lexical feature `es-feat/Gender`. Furthermore, the nouns inflect for `es-feat/Number`.

**Examples**

- _chica_ “girl”
- _gato_ “cat”
- _árbol_ “tree”
- _aire_ “air”
- _belleza_ “beauty”

Gender can be either masculine or feminine, while number can be singular or plural. Typically, masculine nouns end in "-o," while feminine nouns end in "-a," but there are exceptions and irregular nouns. The gender of a noun affects the agreement with adjectives, articles, and pronouns that modify or refer to it.
Number agreement in Spanish nouns involves adding a plural suffix, typically "-s" or "-es," to the singular form of the noun. The choice of plural suffix depends on the ending of the singular noun.

In spoken Spanish the /s/ sound is sometimes elided, meaning it is not pronounced. This phenomenon occurs mainly in the Caribbean, some parts of South America, and some regions of Spain, such as the Canary Islands and Andalusia. When elision occurs, it can affect the form of the word and, consequently, the features assigned to it. For instance, the word  _ustedes_ "you all" can be phonologically transcribed as _ustede_ [usteðe]. If elision occurs and its represented in transcription, it is crucial to maintain concordance in the feature tags assigned to the word. In this case it should still be tagged as plural (Number=Plur) to maintain concordance with the rest of the sentence.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 44 words</summary>

*Shortdef: noun* · [Open original page](/languages/fr/pos/NOUN)

**Definition**

Nouns are a part of speech typically denoting a person, place, thing, animal or idea. Common nouns are tagged as `NOUN`.

**Examples**

- _fille_ "girl"
- _chat_ "cat"
- _arbre_ "tree"
- _air_ "air"
- _beauté_ "beauty"

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 63 words</summary>

*Shortdef: noun* · [Open original page](/languages/it/pos/NOUN)

**Definition**

Nouns are a part of speech typically denoting a person, place, thing, animal or idea.

The `NOUN` tag is intended for common nouns only. See [`PROPN`](https://universaldependencies.org/languages/it/pos/PROPN) for
proper nouns and [`PRON`](https://universaldependencies.org/languages/it/pos/PRON) for pronouns.


**Corresponding language-specific part-of-speech tags**

S:	Common noun


**Examples**

- _ragazza_ "girl"
- _gatto_ "cat"
- _albero_ "tree"
- _aria_ "air"
- _bellezza_ "beauty"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 64 words</summary>

*Shortdef: noun* · [Open original page](/languages/pt/pos/NOUN)

**Definition**

Nouns are a part of speech typically denoting a person, place, thing, animal or idea.

The `NOUN` tag is intended for common nouns only. See [`PROPN`](https://universaldependencies.org/languages/pt/pos/PROPN) for proper nouns and [`PRON`](https://universaldependencies.org/languages/pt/pos/PRON) for pronouns.

Portuguese nouns have the features [`Gender`](https://universaldependencies.org/languages/pt/feat/Gender) and [`Number`](https://universaldependencies.org/languages/pt/feat/Number).

**Examples**

- _menina_ “girl”
- _gato_ “cat”
- _árvore_ “tree”
- _ar_ “air”
- _beleza_ “beauty”

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 35 words</summary>

*Shortdef: noun* · [Open original page](/languages/fro/pos/NOUN)

**Definition**

Nouns are a part of speech typically denoting a person, place, thing, animal or idea. Common nouns are tagged as `NOUN`.

**Examples**

- _sire_
- _table_
- _mestres_

</details>

</details>
