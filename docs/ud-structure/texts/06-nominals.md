<!-- Editable language-specific documentation texts for: 2.1. Nominals -->
<!-- Add inline notes anywhere on their own line using: @NoteYourName: your comment -->
<!-- Example: @NoteLudovica: this section is useless because it's not language-specific -->

## Catalan (`ca`)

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

## Spanish (`es`)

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

## French (`fr`)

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

## Italian (`it`)

**Dedicated `pos/` pages (6)**: [`ADJ`](/languages/it/pos/ADJ), [`DET`](/languages/it/pos/DET), [`NOUN`](/languages/it/pos/NOUN), [`NUM`](/languages/it/pos/NUM), [`PRON`](/languages/it/pos/PRON), [`PROPN`](/languages/it/pos/PROPN)

**Dedicated `dep/` pages (12)**: [`amod`](/languages/it/dep/amod), [`appos`](/languages/it/dep/appos), [`case`](/languages/it/dep/case), [`compound`](/languages/it/dep/compound), [`det:poss`](/languages/it/dep/det-poss), [`det:predet`](/languages/it/dep/det-predet), [`det`](/languages/it/dep/det), [`flat:name`](/languages/it/dep/flat-name), [`flat`](/languages/it/dep/flat), [`nmod:lmod`](/languages/it/dep/nmod-lmod), [`nmod`](/languages/it/dep/nmod), [`nummod`](/languages/it/dep/nummod)

## Portuguese (`pt`)

**Dedicated `pos/` pages (6)**: [`ADJ`](/languages/pt/pos/ADJ), [`DET`](/languages/pt/pos/DET), [`NOUN`](/languages/pt/pos/NOUN), [`NUM`](/languages/pt/pos/NUM), [`PRON`](/languages/pt/pos/PRON), [`PROPN`](/languages/pt/pos/PROPN)

**Dedicated `dep/` pages (9)**: [`amod`](/languages/pt/dep/amod), [`appos`](/languages/pt/dep/appos), [`case`](/languages/pt/dep/case), [`compound`](/languages/pt/dep/compound), [`det`](/languages/pt/dep/det), [`flat`](/languages/pt/dep/flat), [`nmod:spec`](/languages/pt/dep/nmod-spec), [`nmod`](/languages/pt/dep/nmod), [`nummod`](/languages/pt/dep/nummod)

## Romanian (`ro`)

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

## Ligurian (`lij`)

**Dedicated `pos/` pages (1)**: [`DET`](/languages/lij/pos/DET)

**Dedicated `dep/` pages (1)**: [`flat`](/languages/lij/dep/flat)

## Sicilian (`scn`)

**Dedicated `dep/` pages (2)**: [`det:poss`](/languages/scn/dep/det-poss), [`det:predet`](/languages/scn/dep/det-predet)

## Old French (`fro`)

**Dedicated `pos/` pages (6)**: [`ADJ`](/languages/fro/pos/ADJ), [`DET`](/languages/fro/pos/DET), [`NOUN`](/languages/fro/pos/NOUN), [`NUM`](/languages/fro/pos/NUM), [`PRON`](/languages/fro/pos/PRON), [`PROPN`](/languages/fro/pos/PROPN)

**Dedicated `dep/` pages (6)**: [`amod`](/languages/fro/dep/amod), [`appos`](/languages/fro/dep/appos), [`case:det`](/languages/fro/dep/case-det), [`det`](/languages/fro/dep/det), [`nmod`](/languages/fro/dep/nmod), [`nummod`](/languages/fro/dep/nummod)

## Middle French (`frm`)

**Dedicated `dep/` pages (1)**: [`case:det`](/languages/frm/dep/case-det)
