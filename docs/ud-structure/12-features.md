# 3.2. Features

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Documentation of tags, features and relations · [UD General Guideline ↗](https://universaldependencies.org/u/feat/index.html)
> **Specific pages comparison:** [Page-by-Page Features Recap (33 features) →](/ud-structure/recap/feat)


<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q03-clitic-features">03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)</a></li><li><a href="#/grew-results/q06-negation-polarity">06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)</a></li><li><a href="#/grew-results/q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a></li><li><a href="#/grew-results/q12-comparatives-and-degree">12. Comparative constructions (advcl:cmp &amp; Degree=Cmp|Sup|Abs)</a></li><li><a href="#/grew-results/q17-dom-and-nominal-case">17. Differential Object Marking (DOM) &amp; nominal Case</a></li><li><a href="#/grew-results/q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a></li></ul></div>


## 1. UD General Reference

> UD defines a universal inventory of lexical and inflectional features (`u/feat/index.html`). Language-specific features are permitted when needed, but must be documented in `feat/*.md` and harmonized where languages share the same grammatical category.

Official UD page: [https://universaldependencies.org/u/feat/index.html](https://universaldependencies.org/u/feat/index.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 14/14 curated varieties** · Covered by all 14 curated varieties.

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Morphology › Nominal Features`, `Morphology › Degree and Polarity`, `Morphology › Verbal Features`, `Morphology › Pronouns, Determiners, Quantifiers`, `Morphology › Other Features` | — | — | 584 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Morphology › Nominal Features`, `Morphology › Degree and Polarity`, `Morphology › Verbal Features`, `Morphology › Pronouns, Determiners, Quantifiers`, `Morphology › Other Features` | — | [21 `feat/`](/languages/es/feat/) | 669 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Morphology › Nominal Features`, `Morphology › Polarity`, `Morphology › Verbal Features`, `Morphology › Pronouns, Determiners, Quantifiers` | — | [16 `feat/`](/languages/fr/feat/) | 431 | [Docs](/languages/fr/) |
| ✓ **Galician** | `gl` | Tier 1 | `Morphology › Features` | — | [1 `feat/`](/languages/gl/feat/) | 144 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | `Morphology › Features` | — | [15 `feat/`](/languages/it/feat/) | 153 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | `Morphology › Features` | — | [7 `feat/`](/languages/pt/feat/) | 33 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Morphology › Nominal Features`, `Morphology › Degree and Polarity`, `Morphology › Verbal Features`, `Morphology › Pronouns, Determiners, Quantifiers`, `Morphology › Other Features` | — | [5 `feat/`](/languages/ro/feat/) | 614 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | `Morphology › Features` | — | [2 `feat/`](/languages/lij/feat/) | 79 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | `Morphology › Features` | — | — | 30 | [Docs](/languages/oc/) |
| ✓ **Sardinian** | `sc` | Tier 2 | `Morphology › Features` | — | [1 `feat/`](/languages/sc/feat/) | 186 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | `Morphology › Features` | — | [1 `feat/`](/languages/scn/feat/) | 107 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | — | — | [1 `feat/`](/languages/fro/feat/) | 0 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | `Morphology › Features` | — | — | 157 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | `Morphology › Features` | — | — | 97 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/12-features.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/12-features.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (14 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 631 words</summary>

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

**Source: `index.md` — Degree and Polarity** ([open full Catalan docs](/languages/ca/))

* [`Degree`](https://universaldependencies.org/u/feat/Degree.html) applies to adjectives ([`ADJ`](https://universaldependencies.org/languages/ca/pos/ADJ)) and adverbs ([`ADV`](https://universaldependencies.org/languages/ca/pos/ADV)) and has one of three possible values: `Pos`, `Cmp`, `Abs`.
  The absolute superlative is marked morphologically on adjectives.
  Otherwise, the comparative and superlative of most adjectives is formed periphrastically,
  and `Degree=Cmp` is only used with a few irregular forms.
* [`Polarity`](https://universaldependencies.org/u/feat/Polarity.html) is used to mark the negative particle _no,_ i.e., only the `Neg` value is used.

**Source: `index.md` — Verbal Features** ([open full Catalan docs](/languages/ca/))

* Finite verbs always have one of four values of [`Mood`](https://universaldependencies.org/u/feat/Mood.html): `Ind`, `Imp`, `Sub` and `Cnd`.
* Finite verbs can have one of four values of [`Tense`](https://universaldependencies.org/u/feat/Tense.html): `Past`, `Imp`, `Pres`, `Fut`.
  * Imperative and conditional forms do not have the `Tense` feature.
    (In Catalan grammar, the conditional is itself often classified as a tense.
    However, it is a mood in Universal Dependencies.)
  * The `Tense` feature is also used with the past participles (_venido_ “come”).
* The [`Aspect`](https://universaldependencies.org/u/feat/Aspect.html) feature is currently not used in Catalan.
  It is not needed for the imperfect past tense because UD has the special value `Tense=Imp`.
  And it is not needed for the perfect tenses because they are constructed periphrastically.
* The [`Voice`](https://universaldependencies.org/u/feat/Voice.html) feature is not used in Catalan because the passive voice is expressed periphrastically.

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

**Source: `index.md` — Other Features** ([open full Catalan docs](/languages/ca/))

* The following universal features are not used in Catalan: [`Animacy`](https://universaldependencies.org/u/feat/Animacy.html), [`Evident`](https://universaldependencies.org/u/feat/Evident.html).

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 741 words</summary>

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

**Source: `index.md` — Degree and Polarity** ([open full Spanish docs](/languages/es/))

* [`Degree`](https://universaldependencies.org/languages/es/feat/Degree) applies to adjectives ([`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ)) and adverbs ([`ADV`](https://universaldependencies.org/languages/es/pos/ADV)) and has one of three possible values: `Pos`, `Cmp`, `Abs`.
  The absolute superlative is marked morphologically on adjectives.
  Otherwise, the comparative and superlative of most adjectives is formed periphrastically,
  and `Degree=Cmp` is only used with a few irregular forms.
* [`Polarity`](https://universaldependencies.org/languages/es/feat/Polarity) is used to mark the negative particle _no,_ i.e., only the `Neg` value is used.

**Source: `index.md` — Verbal Features** ([open full Spanish docs](/languages/es/))

* Infinitives have only the `VerbForm=Inf` feature.
* Finite verbs always have one of four values of [`Mood`](https://universaldependencies.org/languages/es/feat/Mood): `Ind`, `Imp`, `Sub` and `Cnd`.
* Finite verbs can have one of four values of [`Tense`](https://universaldependencies.org/languages/es/feat/Tense): `Past`, `Imp`, `Pres`, `Fut`.
  * Imperative and conditional forms do not have the `Tense` feature.
    (In Spanish grammar, the conditional is itself often classified as a tense.
    However, it is a mood in Universal Dependencies.)
  * The `Tense` feature is also used with the past participles (_venido_ “come”).
* The [`Aspect`](https://universaldependencies.org/u/feat/Aspect.html) feature is currently not used in Spanish.
  It is not needed for the imperfect past tense because UD has the special value `Tense=Imp`.
  And it is not needed for the perfect tenses because they are constructed periphrastically.
* The [`Voice`](https://universaldependencies.org/u/feat/Voice.html) feature is not used in Spanish because the passive voice is expressed periphrastically.
* Gerunds have only the `VerbForm=Ger` feature. They do not inflect for gender or number; the suffix is always _-ndo_.
* Participles have `VerbForm=Part`, `Tense=Past`, [`Gender`](https://universaldependencies.org/languages/es/feat/Gender) (`Masc` or `Fem`), and [`Number`](https://universaldependencies.org/languages/es/feat/Number) (`Sing` or `Plur`).
  The gender and number is annotated also in periphrastic perfect constructions, where the form is obligatorily masculine singular.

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

**Source: `index.md` — Other Features** ([open full Spanish docs](/languages/es/))

* The following universal features are not used in Spanish: [`Animacy`](https://universaldependencies.org/u/feat/Animacy.html), [`Evident`](https://universaldependencies.org/u/feat/Evident.html).

**Dedicated `feat/` pages (21)**: [`Case`](/languages/es/feat/Case), [`Definite`](/languages/es/feat/Definite), [`Degree`](/languages/es/feat/Degree), [`Foreign`](/languages/es/feat/Foreign), [`Gender`](/languages/es/feat/Gender), [`Mood`](/languages/es/feat/Mood), [`NumForm`](/languages/es/feat/NumForm), [`NumType`](/languages/es/feat/NumType), [`Number:psor`](/languages/es/feat/Number-psor), [`Number`](/languages/es/feat/Number), [`Person`](/languages/es/feat/Person), [`Polarity`](/languages/es/feat/Polarity), [`Polite`](/languages/es/feat/Polite), [`Poss`](/languages/es/feat/Poss), [`PrepCase`](/languages/es/feat/PrepCase), [`PronType`](/languages/es/feat/PronType), [`PunctSide`](/languages/es/feat/PunctSide), [`PunctType`](/languages/es/feat/PunctType), [`Reflex`](/languages/es/feat/Reflex), [`Tense`](/languages/es/feat/Tense), [`VerbForm`](/languages/es/feat/VerbForm)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 487 words</summary>

**Source: `index.md` — Nominal Features** ([open full French docs](/languages/fr/))

* Nominal words ([`NOUN`](https://universaldependencies.org/languages/fr/pos/NOUN), [`PROPN`](https://universaldependencies.org/languages/fr/pos/PROPN) and [`PRON`](https://universaldependencies.org/languages/fr/pos/PRON)) have an inherent [`Gender`](https://universaldependencies.org/languages/fr/feat/Gender) feature with one of two values: `Masc` or `Fem`.
* The two values of the [`Number`](https://universaldependencies.org/languages/fr/feat/Number) feature are `Sing` and `Plur`. The following parts of speech inflect for number:
  [`NOUN`](https://universaldependencies.org/languages/fr/pos/NOUN), [`PROPN`](https://universaldependencies.org/languages/fr/pos/PROPN), [`PRON`](https://universaldependencies.org/languages/fr/pos/PRON), [`ADJ`](https://universaldependencies.org/languages/fr/pos/ADJ), [`DET`](https://universaldependencies.org/languages/fr/pos/DET), [`VERB`](https://universaldependencies.org/languages/fr/pos/VERB), [`AUX`](https://universaldependencies.org/languages/fr/pos/AUX_) (finite and participles).
* [`Case`](https://universaldependencies.org/u/feat/Case.html) has 4 possible values: `Nom`, `Dat`, `Acc`, `Com`.
  It occurs only with personal pronouns ([`PRON`](https://universaldependencies.org/languages/fr/pos/PRON)).
  The “case” (i.e., role w.r.t. predicates or other phrases) of other nominals is expressed using prepositions, not morphologically.
* [`Definite`](https://universaldependencies.org/languages/fr/feat/Definite) has 2 values: `Ind`, `Def`. It is used to distinguish the indefinite and definite articles ([`DET`](https://universaldependencies.org/languages/fr/pos/DET)).

**Source: `index.md` — Polarity** ([open full French docs](/languages/fr/))

- [`Polarity`](https://universaldependencies.org/languages/fr/feat/Polarity) is used only with the `Neg` value to mark the negative adverbs _ne_, _pas_, _plus_, _jamais_.

**Source: `index.md` — Verbal Features** ([open full French docs](/languages/fr/))

- Infinitives only have the `VerbForm=Inf` feature.
- Finite verbs always have one of the four values of [`Mood`](https://universaldependencies.org/languages/fr/feat/Mood): `Ind`, `Imp`, `Sub` and `Cnd`.
- Finite verbs can have one of four values of [`Tense`](https://universaldependencies.org/languages/fr/feat/Tense): `Past`, `Imp`, `Pres`, `Fut`.
- Past participles have `VerbForm=Part`, `Tense=Past`, [`Gender`](https://universaldependencies.org/languages/fr/feat/Gender) (`Masc` or `Fem`), and [`Number`](https://universaldependencies.org/languages/fr/feat/Number) (`Sing` or `Plur`).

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

**Dedicated `feat/` pages (16)**: [`Definite`](/languages/fr/feat/Definite), [`Emph`](/languages/fr/feat/Emph), [`ExtPos`](/languages/fr/feat/ExtPos), [`Gender`](/languages/fr/feat/Gender), [`Mood`](/languages/fr/feat/Mood), [`NumType`](/languages/fr/feat/NumType), [`Number:psor`](/languages/fr/feat/Number-psor), [`Number`](/languages/fr/feat/Number), [`Person:psor`](/languages/fr/feat/Person-psor), [`Person`](/languages/fr/feat/Person), [`Polarity`](/languages/fr/feat/Polarity), [`PronType`](/languages/fr/feat/PronType), [`Reflex`](/languages/fr/feat/Reflex), [`Tense`](/languages/fr/feat/Tense), [`VerbForm`](/languages/fr/feat/VerbForm), [`Voice`](/languages/fr/feat/Voice)

</details>

<details>
<summary><strong>Galician (<code>gl</code>)</strong> — 157 words</summary>

**Source: `index.md` — Features** ([open full Galician docs](/languages/gl/))

* In Galician, nouns and adjectives inflect for gender and number, and they agree with respect to these features. Determiners also agree with numbers in gender and number.
* Verb forms may be finite, gerund, participle or infinitive.
  * Both finite and infinitive verbs may inflect for number and for person.
  * Participles inflect for gender and number.
  * Finite forms also inflect for tense and mood.
* Morphological information is currently encoded as follows:
  * Galician-CTG treebank contains morphological information in the XPOS field provided by [FreeLing](http://universaldependencies.org/tagset-conversion/pt-freeling-uposf.html).
  * Galician-TreeGal and Galician-PUD include the morphological features following the UD guidelines.
* Besides universal features, Galician-TreeGal uses a language-specific feature:
  * [Clitic](https://github.com/UniversalDependencies/docs/blob/pages-source/_gl/feat/Clitic.md): `Clitic=Yes` refers to clitic pronouns that depend phonologically on a verb. They may be enclitic (_Quéro<b>te</b>_) or proclitic (_Non <b>te</b> quero_).

For more information, see the README file of each Galician UD treebank.

**Dedicated `feat/` pages (1)**: [`Clitic`](/languages/gl/feat/Clitic)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 160 words</summary>

**Source: `index.md` — Features** ([open full Italian docs](/languages/it/))

* Nouns have inherent [`Gender`](https://universaldependencies.org/languages/it/feat/Gender) (Masc or Fem) and inflect for [`Number`](https://universaldependencies.org/languages/it/feat/Number) (Sing or Plur).
* Verbs inflect for [`Mood`](https://universaldependencies.org/languages/it/feat/Mood) (indicative, imperative, conditional, subjunctive); for [`Tense`](https://universaldependencies.org/languages/it/feat/Tense) (past, present, future or imperfect). There are three types of nonfinite forms: infinitives, participles (present and past), and gerund [`VerbForm`](https://universaldependencies.org/languages/it/feat/VerbForm).
* Adjectives agree with nouns (in both attributive and predicate position) with respect to the features [`Gender`](https://universaldependencies.org/languages/it/feat/Gender) and [`Number`](https://universaldependencies.org/languages/it/feat/Number). In addition, many adjectives inflect for [`Degree`](https://universaldependencies.org/languages/it/feat/Degree) (comparative and superlative).
* Adverbs inflect only for [`Degree`](https://universaldependencies.org/languages/it/feat/Degree).
* Pronouns, determiners, pronominal numerals (quantifiers) and pronominal adverbs may be further specified by the [`PronType`](https://universaldependencies.org/languages/it/feat/PronType) feature. The boolean feature [`Reflex`](https://universaldependencies.org/languages/it/feat/Reflex) applies to reflexive pronouns. The value [`Clitic`](https://universaldependencies.org/languages/it/feat/Clitic) is used for marking clitic pronouns;
* Determiners agree with nouns in the same way as adjectives. They can be definite or indefinite [`Definite`](https://universaldependencies.org/languages/it/feat/Definite).

**Dedicated `feat/` pages (15)**: [`Clitic`](/languages/it/feat/Clitic), [`Definite`](/languages/it/feat/Definite), [`Degree`](/languages/it/feat/Degree), [`ExtPos`](/languages/it/feat/ExtPos), [`Foreign`](/languages/it/feat/Foreign), [`Gender`](/languages/it/feat/Gender), [`Mood`](/languages/it/feat/Mood), [`NumType`](/languages/it/feat/NumType), [`Number`](/languages/it/feat/Number), [`Person`](/languages/it/feat/Person), [`Poss`](/languages/it/feat/Poss), [`PronType`](/languages/it/feat/PronType), [`Reflex`](/languages/it/feat/Reflex), [`Tense`](/languages/it/feat/Tense), [`VerbForm`](/languages/it/feat/VerbForm)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 52 words</summary>

**Source: `index.md` — Features** ([open full Portuguese docs](/languages/pt/))

Morphological features are included in all corpora, partially in some cases. In some corpora these are added automatically using [MorphoBr](https://github.com/LR-POR/MorphoBr) and in some cases supplemented using information from other annotation layers (e.g. Bosque).

**Dedicated `feat/` pages (7)**: [`Case`](/languages/pt/feat/Case), [`Definite`](/languages/pt/feat/Definite), [`Degree`](/languages/pt/feat/Degree), [`ExtPos`](/languages/pt/feat/ExtPos), [`Gender`](/languages/pt/feat/Gender), [`Number`](/languages/pt/feat/Number), [`Person`](/languages/pt/feat/Person)

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 670 words</summary>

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

**Source: `index.md` — Degree and Polarity** ([open full Romanian docs](/languages/ro/))

* Degree applies to adjectives (ADJ) and adverbs (ADV) and has (rarely, in RRT) one of three possible values: Pos, Cmp, Sup.
* Polarity has two values, Pos and Neg, and applies primarily to verbs (VERB, AUX), adjectives (ADJ) and adverbs (ADV) that can be negated using the paricle “nu”, the ADV “nici” (or the morpheme “ne-” in nonstandard treebank).
  * The Polarity feature is not used with pronouns and determiners, although there is a subset of negative pronouns and determiners. The PronType=Neg feature is used there instead.

**Source: `index.md` — Verbal Features** ([open full Romanian docs](/languages/ro/))

* Finite verbs always have one of three values of Mood: Ind, Imp or Subj.
* Verbs in the indicative mood have one of four values of Tense: Past simple, Pres, Imperfect, Pluperfect.
* The future are distinguished analytically.
* Imperative forms do not have the Tense feature
* Past and present conditionals are distinguished analytically; also the past subjunctive and the perfect future).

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

**Source: `index.md` — Other Features** ([open full Romanian docs](/languages/ro/))

* Besides the layered features listed above, there are several other language-specific features:
  * [`Compound`](https://universaldependencies.org/languages/ro/feat/Compound) is a boolean feature that marks prepositions and conjunctions that can be
    etymologically explained as fusions of multiple words.
  * [`PartType`](https://universaldependencies.org/languages/ro/feat/PartType) distinguishes particles that mark the infinitive and those that mark the subjunctive.
  * [`Position`](https://universaldependencies.org/languages/ro/feat/Position) distinguishes prenominal and postnominal determiners.
  * [`Variant`](https://universaldependencies.org/languages/ro/feat/Variant)
    * `Variant=Long` distinguishes long forms of infinitives and negative imperatives in nonstandard Romanian.
    * `Variant=Short` distinguishes the words written with hyphen, whish loss some characters in RRT.

**Dedicated `feat/` pages (5)**: [`Compound`](/languages/ro/feat/Compound), [`PartType`](/languages/ro/feat/PartType), [`Position`](/languages/ro/feat/Position), [`Strength`](/languages/ro/feat/Strength), [`Variant`](/languages/ro/feat/Variant)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 93 words</summary>

**Source: `index.md` — Features** ([open full Ligurian docs](/languages/lij/))

* Nouns have [`Gender`](https://universaldependencies.org/u/feat/Gender.html) (`Masc` or `Fem`) and [`Number`](https://universaldependencies.org/u/feat/Number.html) (`Sing` or `Plur`). Adjectives, articles, and many pronouns show the same agreement features.
* Finite verbs bear `VerbForm=Fin`, [`Mood`](https://universaldependencies.org/u/feat/Mood.html), [`Person`](https://universaldependencies.org/u/feat/Person.html), and [`Number`](https://universaldependencies.org/u/feat/Number.html). Indicative and subjunctive forms also bear [`Tense`](https://universaldependencies.org/u/feat/Tense.html); conditionals (`Mood=Cnd`) and imperatives (`Mood=Imp`) do not.
* Infinitives carry `Tense=Pres|VerbForm=Inf`; gerunds carry `Tense=Pres|VerbForm=Ger`; and verbal past participles carry `Tense=Past|VerbForm=Part`.
* Positive degree is unmarked; see [`Degree`](https://universaldependencies.org/languages/lij/feat/Degree) for the other values.
* [`Style`](https://universaldependencies.org/languages/lij/feat/Style) marks expressive spellings (`Expr`) and vernacular forms (`Vrnc`).

**Dedicated `feat/` pages (2)**: [`Degree`](/languages/lij/feat/Degree), [`Style`](/languages/lij/feat/Style)

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 38 words</summary>

**Source: `index.md` — Features** ([open full Occitan docs](/languages/oc/))

Occitan displays number (singular and plural) and gender (masculin and feminine) marks on all members of the NP, and the finite verbs are marked for tense, person and number.

---

</details>

<details>
<summary><strong>Sardinian (<code>sc</code>)</strong> — 199 words</summary>

**Source: `index.md` — Features** ([open full Sardinian docs](/languages/sc/))

* Nouns are inflected for Gender (Masc or Fem) and Number (Sing or Plur).
* Main verbs and auxiliaries are inflected for Mood (indicative, imperative and subjunctive), Tense (present, imperfect and past), Person, and Number.
  * Past participle verbs are also inflected for gender.
* Adjectives (including possessives, except for the 3rd person plural, *issoro*), as well as the numerals *unu* and *duos/duus* agree with nouns for Gender and Number.
* The quantifiers *totu* (“all, every”), *donzi-dogni/cada* (“every”), and *carchi* (“some”) precede the noun and are invariable; likewise *meda* (“much, many”) is generally invariable, but it is preferably postposed.
* Adverbs and adjectives do not generally inflect for degree. The only exception of *mèzus/mèngius/mèllus* (all meaning both "better" and "best") and *peus/pejus* (all meaning both "worse" and "worst"). The suffix *-ìssimu* also exists, but is restricted to poetic language.
* Determiners agree with nouns in the same way as adjectives.
* Pronouns, determiners, quantifiers and pronominal adverbs may be further specified by the PronType feature. The Clitic feature is used for marking clitic pronouns, while the Poss feature is used for possessives (both adjectives and pronouns).

**Dedicated `feat/` pages (1)**: [`Clitic`](/languages/sc/feat/Clitic)

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 120 words</summary>

**Source: `index.md` — Features** ([open full Sicilian docs](/languages/scn/))

* NOUN is inflected for Gender (Masc or Fem) and Number (Sing or Plur).
* VERB is inflected for Mood, Tense, Person, Number:
  * Past participle verbs are also inflected for gender.
* ADJECTIVE agrees with nouns for Gender and Number. Adjectives can be invariant with respect to Gender and/or Number.
* DETERMINERS agree with nouns in the same way as adjectives. In Sicilian, some determiners can appear in the same form for multiple referents and be invariant for gender or number.
* Pronouns, determiners, quantifiers and pronominal adverbs may be further specified by the PronType feature. The value Clitic is used for marking clitic pronouns.

---

**Dedicated `feat/` pages (1)**: [`Clitic`](/languages/scn/feat/Clitic)

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 5 words</summary>

**Dedicated `feat/` pages (1)**: [`Morph`](/languages/fro/feat/Morph)

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 166 words</summary>

**Source: `index.md` — Features** ([open full Middle French docs](/languages/frm/))

* Morphological annotation is not complete yet. Features that were automatically derivable from the original CATTEX tags are included in the morphological features. Those includes ``PronType``, ``NumType``, ``Tense``, ``VerbForm``, ``Poss`` and ``Definite``. However, ``Number``, ``Gender`` and ``Person`` that are important features in Middle French are not yet annotated.

* In the [Middle French-ALTM](https://github.com/UniversalDependencies/UD_Middle_French-ALTM) treebank, verbs and auxiliaries are annotated in verb forms (VerbForm): Inf (infinitive), Fin (conjugated) and Part (participle). Congujated forms are annotated in Person (1, 2 or 3) and Number (Sing or Masc). Participles are annotated in Tense (Past or Present) Pronouns are annotated in type (PronType: Dem for demonstrative, Ind for indefinite, Prs for personal and Rel for relative). Reflexive and possessive pronouns are also tagged (Reflexive=Yes and Poss=Yes). Determiners are tagged using PronType (Art for article, Dem for demonstrative, Ind for indefinite); possessive determiners have Poss=Yes. Ordinal numerals (tagged as ADJ) bear the feature NumType=Ord, cardinal numerals (annotated as NUM) are tagged NumType=Card.

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 106 words</summary>

**Source: `index.md` — Features** ([open full Old Occitan docs](/languages/pro/))

In the CorAG treebank, finite verbs and auxiliaries are annotated in VerbForm - inifinitives, participles and conjugated forms (Inf, Part and Fin). Finite verbs are annotated in person and number (Person: 1, 2 or 3; Number: Sing or Plur). Annotation of finite verbs in Mood and Tense is underway. Participles are annotated in Tense (Pres, Past and Fut) and Number (Sing or Plur) and Gender (Masc or Fem).

Pronouns are annotated in type (PronType: Dem for demonstrative, Ind for indefinite, Prs for personal and Rel for relative). Reflexive and possessive pronouns are also tagged (Reflexive=Yes and Poss=Yes).

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/12-features.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/12-features.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat">Dedicated <code>feat/*.md</code> page count</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">27 universal features</td>
<td class="lang-ca lang-sep">0</td>
<td class="lang-es">21</td>
<td class="lang-fr">16</td>
<td class="lang-gl">1</td>
<td class="lang-it">15</td>
<td class="lang-pt">7</td>
<td class="lang-ro">5</td>
<td class="lang-lij">2</td>
<td class="lang-oc">0</td>
<td class="lang-sc">1</td>
<td class="lang-scn">1</td>
<td class="lang-fro">1</td>
<td class="lang-frm">0</td>
<td class="lang-pro">0</td>
</tr>
<tr>
<td class="col-feat">Clitic pronoun feature encoding (4-way split!)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">No universal <code>Clitic</code> feature</td>
<td class="lang-ca lang-sep"><code>PrepCase=Npr|Pre</code> (in data)</td>
<td class="lang-es"><code>PrepCase=Npr|Pre</code> (<code>feat/PrepCase.md</code>)</td>
<td class="lang-fr">Unmarked</td>
<td class="lang-gl"><code>Clitic=Yes</code> (<code>TreeGal</code>/<code>PUD</code> only)</td>
<td class="lang-it"><code>Clitic=Yes</code></td>
<td class="lang-pt">Unmarked</td>
<td class="lang-ro"><code>Strength=Weak|Strong</code> + <code>Variant=Short</code></td>
<td class="lang-lij">Unmarked</td>
<td class="lang-oc">Unmarked</td>
<td class="lang-sc"><code>Clitic=Yes</code> (<code>feat/Clitic.md</code>)</td>
<td class="lang-scn"><code>Clitic=Yes</code> (blank page, used in data)</td>
<td class="lang-fro">Unmarked</td>
<td class="lang-frm">Unmarked</td>
<td class="lang-pro">Unmarked</td>
</tr>
<tr>
<td class="col-feat">Language-specific (non-universal) features</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Permitted when documented</td>
<td class="lang-ca lang-sep">None documented</td>
<td class="lang-es"><code>NumForm</code>, <code>PrepCase</code>, <code>PunctSide</code>, <code>PunctType</code></td>
<td class="lang-fr"><code>Emph</code></td>
<td class="lang-gl"><code>Clitic</code></td>
<td class="lang-it"><code>Clitic</code></td>
<td class="lang-pt">None documented</td>
<td class="lang-ro"><code>Compound</code>, <code>PartType</code>, <code>Position</code>, <code>Strength</code>, <code>Variant</code></td>
<td class="lang-lij"><code>Style</code> (new in v2.19)</td>
<td class="lang-oc">None documented</td>
<td class="lang-sc"><code>Clitic</code></td>
<td class="lang-scn"><code>Clitic</code></td>
<td class="lang-fro"><code>Morph=VFin/VInf/VPar</code></td>
<td class="lang-frm">None documented</td>
<td class="lang-pro">None documented</td>
</tr>
<tr>
<td class="col-feat"><code>Aspect</code> &amp; <code>Voice</code> features</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Universal verbal features</td>
<td class="lang-ca lang-sep">Explicitly omitted</td>
<td class="lang-es">Explicitly omitted</td>
<td class="lang-fr"><code>Voice</code> omitted; <code>Tense=Imp</code> used</td>
<td class="lang-gl">Varies / undocumented</td>
<td class="lang-it"><code>Tense=Imp</code> used</td>
<td class="lang-pt">Varies / undocumented</td>
<td class="lang-ro"><code>Aspect</code> omitted; <code>Voice</code> / <code>Tense</code> used</td>
<td class="lang-lij">Varies / undocumented</td>
<td class="lang-oc">Varies / undocumented</td>
<td class="lang-sc">Varies / undocumented</td>
<td class="lang-scn">Varies / undocumented</td>
<td class="lang-fro">Varies / undocumented</td>
<td class="lang-frm">Varies / undocumented</td>
<td class="lang-pro">Varies / undocumented</td>
</tr>
<tr>
<td class="col-feat"><code>Polite</code> (T/V address) feature</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>Polite=Form|Infm</code></td>
<td class="lang-ca lang-sep">Documented (<code>vostè</code>/<code>tu</code>)</td>
<td class="lang-es">Documented (<code>usted</code>/<code>tú</code>)</td>
<td class="lang-fr">Undocumented</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Undocumented</td>
<td class="lang-pt">Undocumented</td>
<td class="lang-ro">Used in data</td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
</tbody>
</table>
</div>
