# 2.1. Nominals

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Annotation guidelines · [UD General Guideline ↗](https://universaldependencies.org/u/overview/nominal-syntax.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a></li><li><a href="#/grew-results/q17-dom-and-nominal-case">17. Differential Object Marking (DOM) &amp; nominal Case</a></li></ul></div>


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

* Nominal words ([`NOUN`](https://universaldependencies.org/languages/ca/pos/NOUN), [`PROPN`](https://universaldependencies.org/u/pos/PROPN.html) and [`PRON`](https://universaldependencies.org/u/pos/PRON.html)) have an inherent [`Gender`](https://universaldependencies.org/u/feat/Gender.html) feature with one of two values: `Masc` or `Fem`.
  * The following parts of speech inflect for `Gender` because they must agree with nouns: [`ADJ`](https://universaldependencies.org/languages/ca/pos/ADJ), [`DET`](https://universaldependencies.org/u/pos/DET.html).
    Only a subset of adjectives can inflect for gender. A large group of adjectives (e.g. _firal_ “fair” or _gran_ “big”)
    have just one form regardless of the gender of the modified noun. These adjectives have the
    gender feature empty.
* The two values of the [`Number`](https://universaldependencies.org/u/feat/Number.html) feature are `Sing` and `Plur`. The following parts of speech inflect for number:
  [`NOUN`](https://universaldependencies.org/languages/ca/pos/NOUN), [`PROPN`](https://universaldependencies.org/u/pos/PROPN.html), [`PRON`](https://universaldependencies.org/u/pos/PRON.html), [`ADJ`](https://universaldependencies.org/languages/ca/pos/ADJ), [`DET`](https://universaldependencies.org/u/pos/DET.html), [`VERB`](https://universaldependencies.org/u/pos/VERB.html), [`AUX`](https://universaldependencies.org/u/pos/AUX.html) (finite and participles).
* [`Case`](https://universaldependencies.org/u/feat/Case.html) has three possible values: `Nom`, `Dat`, `Acc`.
  It occurs only with personal pronouns ([`PRON`](https://universaldependencies.org/u/pos/PRON.html)).
  The “case” (i.e., role w.r.t. predicates or other phrases) of other nominals is expressed using prepositions, not morphologically.
* [`Definite`](https://universaldependencies.org/u/feat/Definite.html) has 2 values: `Ind`, `Def`. It is used to distinguish the indefinite and definite articles ([`DET`](https://universaldependencies.org/u/pos/DET.html)).

**Source: `index.md` — Pronouns, Determiners, Quantifiers** ([open full Catalan docs](/languages/ca/))

* [`PronType`](https://universaldependencies.org/u/feat/PronType.html) is used with pronouns ([`PRON`](https://universaldependencies.org/u/pos/PRON.html)) and determiners ([`DET`](https://universaldependencies.org/u/pos/DET.html)).
* [`NumType`](https://universaldependencies.org/u/feat/NumType.html) is used with numerals ([`NUM`](https://universaldependencies.org/u/pos/NUM.html)), adjectives ([`ADJ`](https://universaldependencies.org/languages/ca/pos/ADJ)) and determiners ([`DET`](https://universaldependencies.org/u/pos/DET.html)).
* `NumForm` is used with numerals ([`NUM`](https://universaldependencies.org/u/pos/NUM.html)) and adjectives ([`ADJ`](https://universaldependencies.org/languages/ca/pos/ADJ)).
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

* Nominal words ([`NOUN`](https://universaldependencies.org/languages/es/pos/NOUN), [`PROPN`](https://universaldependencies.org/languages/es/pos/PROPN) and [`PRON`](https://universaldependencies.org/languages/es/pos/PRON)) have an inherent [`Gender`](https://universaldependencies.org/languages/es/feat/Gender) feature with one of two values: `Masc` or `Fem`.
  * The following parts of speech inflect for `Gender` because they must agree with nouns: [`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ), [`DET`](https://universaldependencies.org/languages/es/pos/DET).
    Only a subset of adjectives can inflect for gender, with the suffix _-o_ indicating the masculine
    and _-a_ the feminine. A large group of adjectives (e.g. _grande_ “big” or _feliz_ “happy”)
    have just one form regardless of the gender of the modified noun. These adjectives have the
    gender feature empty.
* The two values of the [`Number`](https://universaldependencies.org/languages/es/feat/Number) feature are `Sing` and `Plur`. The following parts of speech inflect for number:
  [`NOUN`](https://universaldependencies.org/languages/es/pos/NOUN), [`PROPN`](https://universaldependencies.org/languages/es/pos/PROPN), [`PRON`](https://universaldependencies.org/languages/es/pos/PRON), [`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ), [`DET`](https://universaldependencies.org/languages/es/pos/DET), [`VERB`](https://universaldependencies.org/languages/es/pos/VERB), [`AUX`](https://universaldependencies.org/languages/es/pos/AUX_) (finite and participles).
* [`Case`](https://universaldependencies.org/languages/es/feat/Case) has 4 possible values: `Nom`, `Dat`, `Acc`, `Com`.
  It occurs only with personal pronouns ([`PRON`](https://universaldependencies.org/languages/es/pos/PRON)).
  The “case” (i.e., role w.r.t. predicates or other phrases) of other nominals is expressed using prepositions, not morphologically.
* [`Definite`](https://universaldependencies.org/languages/es/feat/Definite) has 2 values: `Ind`, `Def`. It is used to distinguish the indefinite and definite articles ([`DET`](https://universaldependencies.org/languages/es/pos/DET)).

**Source: `index.md` — Pronouns, Determiners, Quantifiers** ([open full Spanish docs](/languages/es/))

* [`PronType`](https://universaldependencies.org/languages/es/feat/PronType) is used with pronouns ([`PRON`](https://universaldependencies.org/languages/es/pos/PRON)) and determiners ([`DET`](https://universaldependencies.org/languages/es/pos/DET)).
* [`NumType`](https://universaldependencies.org/languages/es/feat/NumType) is used with numerals ([`NUM`](https://universaldependencies.org/languages/es/pos/NUM)), adjectives ([`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ)) and determiners ([`DET`](https://universaldependencies.org/languages/es/pos/DET)).
* [`NumForm`](https://universaldependencies.org/languages/es/feat/NumForm) is used with numerals ([`NUM`](https://universaldependencies.org/languages/es/pos/NUM)) and adjectives ([`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ)).
* The [`Poss`](https://universaldependencies.org/languages/es/feat/Poss) feature marks possessive personal determiners (e.g. _mi_ “my”),
  possessive personal pronouns (e.g. _mío_ “mine”), and
  possessive interrogative or relative determiners (e.g. _cuyo_ “whose”).
* The [`Reflex`](https://universaldependencies.org/languages/es/feat/Reflex) feature is always used together with `PronType=Prs` and it marks reflexive pronouns _(me, te, se, nos, os)._
  Note that their forms in the first and second person are ambiguous with irreflexive accusative forms, and the `Reflex` feature
  must be decided by context.
* [`Person`](https://universaldependencies.org/languages/es/feat/Person) is a lexical feature of personal pronouns ([`PRON`](https://universaldependencies.org/languages/es/pos/PRON)) and has three values, `1`, `2` and `3`.
  With personal possessive determiners ([`DET`](https://universaldependencies.org/languages/es/pos/DET)), the feature actually encodes the person of the possessor.
  Person is not marked on other types of pronouns and on nouns, although they can be almost always interpreted as the 3rd person.
  * As a cross-reference to subject, person is also marked on finite verbs ([`VERB`](https://universaldependencies.org/languages/es/pos/VERB), [`AUX`](https://universaldependencies.org/languages/es/pos/AUX_)).
* The [`Polite`](https://universaldependencies.org/languages/es/feat/Polite) feature distinguishes informal second-person pronouns (_tú, vosotros,_ `Polite=Infm`)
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

* Nominal words ([`NOUN`](https://universaldependencies.org/languages/fr/pos/NOUN), [`PROPN`](https://universaldependencies.org/languages/fr/pos/PROPN) and [`PRON`](https://universaldependencies.org/languages/fr/pos/PRON)) have an inherent [`Gender`](https://universaldependencies.org/languages/fr/feat/Gender) feature with one of two values: `Masc` or `Fem`.
* The two values of the [`Number`](https://universaldependencies.org/languages/fr/feat/Number) feature are `Sing` and `Plur`. The following parts of speech inflect for number:
  [`NOUN`](https://universaldependencies.org/languages/fr/pos/NOUN), [`PROPN`](https://universaldependencies.org/languages/fr/pos/PROPN), [`PRON`](https://universaldependencies.org/languages/fr/pos/PRON), [`ADJ`](https://universaldependencies.org/languages/fr/pos/ADJ), [`DET`](https://universaldependencies.org/languages/fr/pos/DET), [`VERB`](https://universaldependencies.org/languages/fr/pos/VERB), [`AUX`](https://universaldependencies.org/languages/fr/pos/AUX_) (finite and participles).
* [`Case`](https://universaldependencies.org/u/feat/Case.html) has 4 possible values: `Nom`, `Dat`, `Acc`, `Com`.
  It occurs only with personal pronouns ([`PRON`](https://universaldependencies.org/languages/fr/pos/PRON)).
  The “case” (i.e., role w.r.t. predicates or other phrases) of other nominals is expressed using prepositions, not morphologically.
* [`Definite`](https://universaldependencies.org/languages/fr/feat/Definite) has 2 values: `Ind`, `Def`. It is used to distinguish the indefinite and definite articles ([`DET`](https://universaldependencies.org/languages/fr/pos/DET)).

**Source: `index.md` — Pronouns, Determiners, Quantifiers** ([open full French docs](/languages/fr/))

- [`PronType`](https://universaldependencies.org/languages/fr/feat/PronType) is used with pronouns ([`PRON`](https://universaldependencies.org/languages/fr/pos/PRON)) and determiners ([`DET`](https://universaldependencies.org/languages/fr/pos/DET)).
- [`NumType`](https://universaldependencies.org/languages/fr/feat/NumType) is used with numerals ([`NUM`](https://universaldependencies.org/languages/fr/pos/NUM)) and adjectives ([`ADJ`](https://universaldependencies.org/languages/fr/pos/ADJ)).
- The `Poss=Yes` feature marks possessive personal determiners (e.g. _mon_ “my”),
- The `Reflex=Yes` feature is always used on [`PRON`](https://universaldependencies.org/languages/fr/pos/PRON) together with `PronType=Prs` and it marks reflexive pronouns (_me_, _te_, _se_, _nous_, _vous_).
- [`Person`](https://universaldependencies.org/languages/fr/feat/Person) is a lexical feature of personal pronouns ([`PRON`](https://universaldependencies.org/languages/fr/pos/PRON)) and has three values, `1`, `2` and `3`.
  Person is not marked on other types of pronouns and on nouns, although they can be almost always interpreted as the 3rd person.
  - As a cross-reference to subject, person is also marked on finite verbs ([`VERB`](https://universaldependencies.org/languages/fr/pos/VERB), [`AUX`](https://universaldependencies.org/languages/fr/pos/AUX_)).
- [layered features](https://universaldependencies.org/u/overview/feat-layers.html) [Number[psor]]() and [Person[psor]]() are used on possessive personal determiners to indicate possessor related features.

Note that since version 2.17, the four treebanks built from SUD (GSD, Sequoia, ParisStories and Rhapsodie) use a more detailed feature system: 
 - `Number[cxtx]` and `Gender[cxtx]` when the corresponding feature is not morphologically marked but can be inferred from the context.
 - `Number[lex]` and `Gender[lex]` when the corresponding feature is lexical and not morphological , such as the [`Gender`](https://universaldependencies.org/languages/fr/feat/Gender) of nouns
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
* [`Strength`](https://universaldependencies.org/languages/ro/feat/Strength) distinguishes strong (independent) and weak (clitic) forms of personal pronouns.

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
