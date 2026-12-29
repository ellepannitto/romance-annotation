# 2.1. Nominals

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Annotation guidelines · [UD General Guideline ↗](https://universaldependencies.org/u/overview/nominal-syntax.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:<ul><li><a href="#/ud-structure/06-nominals?id=q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/06-nominals?id=q17-dom-and-nominal-case">17. Differential Object Marking (DOM) &amp; nominal Case</a> <em>(embedded below in §5)</em></li></ul></div>


## 1. UD General Reference

> UD heads nominal phrases on the semantic noun (`NOUN`/`PROPN`/`PRON`), attaching adpositions via `case`, determiners/articles via `det`, adjectives via `amod`, nominal modifiers via `nmod`, numerals via `nummod`, appositions via `appos`, and multi-word proper names via `flat`.

Official UD page: [https://universaldependencies.org/u/overview/nominal-syntax.html](https://universaldependencies.org/u/overview/nominal-syntax.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 10/14 curated varieties** · Silent in: `gl`, `oc`, `sc`, `pro`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Morphology › Nominal Features`, `Morphology › Pronouns, Determiners, Quantifiers` | — | [2 `pos/`](/languages/ca/pos/) | 376 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Morphology › Nominal Features`, `Morphology › Pronouns, Determiners, Quantifiers` | — | [6 `pos/`](/languages/es/pos/), [3 `dep/`](/languages/es/dep/) | 402 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Morphology › Nominal Features`, `Morphology › Pronouns, Determiners, Quantifiers` | — | [6 `pos/`](/languages/fr/pos/), [10 `dep/`](/languages/fr/dep/) | 359 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | — | — | [6 `pos/`](/languages/it/pos/), [12 `dep/`](/languages/it/dep/) | 0 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | — | — | [6 `pos/`](/languages/pt/pos/), [9 `dep/`](/languages/pt/dep/) | 0 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Morphology › Nominal Features`, `Morphology › Pronouns, Determiners, Quantifiers` | — | [7 `dep/`](/languages/ro/dep/) | 378 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | — | — | [1 `pos/`](/languages/lij/pos/), [1 `dep/`](/languages/lij/dep/) | 0 | [Docs](/languages/lij/) |
| - **Occitan** | `oc` | Tier 2 | — | — | — | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | — | — | [2 `dep/`](/languages/scn/dep/) | 0 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | — | — | [6 `pos/`](/languages/fro/pos/), [6 `dep/`](/languages/fro/dep/) | 0 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | — | — | [1 `dep/`](/languages/frm/dep/) | 0 | [Docs](/languages/frm/) |
| - **Old Occitan** | `pro` | Tier 3 | — | — | — | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/06-nominals.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/06-nominals.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (10 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 401 words</summary>

**Source: `index.md` — Nominal Features** ([open full Catalan docs](/languages/ca/))

* Nominal words ([`NOUN`](https://universaldependencies.org/ca/pos/NOUN), [`PROPN`](https://universaldependencies.org/u/pos/PROPN.html) and [`PRON`](https://universaldependencies.org/u/pos/PRON.html)) have an inherent [`Gender`](https://universaldependencies.org/u/feat/Gender.html) feature with one of two values: `Masc` or `Fem`.
  * The following parts of speech inflect for `Gender` because they must agree with nouns: [`ADJ`](https://universaldependencies.org/ca/pos/ADJ), [`DET`](https://universaldependencies.org/u/pos/DET.html).
    Only a subset of adjectives can inflect for gender. A large group of adjectives (e.g. _firal_ “fair” or _gran_ “big”)
    have just one form regardless of the gender of the modified noun. These adjectives have the
    gender feature empty.
* The two values of the [`Number`](https://universaldependencies.org/u/feat/Number.html) feature are `Sing` and `Plur`. The following parts of speech inflect for number:
  [`NOUN`](https://universaldependencies.org/ca/pos/NOUN), [`PROPN`](https://universaldependencies.org/u/pos/PROPN.html), [`PRON`](https://universaldependencies.org/u/pos/PRON.html), [`ADJ`](https://universaldependencies.org/ca/pos/ADJ), [`DET`](https://universaldependencies.org/u/pos/DET.html), [`VERB`](https://universaldependencies.org/u/pos/VERB.html), [`AUX`](https://universaldependencies.org/u/pos/AUX.html) (finite and participles).
* [`Case`](https://universaldependencies.org/u/feat/Case.html) has three possible values: `Nom`, `Dat`, `Acc`.
  It occurs only with personal pronouns ([`PRON`](https://universaldependencies.org/u/pos/PRON.html)).
  The “case” (i.e., role w.r.t. predicates or other phrases) of other nominals is expressed using prepositions, not morphologically.
* [`Definite`](https://universaldependencies.org/u/feat/Definite.html) has 2 values: `Ind`, `Def`. It is used to distinguish the indefinite and definite articles ([`DET`](https://universaldependencies.org/u/pos/DET.html)).

**Source: `index.md` — Pronouns, Determiners, Quantifiers** ([open full Catalan docs](/languages/ca/))

* [`PronType`](https://universaldependencies.org/u/feat/PronType.html) is used with pronouns ([`PRON`](https://universaldependencies.org/u/pos/PRON.html)) and determiners ([`DET`](https://universaldependencies.org/u/pos/DET.html)).
* [`NumType`](https://universaldependencies.org/u/feat/NumType.html) is used with numerals ([`NUM`](https://universaldependencies.org/u/pos/NUM.html)), adjectives ([`ADJ`](https://universaldependencies.org/ca/pos/ADJ)) and determiners ([`DET`](https://universaldependencies.org/u/pos/DET.html)).
* `NumForm` is used with numerals ([`NUM`](https://universaldependencies.org/u/pos/NUM.html)) and adjectives ([`ADJ`](https://universaldependencies.org/ca/pos/ADJ)).
* The [`Poss`](https://universaldependencies.org/u/feat/Poss.html) feature marks possessive personal determiners (e.g. _meu_ “my”),
  possessive personal pronouns (e.g. _meva_ “mine”).
* The [`Reflex`](https://universaldependencies.org/u/feat/Reflex.html) feature is always used together with `PronType=Prs` and it marks reflexive pronouns.
  Note that their forms in the first and second person are ambiguous with irreflexive accusative forms, and the `Reflex` feature
  must be decided by context.
* [`Person`](https://universaldependencies.org/u/feat/Person.html) is a lexical feature of personal pronouns ([`PRON`](https://universaldependencies.org/u/pos/PRON.html)) and has three values, `1`, `2` and `3`.
  With personal possessive determiners ([`DET`](https://universaldependencies.org/u/pos/DET.html)), the feature actually encodes the person of the possessor.
  Person is not marked on other types of pronouns and on nouns, although they can be almost always interpreted as the 3rd person.
  * As a cross-reference to subject, person is also marked on finite verbs ([`VERB`](https://universaldependencies.org/u/pos/VERB.html), [`AUX`](https://universaldependencies.org/u/pos/AUX.html)).
* The [`Polite`](https://universaldependencies.org/u/feat/Polite.html) feature distinguishes informal second-person pronouns (_tu, vosaltres,_ `Polite=Infm`)
  from the formal _vostè, vostès_ (`Polite=Form`).
* There is one [layered feature](https://universaldependencies.org/u/overview/feat-layers.html), [Number[psor]]().
  It appears with possessive determiners and encodes the lexical number of the possessor.
  The extra layer is needed to distinguish this lexical feature from the inflectional number
  that marks agreement with the modified (possessed) noun.

**Dedicated `pos/` pages (2)**: [`ADJ`](/languages/ca/pos/ADJ), [`NOUN`](/languages/ca/pos/NOUN)

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 438 words</summary>

**Source: `index.md` — Nominal Features** ([open full Spanish docs](/languages/es/))

* Nominal words ([`NOUN`](https://universaldependencies.org/es/pos/NOUN), [`PROPN`](https://universaldependencies.org/es/pos/PROPN) and [`PRON`](https://universaldependencies.org/es/pos/PRON)) have an inherent [`Gender`](https://universaldependencies.org/es/feat/Gender) feature with one of two values: `Masc` or `Fem`.
  * The following parts of speech inflect for `Gender` because they must agree with nouns: [`ADJ`](https://universaldependencies.org/es/pos/ADJ), [`DET`](https://universaldependencies.org/es/pos/DET).
    Only a subset of adjectives can inflect for gender, with the suffix _-o_ indicating the masculine
    and _-a_ the feminine. A large group of adjectives (e.g. _grande_ “big” or _feliz_ “happy”)
    have just one form regardless of the gender of the modified noun. These adjectives have the
    gender feature empty.
* The two values of the [`Number`](https://universaldependencies.org/es/feat/Number) feature are `Sing` and `Plur`. The following parts of speech inflect for number:
  [`NOUN`](https://universaldependencies.org/es/pos/NOUN), [`PROPN`](https://universaldependencies.org/es/pos/PROPN), [`PRON`](https://universaldependencies.org/es/pos/PRON), [`ADJ`](https://universaldependencies.org/es/pos/ADJ), [`DET`](https://universaldependencies.org/es/pos/DET), [`VERB`](https://universaldependencies.org/es/pos/VERB), [`AUX`](https://universaldependencies.org/es/pos/AUX_) (finite and participles).
* [`Case`](https://universaldependencies.org/es/feat/Case) has 4 possible values: `Nom`, `Dat`, `Acc`, `Com`.
  It occurs only with personal pronouns ([`PRON`](https://universaldependencies.org/es/pos/PRON)).
  The “case” (i.e., role w.r.t. predicates or other phrases) of other nominals is expressed using prepositions, not morphologically.
* [`Definite`](https://universaldependencies.org/es/feat/Definite) has 2 values: `Ind`, `Def`. It is used to distinguish the indefinite and definite articles ([`DET`](https://universaldependencies.org/es/pos/DET)).

**Source: `index.md` — Pronouns, Determiners, Quantifiers** ([open full Spanish docs](/languages/es/))

* [`PronType`](https://universaldependencies.org/es/feat/PronType) is used with pronouns ([`PRON`](https://universaldependencies.org/es/pos/PRON)) and determiners ([`DET`](https://universaldependencies.org/es/pos/DET)).
* [`NumType`](https://universaldependencies.org/es/feat/NumType) is used with numerals ([`NUM`](https://universaldependencies.org/es/pos/NUM)), adjectives ([`ADJ`](https://universaldependencies.org/es/pos/ADJ)) and determiners ([`DET`](https://universaldependencies.org/es/pos/DET)).
* [`NumForm`](https://universaldependencies.org/es/feat/NumForm) is used with numerals ([`NUM`](https://universaldependencies.org/es/pos/NUM)) and adjectives ([`ADJ`](https://universaldependencies.org/es/pos/ADJ)).
* The [`Poss`](https://universaldependencies.org/es/feat/Poss) feature marks possessive personal determiners (e.g. _mi_ “my”),
  possessive personal pronouns (e.g. _mío_ “mine”), and
  possessive interrogative or relative determiners (e.g. _cuyo_ “whose”).
* The [`Reflex`](https://universaldependencies.org/es/feat/Reflex) feature is always used together with `PronType=Prs` and it marks reflexive pronouns _(me, te, se, nos, os)._
  Note that their forms in the first and second person are ambiguous with irreflexive accusative forms, and the `Reflex` feature
  must be decided by context.
* [`Person`](https://universaldependencies.org/es/feat/Person) is a lexical feature of personal pronouns ([`PRON`](https://universaldependencies.org/es/pos/PRON)) and has three values, `1`, `2` and `3`.
  With personal possessive determiners ([`DET`](https://universaldependencies.org/es/pos/DET)), the feature actually encodes the person of the possessor.
  Person is not marked on other types of pronouns and on nouns, although they can be almost always interpreted as the 3rd person.
  * As a cross-reference to subject, person is also marked on finite verbs ([`VERB`](https://universaldependencies.org/es/pos/VERB), [`AUX`](https://universaldependencies.org/es/pos/AUX_)).
* The [`Polite`](https://universaldependencies.org/es/feat/Polite) feature distinguishes informal second-person pronouns (_tú, vosotros,_ `Polite=Infm`)
  from the formal _usted, ustedes_ (`Polite=Form`).
* There is one [layered feature](https://universaldependencies.org/u/overview/feat-layers.html), [Number[psor]]().
  It appears with possessive determiners and encodes the lexical number of the possessor.
  The extra layer is needed to distinguish this lexical feature from the inflectional number
  that marks agreement with the modified (possessed) noun.

**Dedicated `pos/` pages (6)**: [`ADJ`](/languages/es/pos/ADJ), [`DET`](/languages/es/pos/DET), [`NOUN`](/languages/es/pos/NOUN), [`NUM`](/languages/es/pos/NUM), [`PRON`](/languages/es/pos/PRON), [`PROPN`](/languages/es/pos/PROPN)

**Dedicated `dep/` pages (3)**: [`amod`](/languages/es/dep/amod), [`det`](/languages/es/dep/det), [`nummod`](/languages/es/dep/nummod)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 402 words</summary>

**Source: `index.md` — Nominal Features** ([open full French docs](/languages/fr/))

* Nominal words ([`NOUN`](https://universaldependencies.org/fr/pos/NOUN), [`PROPN`](https://universaldependencies.org/fr/pos/PROPN) and [`PRON`](https://universaldependencies.org/fr/pos/PRON)) have an inherent [`Gender`](https://universaldependencies.org/fr/feat/Gender) feature with one of two values: `Masc` or `Fem`.
* The two values of the [`Number`](https://universaldependencies.org/fr/feat/Number) feature are `Sing` and `Plur`. The following parts of speech inflect for number:
  [`NOUN`](https://universaldependencies.org/fr/pos/NOUN), [`PROPN`](https://universaldependencies.org/fr/pos/PROPN), [`PRON`](https://universaldependencies.org/fr/pos/PRON), [`ADJ`](https://universaldependencies.org/fr/pos/ADJ), [`DET`](https://universaldependencies.org/fr/pos/DET), [`VERB`](https://universaldependencies.org/fr/pos/VERB), [`AUX`](https://universaldependencies.org/fr/pos/AUX_) (finite and participles).
* [`Case`](https://universaldependencies.org/u/feat/Case.html) has 4 possible values: `Nom`, `Dat`, `Acc`, `Com`.
  It occurs only with personal pronouns ([`PRON`](https://universaldependencies.org/fr/pos/PRON)).
  The “case” (i.e., role w.r.t. predicates or other phrases) of other nominals is expressed using prepositions, not morphologically.
* [`Definite`](https://universaldependencies.org/fr/feat/Definite) has 2 values: `Ind`, `Def`. It is used to distinguish the indefinite and definite articles ([`DET`](https://universaldependencies.org/fr/pos/DET)).

**Source: `index.md` — Pronouns, Determiners, Quantifiers** ([open full French docs](/languages/fr/))

- [`PronType`](https://universaldependencies.org/fr/feat/PronType) is used with pronouns ([`PRON`](https://universaldependencies.org/fr/pos/PRON)) and determiners ([`DET`](https://universaldependencies.org/fr/pos/DET)).
- [`NumType`](https://universaldependencies.org/fr/feat/NumType) is used with numerals ([`NUM`](https://universaldependencies.org/fr/pos/NUM)) and adjectives ([`ADJ`](https://universaldependencies.org/fr/pos/ADJ)).
- The `Poss=Yes` feature marks possessive personal determiners (e.g. _mon_ “my”),
- The `Reflex=Yes` feature is always used on [`PRON`](https://universaldependencies.org/fr/pos/PRON) together with `PronType=Prs` and it marks reflexive pronouns (_me_, _te_, _se_, _nous_, _vous_).
- [`Person`](https://universaldependencies.org/fr/feat/Person) is a lexical feature of personal pronouns ([`PRON`](https://universaldependencies.org/fr/pos/PRON)) and has three values, `1`, `2` and `3`.
  Person is not marked on other types of pronouns and on nouns, although they can be almost always interpreted as the 3rd person.
  - As a cross-reference to subject, person is also marked on finite verbs ([`VERB`](https://universaldependencies.org/fr/pos/VERB), [`AUX`](https://universaldependencies.org/fr/pos/AUX_)).
- [layered features](https://universaldependencies.org/u/overview/feat-layers.html) [Number[psor]]() and [Person[psor]]() are used on possessive personal determiners to indicate possessor related features.

Note that since version 2.17, the four treebanks built from SUD (GSD, Sequoia, ParisStories and Rhapsodie) use a more detailed feature system: 
 - `Number[cxtx]` and `Gender[cxtx]` when the corresponding feature is not morphologically marked but can be inferred from the context.
 - `Number[lex]` and `Gender[lex]` when the corresponding feature is lexical and not morphological , such as the [`Gender`](https://universaldependencies.org/fr/feat/Gender) of nouns
 - `Tense[denom]`, which is used for denominative features (associated with `VerbForm=Part`).
See the following paper for more details:
> Sylvain Kahane, Bruno Guillaume, Léna Brun, and Simeng Song. 2025. [Status of morphosyntactic features Illustration with written and spoken French UD treebanks](https://aclanthology.org/2025.tlt-1.18/). In Proceedings of the 23rd International Workshop on Treebanks and Linguistic Theories (TLT, SyntaxFest 2025), pages 154–159, Ljubljana, Slovenia. Association for Computational Linguistics.

See [French features](/languages/fr/feat/)) for links.

**Dedicated `pos/` pages (6)**: [`ADJ`](/languages/fr/pos/ADJ), [`DET`](/languages/fr/pos/DET), [`NOUN`](/languages/fr/pos/NOUN), [`NUM`](/languages/fr/pos/NUM), [`PRON`](/languages/fr/pos/PRON), [`PROPN`](/languages/fr/pos/PROPN)

**Dedicated `dep/` pages (10)**: [`amod`](/languages/fr/dep/amod), [`appos`](/languages/fr/dep/appos), [`case`](/languages/fr/dep/case), [`compound`](/languages/fr/dep/compound), [`det`](/languages/fr/dep/det), [`flat:name`](/languages/fr/dep/flat-name), [`flat`](/languages/fr/dep/flat), [`nmod:appos`](/languages/fr/dep/nmod-appos), [`nmod`](/languages/fr/dep/nmod), [`nummod`](/languages/fr/dep/nummod)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 26 words</summary>

**Dedicated `pos/` pages (6)**: [`ADJ`](/languages/it/pos/ADJ), [`DET`](/languages/it/pos/DET), [`NOUN`](/languages/it/pos/NOUN), [`NUM`](/languages/it/pos/NUM), [`PRON`](/languages/it/pos/PRON), [`PROPN`](/languages/it/pos/PROPN)

**Dedicated `dep/` pages (12)**: [`amod`](/languages/it/dep/amod), [`appos`](/languages/it/dep/appos), [`case`](/languages/it/dep/case), [`compound`](/languages/it/dep/compound), [`det:poss`](/languages/it/dep/det-poss), [`det:predet`](/languages/it/dep/det-predet), [`det`](/languages/it/dep/det), [`flat:name`](/languages/it/dep/flat-name), [`flat`](/languages/it/dep/flat), [`nmod:lmod`](/languages/it/dep/nmod-lmod), [`nmod`](/languages/it/dep/nmod), [`nummod`](/languages/it/dep/nummod)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 23 words</summary>

**Dedicated `pos/` pages (6)**: [`ADJ`](/languages/pt/pos/ADJ), [`DET`](/languages/pt/pos/DET), [`NOUN`](/languages/pt/pos/NOUN), [`NUM`](/languages/pt/pos/NUM), [`PRON`](/languages/pt/pos/PRON), [`PROPN`](/languages/pt/pos/PROPN)

**Dedicated `dep/` pages (9)**: [`amod`](/languages/pt/dep/amod), [`appos`](/languages/pt/dep/appos), [`case`](/languages/pt/dep/case), [`compound`](/languages/pt/dep/compound), [`det`](/languages/pt/dep/det), [`flat`](/languages/pt/dep/flat), [`nmod:spec`](/languages/pt/dep/nmod-spec), [`nmod`](/languages/pt/dep/nmod), [`nummod`](/languages/pt/dep/nummod)

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 408 words</summary>

**Source: `index.md` — Nominal Features** ([open full Romanian docs](/languages/ro/))

* Nominal words ([`NOUN`](https://universaldependencies.org/u/pos/NOUN.html), [`PROPN`](https://universaldependencies.org/u/pos/PROPN.html) and [`PRON`](https://universaldependencies.org/u/pos/PRON.html)) have an inherent [`Gender`](https://universaldependencies.org/u/feat/Gender.html) feature with one of
  two values: `Masc` or `Fem`. The neuter is in Romanian classified as masculine singular and
  feminine plural.
  * The following parts of speech inflect for `Gender` because they must agree with nouns:
    [`ADJ`](https://universaldependencies.org/u/pos/ADJ.html), [`DET`](https://universaldependencies.org/u/pos/DET.html), [`NUM`](https://universaldependencies.org/u/pos/NUM.html), [`VERB`](https://universaldependencies.org/u/pos/VERB.html), [`AUX`](https://universaldependencies.org/u/pos/AUX.html). For verbs (including auxiliaries), only
    participles have gender.
* The two main values of the [`Number`](https://universaldependencies.org/u/feat/Number.html) feature are `Sing` and `Plur`. The following parts of
  speech inflect for number: [`NOUN`](https://universaldependencies.org/u/pos/NOUN.html), [`PROPN`](https://universaldependencies.org/u/pos/PROPN.html), [`PRON`](https://universaldependencies.org/u/pos/PRON.html), [`ADJ`](https://universaldependencies.org/u/pos/ADJ.html), [`DET`](https://universaldependencies.org/u/pos/DET.html), [`VERB`](https://universaldependencies.org/u/pos/VERB.html), [`AUX`](https://universaldependencies.org/u/pos/AUX.html)
  (finite, participles), marginally [`NUM`](https://universaldependencies.org/u/pos/NUM.html).
* [`Case`](https://universaldependencies.org/u/feat/Case.html) has 5 possible values: `Nom`, `Gen`, `Dat`, `Acc`, `Voc`. It occurs with the nominal
  words, i.e., [`NOUN`](https://universaldependencies.org/u/pos/NOUN.html), [`PROPN`](https://universaldependencies.org/u/pos/PROPN.html), [`PRON`](https://universaldependencies.org/u/pos/PRON.html), [`ADJ`](https://universaldependencies.org/u/pos/ADJ.html), [`DET`](https://universaldependencies.org/u/pos/DET.html), [`NUM`](https://universaldependencies.org/u/pos/NUM.html). It can occur with
  participles but only with those tagged as `ADJ`. To nouns there is no distinction of form,
  they are annotated as nom.,-acc. and gen.,-dat. Only some pronouns have distinct forms of
  accusative and dative.
  * The `Case` feature also occurs with prepositions (ADP). Here it is a lexical feature.
    Prepositions do not inflect for case but they subcategorize for the case of their noun phrase.
* [`Definite`](https://universaldependencies.org/u/feat/Definite.html) has 2 possible values: `Ind` and `Def`. Definiteness is marked morphologically on
  nouns.

**Source: `index.md` — Pronouns, Determiners, Quantifiers** ([open full Romanian docs](/languages/ro/))

* [`PronType`](https://universaldependencies.org/u/feat/PronType.html) is used with pronouns ([`PRON`](https://universaldependencies.org/u/pos/PRON.html)), determiners ([`DET`](https://universaldependencies.org/u/pos/DET.html)), and adverbs ([`ADV`](https://universaldependencies.org/u/pos/ADV.html)).
* [`NumType`](https://universaldependencies.org/u/feat/NumType.html) is used with numerals ([`NUM`](https://universaldependencies.org/u/pos/NUM.html)).
* The [`Poss`](https://universaldependencies.org/u/feat/Poss.html) feature marks possessive personal determiners.
* The [`Reflex`](https://universaldependencies.org/u/feat/Reflex.html) feature is marked by the language specific features: expl:pv, expl:poss, expl:impers, and expl:pass.
* [`Person`](https://universaldependencies.org/u/feat/Person.html) is a lexical feature of personal pronouns ([`PRON`](https://universaldependencies.org/u/pos/PRON.html)) and has three values, 1, 2 and 3.
  With personal possessive determiners ([`DET`](https://universaldependencies.org/u/pos/DET.html)), the feature actually encodes the person of the possessor.
  Person is not marked on other types of pronouns and on nouns, although they can be almost always interpreted as the 3rd person.
  * As a cross-reference to subject, person is also marked on finite verbs ([`VERB`](https://universaldependencies.org/u/pos/VERB.html), [`AUX`](https://universaldependencies.org/u/pos/AUX.html)).
* [`Polite`](https://universaldependencies.org/u/feat/Polite.html) distinguishes honorific pronouns.
* There are two layered features, [Gender[psor]]() and [Number[psor]](). They appear with certain possessive
  adjectives and determiners and encode the lexical gender/number of the possessor. The extra layer
  is needed to distinguish these lexical features from the inflectional gender and number that mark
  agreement with the modified (possessed) noun.
* [`Strength`](https://universaldependencies.org/ro/feat/Strength) distinguishes strong (independent) and weak (clitic) forms of personal pronouns.

**Dedicated `dep/` pages (7)**: [`amod`](/languages/ro/dep/amod), [`appos`](/languages/ro/dep/appos), [`case`](/languages/ro/dep/case), [`compound`](/languages/ro/dep/compound), [`det`](/languages/ro/dep/det), [`nmod`](/languages/ro/dep/nmod), [`nummod`](/languages/ro/dep/nummod)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 10 words</summary>

**Dedicated `pos/` pages (1)**: [`DET`](/languages/lij/pos/DET)

**Dedicated `dep/` pages (1)**: [`flat`](/languages/lij/dep/flat)

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 6 words</summary>

**Dedicated `dep/` pages (2)**: [`det:poss`](/languages/scn/dep/det-poss), [`det:predet`](/languages/scn/dep/det-predet)

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 20 words</summary>

**Dedicated `pos/` pages (6)**: [`ADJ`](/languages/fro/pos/ADJ), [`DET`](/languages/fro/pos/DET), [`NOUN`](/languages/fro/pos/NOUN), [`NUM`](/languages/fro/pos/NUM), [`PRON`](/languages/fro/pos/PRON), [`PROPN`](/languages/fro/pos/PROPN)

**Dedicated `dep/` pages (6)**: [`amod`](/languages/fro/dep/amod), [`appos`](/languages/fro/dep/appos), [`case:det`](/languages/fro/dep/case-det), [`det`](/languages/fro/dep/det), [`nmod`](/languages/fro/dep/nmod), [`nummod`](/languages/fro/dep/nummod)

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`case:det`](/languages/frm/dep/case-det)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/06-nominals.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/06-nominals.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

<div class="ud-stats-wrap">
<table class="ud-stats-table ud-matrix-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Item</th>
<th class="col-notes">Notes</th>
<th class="lang-ud lang-sep">UD General</th>
<th class="lang-ca lang-sep">Catalan (<code>ca</code>)</th>
<th class="lang-es">Spanish (<code>es</code>)</th>
<th class="lang-fr">French (<code>fr</code>)</th>
<th class="lang-gl">Galician (<code>gl</code>)</th>
<th class="lang-it">Italian (<code>it</code>)</th>
<th class="lang-pt">Portuguese (<code>pt</code>)</th>
<th class="lang-ro">Romanian (<code>ro</code>)</th>
<th class="lang-lij">Ligurian (<code>lij</code>)</th>
<th class="lang-oc">Occitan (<code>oc</code>)</th>
<th class="lang-sc">Sardinian (<code>sc</code>)</th>
<th class="lang-scn">Sicilian (<code>scn</code>)</th>
<th class="lang-fro">Old French (<code>fro</code>)</th>
<th class="lang-frm">Middle French (<code>frm</code>)</th>
<th class="lang-pro">Old Occitan (<code>pro</code>)</th>
</tr>
</thead>
<tbody>
<tr>
<td class="col-feat">Possessives (<code>DET</code> vs. <code>PRON</code> &amp; <code>det:poss</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Adnominal = <code>DET</code> (<code>Poss=Yes</code>), standalone = <code>PRON</code>; <code>det</code> or <code>det:poss</code></td>
<td class="lang-ca lang-sep"><code>DET</code> (<code>Poss=Yes</code>, <code>Number[psor]</code>); PRON/DET marked TODO</td>
<td class="lang-es"><code>DET</code> (<code>Poss=Yes</code>, <code>Number[psor]</code>)</td>
<td class="lang-fr"><code>DET</code> (<code>Poss=Yes</code>, <code>Number[psor]</code>, <code>Person[psor]</code>)</td>
<td class="lang-gl"><code>DET</code> (adnominal) vs. <code>PRON</code> (head)</td>
<td class="lang-it"><code>DET</code> + <code>det:poss</code> (multiple <code>det</code> allowed)</td>
<td class="lang-pt"><code>DET</code> / <code>PRON</code> (<code>det:predet</code> mentioned)</td>
<td class="lang-ro"><code>DET</code> (<code>Position=Prenom|Postnom</code>, <code>Gender[psor]</code>, <code>Number[psor]</code>)</td>
<td class="lang-lij"><code>DET</code> (adnominal possessives)</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc"><code>DET</code> (adnominal) + <code>Poss=Yes</code></td>
<td class="lang-scn"><code>DET</code> + <code>det:poss</code> &amp; <code>det:predet</code></td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Multiple determiners / predeterminers</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>det</code> (optional <code>det:predet</code>)</td>
<td class="lang-ca lang-sep">Not discussed</td>
<td class="lang-es">Not discussed</td>
<td class="lang-fr">Not discussed</td>
<td class="lang-gl">Not discussed</td>
<td class="lang-it">Allowed (<code>det:predet</code>, <code>det:poss</code>)</td>
<td class="lang-pt"><code>det:predet</code> mentioned</td>
<td class="lang-ro">Not discussed</td>
<td class="lang-lij">Not discussed</td>
<td class="lang-oc">Not discussed</td>
<td class="lang-sc">Predeterminers (<code>totu</code>) tagged <code>DET</code></td>
<td class="lang-scn">Allowed (<code>det:predet</code>, <code>det:poss</code>)</td>
<td class="lang-fro">Not discussed</td>
<td class="lang-frm">Multiple <code>det()</code> allowed (<code>tout son ost</code>)</td>
<td class="lang-pro">Not discussed</td>
</tr>
<tr>
<td class="col-feat"><code>nmod</code> subtypes</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Bare <code>nmod</code> (subtypes optional)</td>
<td class="lang-ca lang-sep">Bare <code>nmod</code> only</td>
<td class="lang-es">Bare <code>nmod</code> only</td>
<td class="lang-fr"><code>nmod:appos</code></td>
<td class="lang-gl">Bare <code>nmod</code> only</td>
<td class="lang-it"><code>nmod:lmod</code></td>
<td class="lang-pt"><code>nmod:spec</code></td>
<td class="lang-ro"><code>nmod:pmod</code></td>
<td class="lang-lij">Bare <code>nmod</code> only</td>
<td class="lang-oc">Bare <code>nmod</code> only</td>
<td class="lang-sc">Bare <code>nmod</code> only</td>
<td class="lang-scn">Bare <code>nmod</code> only</td>
<td class="lang-fro">Bare <code>nmod</code> only</td>
<td class="lang-frm">Bare <code>nmod</code> only</td>
<td class="lang-pro">Bare <code>nmod</code> only</td>
</tr>
<tr>
<td class="col-feat">Proper names (<code>flat:name</code> vs. <code>flat</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>flat</code> (or <code>flat:name</code>)</td>
<td class="lang-ca lang-sep">Bare <code>flat</code> / undocumented</td>
<td class="lang-es">Bare <code>flat</code> / undocumented</td>
<td class="lang-fr"><code>flat:name</code></td>
<td class="lang-gl"><code>flat:name</code> (<code>TreeGal</code>/<code>PUD</code> only)</td>
<td class="lang-it"><code>flat:name</code></td>
<td class="lang-pt">Bare <code>flat</code> / undocumented</td>
<td class="lang-ro">Bare <code>flat</code> / undocumented</td>
<td class="lang-lij">Bare <code>flat</code> (<code>dep/flat.md</code>)</td>
<td class="lang-oc">Bare <code>flat</code> / undocumented</td>
<td class="lang-sc">Bare <code>flat</code> / undocumented</td>
<td class="lang-scn">Bare <code>flat</code> / undocumented</td>
<td class="lang-fro">Bare <code>flat</code> / undocumented</td>
<td class="lang-frm">Bare <code>flat</code> / undocumented</td>
<td class="lang-pro">Bare <code>flat</code> / undocumented</td>
</tr>
</tbody>
</table>
</div>


## 5. Grew Query Results (51 Curated Treebanks, UD v2.19)

Expand any query suite below to inspect copyable Grew patterns, `universal.grew.fr` links, 14-language summaries, editable 51-treebank tables, and matched example sentences.

<details id="q08-possessives-det" class="ud-texts-box grew-query-box">
<summary><strong>08. Possessives (<code>Poss=Yes</code>, <code>det:poss</code>, <code>det:predet</code>, multiple <code>det</code>)</strong> — 4 patterns · 50,766 matches in 13/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q08-possessives-det.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q08-possessives-det.csv)

Compares possessive tagging (`DET` vs. `PRON` vs. `ADJ`), Italian/Sicilian `det:poss` & `det:predet` subtypes, and co-occurring multiple `det` dependents on the same noun.

### Grew Queries

#### 1. `Poss=Yes` (all)

```text
pattern { X [Poss=Yes] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPoss%3DYes%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `det:poss`

```text
pattern { N -[det:poss]-> D }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bdet%3Aposs%5D-%3E%20D%20%7D&clust1_key=D.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `det:predet`

```text
pattern { N -[det:predet]-> D }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bdet%3Apredet%5D-%3E%20D%20%7D&clust1_key=D.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. Multiple `det` on same noun

```text
pattern { N -[det]-> D1; N -[det]-> D2; D1 < D2 }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bdet%5D-%3E%20D1%3B%20N%20-%5Bdet%5D-%3E%20D2%3B%20D1%20%3C%20D2%20%7D&clust1_key=D1.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `Poss=Yes` (all) | `det:poss` | `det:predet` | Multiple `det` on same noun | Top `X.upos` (`Poss=Yes` (all)) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **3,175** | 0 | 0 | **4,956** | `DET` (3,139), `PRON` (36) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **10,410** | 0 | 0 | **2,235** | `DET` (10,083), `PRON` (327) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **6,394** | 0 | 0 | **125** | `DET` (6,376), `ADJ` (12), `PRON` (3), `NOUN` (3) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **1,399** | 0 | 0 | **2,437** | `DET` (1,395), `PRON` (4) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **9,877** | **7,297** | **1,187** | **808** | `DET` (7,110), `PRON` (2,749), `ADJ` (17), `ADV` (1) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **2,297** | **2,501** | 0 | **5,900** | `DET` (2,254), `PRON` (43) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **9,671** | 0 | 0 | **2,156** | `DET` (9,634), `PRON` (37) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **56** | 0 | 0 | **70** | `DET` (52), `PRON` (4) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | **79** | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **75** | 0 | 0 | **34** | `ADJ` (72), `PRON` (3) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **55** | **54** | **24** | **2** | `DET` (54), `PRON` (1) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **5,206** | 0 | 0 | **596** | `DET` (4,865), `ADJ` (204), `PRON` (137) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,666** | 0 | 0 | **420** | `DET` (1,623), `PRON` (31), `ADJ` (12) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **485** | 0 | 0 | **368** | `DET` (349), `PRON` (80), `ADJ` (56) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **50,766** | **9,852** | **1,211** | **20,186** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q08-possessives-det.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q08-possessives-det.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>Poss=Yes</code> (all)</th>
<th class="lang-ud"><code>det:poss</code></th>
<th class="lang-ud"><code>det:predet</code></th>
<th class="lang-ud">Multiple <code>det</code> on same noun</th>
<th class="lang-ud">Top <code>X.upos</code> (<code>Poss=Yes</code> (all))</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>3,175</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>4,956</strong></td>
<td class="lang-ca" style="text-align:left;"><code>DET</code> (3,139), <code>PRON</code> (36)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>4,359</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>5</strong></td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (4,348), <code>ADJ</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>252</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>58</strong></td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (250), <code>ADJ</code> (1), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>532</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (531), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>466</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (466)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>365</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (365)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>57</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>275</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (275)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>144</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (141), <code>NOUN</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>101</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>9</strong></td>
<td class="lang-frm" style="text-align:left;"><code>DET</code> (100), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,565</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>411</strong></td>
<td class="lang-frm" style="text-align:left;"><code>DET</code> (1,523), <code>PRON</code> (30), <code>ADJ</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>345</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>33</strong></td>
<td class="lang-fro" style="text-align:left;"><code>DET</code> (331), <code>PRON</code> (13), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>4,861</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>563</strong></td>
<td class="lang-fro" style="text-align:left;"><code>DET</code> (4,534), <code>ADJ</code> (203), <code>PRON</code> (124)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>233</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>326</strong></td>
<td class="lang-gl" style="text-align:left;"><code>DET</code> (230), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>243</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>299</strong></td>
<td class="lang-gl" style="text-align:left;"><code>DET</code> (242), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>923</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>1,812</strong></td>
<td class="lang-gl" style="text-align:left;"><code>DET</code> (923)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>1,862</strong></td>
<td class="lang-it"><strong>1,869</strong></td>
<td class="lang-it"><strong>411</strong></td>
<td class="lang-it"><strong>29</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (1,829), <code>PRON</code> (32), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>1,282</strong></td>
<td class="lang-it"><strong>1,294</strong></td>
<td class="lang-it"><strong>359</strong></td>
<td class="lang-it"><strong>22</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (1,227), <code>PRON</code> (49), <code>ADJ</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>4,704</strong></td>
<td class="lang-it"><strong>2,079</strong></td>
<td class="lang-it"><strong>41</strong></td>
<td class="lang-it"><strong>373</strong></td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (2,605), <code>DET</code> (2,099)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>86</strong></td>
<td class="lang-it"><strong>64</strong></td>
<td class="lang-it"><strong>43</strong></td>
<td class="lang-it"><strong>22</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (80), <code>PRON</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>104</strong></td>
<td class="lang-it"><strong>103</strong></td>
<td class="lang-it"><strong>7</strong></td>
<td class="lang-it"><strong>21</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (104)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>120</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>159</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (119), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>558</strong></td>
<td class="lang-it"><strong>559</strong></td>
<td class="lang-it"><strong>90</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (552), <code>PRON</code> (5), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>110</strong></td>
<td class="lang-it"><strong>103</strong></td>
<td class="lang-it"><strong>31</strong></td>
<td class="lang-it"><strong>9</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (102), <code>PRON</code> (7), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>639</strong></td>
<td class="lang-it"><strong>593</strong></td>
<td class="lang-it"><strong>146</strong></td>
<td class="lang-it"><strong>155</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (600), <code>PRON</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>230</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>412</strong></td>
<td class="lang-it"><strong>403</strong></td>
<td class="lang-it"><strong>59</strong></td>
<td class="lang-it"><strong>10</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (398), <code>ADJ</code> (9), <code>PRON</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>56</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>70</strong></td>
<td class="lang-lij" style="text-align:left;"><code>DET</code> (52), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>79</strong></td>
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>469</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>214</strong></td>
<td class="lang-pro" style="text-align:left;"><code>DET</code> (348), <code>PRON</code> (65), <code>ADJ</code> (56)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>16</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>154</strong></td>
<td class="lang-pro" style="text-align:left;"><code>PRON</code> (15), <code>DET</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>3</strong></td>
<td class="lang-pt"><strong>3</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,262</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt"><strong>1,322</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>631</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>5</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>220</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,176</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,554</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>641</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>1,030</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>608</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (1,012), <code>PRON</code> (18)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>640</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>385</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (638), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>103</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>198</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (102), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>197</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>151</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (182), <code>PRON</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>318</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>250</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (311), <code>PRON</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>3,364</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>576</strong></td>
<td class="lang-ro" style="text-align:left;"><code>DET</code> (3,337), <code>PRON</code> (27)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>3,142</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>257</strong></td>
<td class="lang-ro" style="text-align:left;"><code>DET</code> (3,138), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>3,165</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,323</strong></td>
<td class="lang-ro" style="text-align:left;"><code>DET</code> (3,159), <code>PRON</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>75</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>34</strong></td>
<td class="lang-sc" style="text-align:left;"><code>ADJ</code> (72), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>55</strong></td>
<td class="lang-scn"><strong>54</strong></td>
<td class="lang-scn"><strong>24</strong></td>
<td class="lang-scn"><strong>2</strong></td>
<td class="lang-scn" style="text-align:left;"><code>DET</code> (54), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>5,634</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1,506</strong></td>
<td class="lang-es" style="text-align:left;"><code>DET</code> (5,558), <code>PRON</code> (76)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>4,481</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>680</strong></td>
<td class="lang-es" style="text-align:left;"><code>DET</code> (4,459), <code>PRON</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>249</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>31</strong></td>
<td class="lang-es" style="text-align:left;"><code>PRON</code> (227), <code>DET</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>46</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>18</strong></td>
<td class="lang-es" style="text-align:left;"><code>DET</code> (44), <code>PRON</code> (2)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (13 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s10`): … prova l' escenari que fa servir Alejandro Sanz en la **seva** gira .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s1`): … 16 meses a el poder de explotar a el máximo **su** oratoria y acusado por sus detractores de incontinencia verbal , enmudeció desde el momento en …
- **`fr-GSD`** (`fr-ud-dev_00002`): Les études durent six ans mais **leur** contenu diffère donc selon les Facultés .
- **`gl-TreeGal`** (`7`): … idea de que " os galegos e galegas declaramos a **nosa** libre e lexítima vontade de integrarmos nos en a estrutura plurinacional de o Estado español …
- **`it-ISDT`** (`isst_tanl-321`): … insieme da il buco nero che la scomparsa di la **loro** rassicurante rivalità atomica ha prodotto in la coscienza collettiva .
- **`pt-Bosque`** (`CF604-7`): Quando menino , gostava de estudar e não queria ser de circo , como **seus** pais .
- **`ro-RRT`** (`dev-1`): … pe sus , se strecură iute prin ușile de sticlă **ale** Blocului Victoria , deși nu destul de repede pentru a împiedica un vârtej de praf …
- **`lij-GLT`** (`bdl-c00-p003-s001`): … che me son arrivæ ; m' é arrivou ascì a **vòstra** lettia de a settemaña passâ , à a quæ daggo replica , e no capiscio …
- **`sc-ContSar`** (`casteddu-wiki-2`): Tenit assumancu 150.000 abitadoris , intamis chi sa Cittadi Metropolitana **sua** ( chi abarcat is comunus de Su Masi , Assèmini , Cabuderra , Ceraxius , …
- **`scn-STB`** (`amarasapi_5`): Nuḍḍu di li dui si la fidava a parrari , l' ùnici scrusci èranu i **so** ciati allintati e u ticchi-tacchi di lu muturi ca si stava rifriddannu .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … an et le jor que il l' a achatée comme **son** meuble , sans ce que l' en le puist rapeler par don desavenant mes , …
- **`frm-ALTM`** (`1425_Style_1_2_1_1_1`): Commenchement de plaidier est semondre et adjourner **son** adversaire .
- **`pro-CronOc`** (`13th_Lagrasse_1231`): E , si Matran **mo** marit se volia bateiar , Narbona e tota l' autra terra li rendria ,

</details>

</details>

<details id="q17-dom-and-nominal-case" class="ud-texts-box grew-query-box">
<summary><strong>17. Differential Object Marking (DOM) &amp; nominal <code>Case</code></strong> — 2 patterns · 8,626 matches in 13/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q17-dom-and-nominal-case.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q17-dom-and-nominal-case.csv)

Detects case-marked direct objects (`V -[obj]-> N; N -[case]-> P`, capturing Spanish/Sardinian/Sicilian `a` and Romanian `pe` DOM) and morphological `Case` on nouns/proper nouns (`ro`, `fro`, `pro`).

### Grew Queries

#### 1. `obj` with `case` (DOM)

```text
pattern { V -[obj]-> N; N -[case]-> P }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bobj%5D-%3E%20N%3B%20N%20-%5Bcase%5D-%3E%20P%20%7D&clust1_key=P.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `Case` on `NOUN`/`PROPN`

```text
pattern { X [upos=NOUN|PROPN, Case] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5Bupos%3DNOUN%7CPROPN%2C%20Case%5D%20%7D&clust1_key=X.Case" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `obj` with `case` (DOM) | `Case` on `NOUN`/`PROPN` | Top `P.lemma` (`obj` with `case` (DOM)) |
|---|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **807** | 0 | `a` (768), `de` (21), `per` (7), `amb` (6), `en` (4) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **3,613** | 0 | `a` (3,565), `de` (36), `con` (3), `en` (3), `alrededor` (1) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **352** | 0 | `que` (193), `de` (110), `à` (15), `jusque` (13), `par` (5) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **609** | 0 | `a` (460), `de` (52), `en` (14), `xa` (5), `tamén` (5) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **142** | 0 | `di` (107), `a` (11), `in` (5), `da` (3), `con` (3) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **2,071** | **1** | `a` (697), `de` (575), `em` (284), `com` (239), `para` (81) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **560** | **182,401** | `pe` (441), `de` (49), `în` (11), `cu` (11), `din` (8) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | 0 | 0 | — |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **12** | 0 | `de` (8), `a` (2), `per` (1), `sens` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **3** | 0 | `in` (1), `su` (1), `de` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **2** | 0 | `a` (2) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **217** | 0 | `de` (182), `d'` (10), `fors` (5), `à` (3), `a` (3) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **225** | 0 | `de` (200), `d'` (10), `à` (4), `a` (2), `par` (1) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **13** | 0 | `de` (5), `prop` (1), `seguien` (1), `de-` (1), `a-` (1) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **8,626** | **182,402** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q17-dom-and-nominal-case.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q17-dom-and-nominal-case.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>obj</code> with <code>case</code> (DOM)</th>
<th class="lang-ud"><code>Case</code> on <code>NOUN</code>/<code>PROPN</code></th>
<th class="lang-ud">Top <code>P.lemma</code> (<code>obj</code> with <code>case</code> (DOM))</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>807</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>a</code> (768), <code>de</code> (21), <code>per</code> (7), <code>amb</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>171</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>que</code> (152), <code>jusque</code> (8), <code>à</code> (8), <code>de</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>43</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (28), <code>touchant</code> (4), <code>par</code> (4), <code>avec</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>à</code> (4), <code>jusque</code> (3), <code>que</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>27</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>que</code> (15), <code>de</code> (10), <code>par</code> (1), <code>dans</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>45</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (25), <code>que</code> (15), <code>dans</code> (2), <code>à</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>29</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (21), <code>que</code> (6), <code>jusque</code> (1), <code>à</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>17</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (14), <code>que</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>6</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>5</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (4), <code>a</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>7</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>de</code> (4), <code>par</code> (1), <code>devant</code> (1), <code>à</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>218</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>de</code> (196), <code>d&#x27;</code> (10), <code>à</code> (3), <code>a</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>5</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>à</code> (2), <code>de</code> (2), <code>depuis</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>212</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>de</code> (180), <code>d&#x27;</code> (10), <code>fors</code> (5), <code>a</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>32</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>a</code> (27), <code>de</code> (3), <code>arredor</code> (1), <code>pesar</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>67</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>a</code> (57), <code>de</code> (8), <code>por</code> (1), <code>ata</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>510</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>a</code> (376), <code>de</code> (41), <code>en</code> (14), <code>xa</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>da</code> (1), <code>&#x27;s</code> (1), <code>in</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>oltre</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>88</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (77), <code>in</code> (3), <code>a</code> (3), <code>senza</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>25</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (19), <code>a</code> (2), <code>da</code> (1), <code>con</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>a</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (4), <code>a</code> (1), <code>da</code> (1), <code>in</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (4), <code>a</code> (2), <code>contro</code> (1), <code>con</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (1), <code>fino</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>5</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>a</code> (2), <code>quale</code> (1), <code>di</code> (1), <code>durante</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>12</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>de</code> (8), <code>a</code> (2), <code>per</code> (1), <code>sens</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>3</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>de</code> (2), <code>prop</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>10</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>de</code> (3), <code>seguien</code> (1), <code>de-</code> (1), <code>a-</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1,639</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>a</code> (588), <code>de</code> (434), <code>em</code> (253), <code>com</code> (194)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>300</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>de</code> (121), <code>a</code> (89), <code>com</code> (41), <code>em</code> (25)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>14</strong></td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt" style="text-align:left;"><code>de</code> (9), <code>em</code> (2), <code>a</code> (2), <code>até</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>104</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>de_</code> (64), <code>a</code> (9), <code>de</code> (9), <code>em_</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>11</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>a</code> (9), <code>sobre</code> (1), <code>de</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>3</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>de</code> (1), <code>em</code> (1), <code>com</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>423</strong></td>
<td class="lang-ro"><strong>37,212</strong></td>
<td class="lang-ro" style="text-align:left;"><code>pe</code> (383), <code>de</code> (19), <code>din</code> (5), <code>în</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>52</strong></td>
<td class="lang-ro"><strong>28,442</strong></td>
<td class="lang-ro" style="text-align:left;"><code>pe</code> (39), <code>de</code> (5), <code>în</code> (4), <code>la</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>85</strong></td>
<td class="lang-ro"><strong>116,747</strong></td>
<td class="lang-ro" style="text-align:left;"><code>de</code> (25), <code>pe</code> (19), <code>cu</code> (9), <code>la</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>3</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>in</code> (1), <code>su</code> (1), <code>de</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>2</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>a</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>2,436</strong></td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>a</code> (2,409), <code>de</code> (22), <code>con</code> (3), <code>en</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>1,152</strong></td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>a</code> (1,141), <code>de</code> (6), <code>alrededor</code> (1), <code>hasta</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>25</strong></td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>a</code> (15), <code>de</code> (8), <code>según</code> (1), <code>do</code> (1)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (13 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s2`): En aquest temps , el Palau ha acollit 13 activitats diverses , a banda de els certàmens firals de gran format , algunes de les quals no s' han **obert** **a** el **públic** .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s8`): … la Defensoría de el Pueblo para evitar que el Congresillo **designe** " a dedo " mañana , viernes , **a** la nueva **directiva** de el Consejo …
- **`fr-GSD`** (`fr-ud-dev_00056`): La junk-food rend **aussi** accro **que** les **drogues** dures !
- **`gl-TreeGal`** (`95`): … necesidade de unir se , " como factor necesario para **derrotar** **a** **Fraga** " .
- **`it-ISDT`** (`isst_tanl-2664`): Non c' è reato " , sorride De Maio che quest' anno tra sacro e profano ha **avuto** un bel **da** **fare** .
- **`pt-Bosque`** (`CF876-7`): 1) o esgotamento de o modelo **baseado** **em** a **intervenção** de o Estado -- proteção contra a competição externa , regimes especiais …
- **`ro-RRT`** (`dev-7`): … prezentul , în care caz nu l- ar mai fi **ascultat** nimeni **pe** **el** , ori avea să fie altfel decât prezentul , așa că demersul …
- **`oc-TTB`** (`Wiki_Tambornet_languedocien.conllu.s33`): La mandolina s' utiliza pas que per l' engatjament e per **permetre** **a** la **pelòta** d' anar pus luènh pus aisidament e per li balhar un efièch .
- **`sc-ContSar`** (`NEW-casteddu-wiki-21`): **Pigada** de is austrianus **in** su **1708** e torrada a cunchistai de is spanniolus in su 1717 , est assinnada cun totu sa Sardinnia a su Duca de Savòia in su 1720 .
- **`scn-STB`** (`amarasapi_44`): Nardu **ajutau** **a** **Giuvannuzza** a scìnniri e nun fìciru mancu na vintina di passi ca na màchina famigghiari si parchijau davanzi a iḍḍi a l' autra banna di la strata .
- **`fro-ALTM`** (`1314_Atir_1_1_32_1_1`): … , l' en doit savoir que , se tel homme **baille** de son fieu **a** **louage** a terme et il muert , tout ira en la …
- **`frm-ALTM`** (`1425_Style_1_4_1_1_8`): … le dit querellant pourra dire qu' il ne veult point **faire** **d'** **amende** , et que il requiert une loy ; laquelle le viconte se c' …
- **`pro-CronOc`** (`13th_Lagrasse_1521`): E , domentre que **parlavon** **d'** aquestas **paraulas** entre ssi , Falco de Montesclayre , e l' avesque de Carcassona …

</details>

</details>
