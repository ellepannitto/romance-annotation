# `INTJ` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/INTJ.html)

## UD General Definition

**`INTJ`** — *interjection* ([UD General ↗](https://universaldependencies.org/u/pos/INTJ.html))

> An interjection is a word that is used most often as an exclamation or
> part of an exclamation. It typically expresses an emotional reaction,
> is not syntactically related to other accompanying expressions, and
> may include a combination of sounds not otherwise found in the
> language.
>
> In keeping with the general [tagging principles](/u/overview/morphology.html#tagging-principles),
> a word used to signal an exclamation in a particular context does not
> automatically qualify as `INTJ`. For example, nouns and adjectives with
> emotionally valenced semantics should only be tagged `INTJ` in exclamations
> if such usage is considered to be lexicalized as a separate sense.
>
> As a special case of interjections, we recognize feedback particles
> such as _yes_, _no_, _uhuh_, etc.

**Documented in 6/14 curated varieties**: [`ca`](/languages/ca/pos/INTJ), [`es`](/languages/es/pos/INTJ), [`fr`](/languages/fr/pos/INTJ), [`it`](/languages/it/pos/INTJ), [`pt`](/languages/pt/pos/INTJ), [`fro`](/languages/fro/pos/INTJ)

No dedicated `pos/INTJ.md` page in: `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Catalan** | `ca` | Tier 1 | interjection | 185 | 0 | [`ca/pos/INTJ`](/languages/ca/pos/INTJ) |
| **Spanish** | `es` | Tier 1 | interjection | 290 | 0 | [`es/pos/INTJ`](/languages/es/pos/INTJ) |
| **French** | `fr` | Tier 1 | interjection | 42 | 0 | [`fr/pos/INTJ`](/languages/fr/pos/INTJ) |
| **Italian** | `it` | Tier 1 | interjection | 136 | 0 | [`it/pos/INTJ`](/languages/it/pos/INTJ) |
| **Portuguese** | `pt` | Tier 1 | interjection | 157 | 0 | [`pt/pos/INTJ`](/languages/pt/pos/INTJ) |
| **Old French** | `fro` | Tier 3 | interjection | 39 | 0 | [`fro/pos/INTJ`](/languages/fro/pos/INTJ) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/INTJ.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/INTJ.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 178 words</summary>

*Shortdef: interjection* · [Open original page](/languages/ca/pos/INTJ)

**Definition**

An interjection is a word that is used most often as an exclamation or part of an exclamation. It typically expresses an emotional reaction, is not syntactically related to other accompanying expressions, and may include a combination of sounds not otherwise found in the language.

Note that words primarily belonging to another part of speech retains their original category when used in exclamations. For example, in the phrase _¡Déu meu!_, _Déu_ is a [`NOUN`](https://universaldependencies.org/languages/ca/pos/NOUN) and _meu_ is a [`PRON`](https://universaldependencies.org/u/pos/PRON.html) even in exclamatory uses.

As a special case of interjections, we recognize feedback particles such as _sí_ and _no_. Note that uses of _sí_ and _no_ syntactically related to other accompanying expressions in a sentence are recognized as [`ADV`](https://universaldependencies.org/languages/ca/pos/ADV).

**Examples**

Marked as interjections:

- _psst_
- _ai_
- _bravo_
- _hola_
- _sí_, e.g. _<b>Sí</b>, perque..._ "<b>Yes</b>, because...".
- _no_, e.g. _<b>No</b>, no ho crec._ "<b>No</b>, I don't believe it."

Marked as adverbs:

- _sí_, e.g. _Votarem <b>sí</b>._ "We will vote <b>yes</b>".
- _no_, e.g. _<b>No</b> és veritat._ "It is <b>not</b> true."

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 283 words</summary>

*Shortdef: interjection* · [Open original page](/languages/es/pos/INTJ)

**Definition**

An interjection is a word that is used most often as an exclamation or part of an exclamation. It typically expresses an emotional reaction, is not syntactically related to other accompanying expressions, and may include a combination of sounds not otherwise found in the language.

Note that words primarily belonging to another part of speech retains their original category when used in exclamations. For example, in the phrase _¡Dios mío!_, _Dios_ is a [`NOUN`](https://universaldependencies.org/languages/es/pos/NOUN) and _mío_ is a [`PRON`](https://universaldependencies.org/languages/es/pos/PRON) even in exclamatory uses.

As a special case of interjections, we recognize feedback particles such as _sí_ and _no_. Note that uses of _sí_ and _no_ syntactically related to other accompanying expressions in a sentence are recognized as [`ADV`](https://universaldependencies.org/languages/es/pos/ADV).

**Examples**

Marked as interjections:

- _psst_
- _ay_
- _bravo_
- _hola_
- _sí_, e.g. _<b>Sí</b>, porque..._ "<b>Yes</b>, because..."
- _no_, e.g. _<b>No</b>, no lo creo_ "<b>No</b>, I don't believe it."

Marked as adverbs:

- _sí_, e.g. _Votaremos <b>sí</b>_ "We will vote <b>yes</b>."
- _no_, e.g. _<b>No</b> es verdad_ "It is <b>not</b> true."

Interjections may vary across different Spanish-speaking regions. Some examples of regional interjections include:

_¡ché!_ (Argentina, Uruguay): used to get someone's attention or to express surprise
_¡ándale!_ (Mexico): used to encourage someone or express agreement
_¡vamos!_ (Spain): used to express surprise or triumph
_¡epa!_ (Venezuela, Colombia): used to express surprise or to get someone's attention

In spoken Spanish, certain words retain their original category even when used as interjections. Examples include _¡Madre mía!_ ("my mother"), _¡Mujer!_ ("woman"), _¡Hombre!_ ("man"), _¡Venga!_ ("come"), and _¡Verdad!_ ("truth)". These words are primarily nouns, verbs or adjectives, but in conversational contexts, they can function as interjections to express emotions or reactions.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 35 words</summary>

*Shortdef: interjection* · [Open original page](/languages/fr/pos/INTJ)

**Definition**

An interjection is a word that is used most often as an exclamation or part of an exclamation.

**Examples**

- _bref_
- _bon_ "well"
- _enfin_
_ _attention_

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 129 words</summary>

*Shortdef: interjection* · [Open original page](/languages/it/pos/INTJ)

An interjection is a form, typically brief, which is used most often as an exclamation or part of an exclamation.

As a special case of interjections, we recognize feedback particles
such as: _sì_ "yes" and _no_ "no". Note that uses of _sì_ and _no_ syntactically related to other accompanying expressions in a sentence are recognized as [`ADV`](https://universaldependencies.org/languages/it/pos/ADV).

**Corresponding language-specific part-of-speech tags**

I:	Interjection


**Examples**

Marked as interjections:

- _vabbè_
- _oddio_
- _ah_
- _ecco_
- _ciao_
- _sì_, e.g. _Sì, perché ..._ "Yes, because ...", _Sì, proprio l'Italia_ "Yes, Italy indeed"
- _no_, e.g. _No, non lo credo_ "No, I don't believe it"

Marked as adverbs:

- _Elezioni sì, elezioni no_ "Elections <b>yes</b>, elections <b>no</b>"
- _Voteremo <b>sì</b>_ "We will vote <b>yes</b>"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 129 words</summary>

*Shortdef: interjection* · [Open original page](/languages/pt/pos/INTJ)

**Definition**

An interjection is a word that is used most often as an exclamation or
part of an exclamation. It typically expresses an emotional reaction,
is not syntactically related to other accompanying expressions, and
may include a combination of sounds not otherwise found in the
language. In Portuguese, we have interjections that are multi word expressions, as _Deus me livre_ and _pois é_.


Note that words primarily belonging to another part of speech retains
their original category when used in exclamations. For example, _God_
is a [`NOUN`](https://universaldependencies.org/languages/pt/pos/NOUN) even in exclamatory uses. (This is an issue in our current version.)

As a special case of interjections, we recognize feedback particles
such as _taí_, _não_, etc.

**Examples**

- _bingo_
- _claro_
- _pronto_
- _é_

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 32 words</summary>

*Shortdef: interjection* · [Open original page](/languages/fro/pos/INTJ)

**Definition**

An interjection is a word that is used most often as an exclamation or part of an exclamation.

**Examples**

- _Ha_
- _E_
- _Ahi_

</details>

</details>
