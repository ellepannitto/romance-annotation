> **Quick links (Ligurian)**: [POS Tags (2)](/languages/lij/pos/) · [Features (2)](/languages/lij/feat/) · [Dependencies (17)](/languages/lij/dep/)


# UD for Ligurian <span class="ud-flag-badge">LIG</span>

## Tokenisation and Word Segmentation

* Whitespace normally delimits tokens, and punctuation is separated from neighbouring words.
* Ordinary apostrophe elisions are split, with the apostrophe kept on the elided form: _l’erbo_ “the tree” is _l’_ + _erbo_, and _unn’atra_ “another” is _unn’_ + _atra_. Abbreviations and lexical hyphenated compounds remain single tokens.
* Multiword tokens are used for contractions of prepositions and definite articles: _inta_ = _inte_ + _a_ “in the”, _pe-o_ = _pe_ + _o_ “for the”, and _scê_ = _sce_ + _e_ “on the” (note that in _in scê_, the preceding _in_ is a separate word and only _scê_ is a multiword token).
* Verbs with one or more enclitics are also multiword tokens: _fâlo_ = _fâ_ + _lo_ “to do it” and _anâsene_ = _anâ_ + _se_ + _ne_ “to go away”.

## Morphology

### Tags

* Common auxiliaries ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)) are _ëse_ “to be”, _avei_ “to have”, _dovei_ “must”, _poei_ “can”, _savei_ “to know”, and _voei_ “to want”. _Vegnî_ and _an(d)â_ are also `AUX` when they form part of a passive. Independent lexical uses of these verbs are [`VERB`](https://universaldependencies.org/u/pos/VERB.html).
* The euphonic _l’_ before a vowel-initial finite verb form is [`PART`](https://universaldependencies.org/languages/lij/pos/PART), as in _a l’ammia_ “she looks”. Article _l’_ is [`DET`](https://universaldependencies.org/languages/lij/pos/DET), while object-pronoun _l’_ is [`PRON`](https://universaldependencies.org/u/pos/PRON.html).
* [`DET`](https://universaldependencies.org/languages/lij/pos/DET) includes articles, demonstratives, possessives and quantifiers used with nouns. Ligurian partitive articles are single determiners rather than preposition-article multiword tokens; see the [`DET`](https://universaldependencies.org/languages/lij/pos/DET) for more details.

### Features

* Nouns have [`Gender`](https://universaldependencies.org/u/feat/Gender.html) (`Masc` or `Fem`) and [`Number`](https://universaldependencies.org/u/feat/Number.html) (`Sing` or `Plur`). Adjectives, articles, and many pronouns show the same agreement features.
* Finite verbs bear `VerbForm=Fin`, [`Mood`](https://universaldependencies.org/u/feat/Mood.html), [`Person`](https://universaldependencies.org/u/feat/Person.html), and [`Number`](https://universaldependencies.org/u/feat/Number.html). Indicative and subjunctive forms also bear [`Tense`](https://universaldependencies.org/u/feat/Tense.html); conditionals (`Mood=Cnd`) and imperatives (`Mood=Imp`) do not.
* Infinitives carry `Tense=Pres|VerbForm=Inf`; gerunds carry `Tense=Pres|VerbForm=Ger`; and verbal past participles carry `Tense=Past|VerbForm=Part`.
* Positive degree is unmarked; see [`Degree`](https://universaldependencies.org/languages/lij/feat/Degree) for the other values.
* [`Style`](https://universaldependencies.org/languages/lij/feat/Style) marks expressive spellings (`Expr`) and vernacular forms (`Vrnc`).

## Syntax

Ligurian is pro-drop and has relatively flexible word order, although subjects commonly precede the predicate and objects follow it.

* Nominal subjects ([`nsubj`](https://universaldependencies.org/u/dep/nsubj.html)) and direct objects ([`obj`](https://universaldependencies.org/u/dep/obj.html)) normally occur without an adposition. [`iobj`](https://universaldependencies.org/languages/lij/dep/iobj) is reserved for dative clitics.
* The agent of a passive takes [`obl:agent`](https://universaldependencies.org/languages/lij/dep/obl-agent). Other prepositional arguments selected by a verb or adjective take [`obl:arg`](https://universaldependencies.org/languages/lij/dep/obl-arg).
* Subject-clitic doubling and other clitics with no separate syntactic role are described under [`expl`](https://universaldependencies.org/languages/lij/dep/expl) and its subtypes.
* With copular _ëse_ “to be”, including in locative clauses, the predicate is the clause head and _ëse_ is [`cop`](https://universaldependencies.org/languages/lij/dep/cop). In existential constructions such as _gh’é_ “there is”, _ëse_ is the verbal head, the entity introduced is [`nsubj`](https://universaldependencies.org/u/dep/nsubj.html), and _ghe_ takes [`expl`](https://universaldependencies.org/languages/lij/dep/expl).

### Relations Overview

The following relation subtypes are used: [`acl:relcl`](https://universaldependencies.org/languages/lij/dep/acl-relcl), [`advcl:relcl`](https://universaldependencies.org/languages/lij/dep/advcl-relcl), [`aux:pass`](https://universaldependencies.org/languages/lij/dep/aux-pass), [`csubj:pass`](https://universaldependencies.org/languages/lij/dep/csubj-pass), [`expl:impers`](https://universaldependencies.org/languages/lij/dep/expl-impers), [`expl:pass`](https://universaldependencies.org/languages/lij/dep/expl-pass), [`expl:pv`](https://universaldependencies.org/languages/lij/dep/expl-pv), [`nsubj:outer`](https://universaldependencies.org/languages/lij/dep/nsubj-outer), [`nsubj:pass`](https://universaldependencies.org/languages/lij/dep/nsubj-pass), [`obl:agent`](https://universaldependencies.org/languages/lij/dep/obl-agent), and [`obl:arg`](https://universaldependencies.org/languages/lij/dep/obl-arg).

## Treebanks

* [Ligurian-GLT](https://universaldependencies.org/treebanks/lij_glt/index.html)
