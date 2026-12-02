# 1.2. Morphology

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Basic principles · [UD General Guideline ↗](https://universaldependencies.org/u/overview/morphology.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q10-participles-and-gerunds">10. Participles &amp; gerunds (VERB vs. ADJ vs. NOUN)</a></li><li><a href="#/grew-results/q03-clitic-features">03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)</a></li><li><a href="#/grew-results/q09-layered-features">09. Layered features ([psor], [lex], [cxtx])</a></li></ul></div>


## 1. UD General Reference

> UD's morphological layer consists of three universal components: **lemmas** (canonical citation forms), **UPOS** (17 universal POS tags), and **morphological features** (`FEATS`, key=value pairs), plus optional language-specific `XPOS`.

Official UD page: [https://universaldependencies.org/u/overview/morphology.html](https://universaldependencies.org/u/overview/morphology.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 14/14 curated varieties** · Covered by all 14 curated varieties.

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Morphology › Tags` | — | — | 157 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Morphology › Tags` | [`morphology.md`](/languages/es/morphology) | — | 405 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Morphology › Tags` | [`morphology.md`](/languages/fr/morphology) | — | 214 | [Docs](/languages/fr/) |
| ✓ **Galician** | `gl` | Tier 1 | `Morphology › Tags`, `Morphology › Features` | — | — | 241 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | `Morphology › Tags`, `Morphology › Features` | — | — | 506 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | `Morphology › Tags`, `Morphology › Multiword expressions`, `Morphology › Features`, `Morphology › Lemmas` | — | — | 353 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Morphology › Tags` | — | — | 224 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | `Morphology › Tags`, `Morphology › Features` | — | — | 177 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | `Morphology › Tags`, `Morphology › Features` | — | — | 109 | [Docs](/languages/oc/) |
| ✓ **Sardinian** | `sc` | Tier 2 | `Morphology › Tags`, `Morphology › Features` | — | — | 462 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | `Morphology › Tags`, `Morphology › Features` | — | — | 324 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | `Morphology` | — | — | 23 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | `Morphology › Tags`, `Morphology › Features` | — | — | 184 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | `Morphology › Tags`, `Morphology › Features` | — | — | 147 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/02-morphology.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/02-morphology.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (14 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 165 words</summary>

**Source: `index.md` — Tags** ([open full Catalan docs](/languages/ca/))

* Catalan uses all 17 universal POS categories, including particles ([`PART`](https://universaldependencies.org/u/pos/PART.html)).
* The only word to be tagged as particle is _no_ “not”.
* TODO: rules for the PRON vs. DET distinction.
* Catalan auxiliary verbs ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)) are:
  * _ser_ and _estar_ “to be”, used as copulas
  * _ser_ “to be” for the passive (_la guia va ser presentada_ “the guide was presented”)
  * _estar_ “to be” for the progressive (_la globalització està causant els canvis_ “globalization is causing changes”)
  * _haver_ “to be” for the perfect tenses (_¿Què ha passat?_ “What happened?”)
* There are four main (de)verbal forms, distinguished by the UPOS tag and the value of the [`VerbForm`](https://universaldependencies.org/u/feat/VerbForm.html) feature:
  * Infinitive `Inf`, tagged [`VERB`](https://universaldependencies.org/u/pos/VERB.html) or [`AUX`](https://universaldependencies.org/u/pos/AUX.html), e.g. _estudiar_ “to study”.
  * Finite verb `Fin`, tagged [`VERB`](https://universaldependencies.org/u/pos/VERB.html) or [`AUX`](https://universaldependencies.org/u/pos/AUX.html), e.g. _estudiarem_ “we will study”.
  * Participle `Part`, tagged [`VERB`](https://universaldependencies.org/u/pos/VERB.html) or [`AUX`](https://universaldependencies.org/u/pos/AUX.html), e.g. _estudiat_ “studied”.
  * Gerund `Ger` (Catalan _gerundio_) or present participle, e.g. _estudiant_ “studying”.

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 419 words</summary>

**Source: `index.md` — Tags** ([open full Spanish docs](/languages/es/))

This is an overview only. For more detailed discussion and examples, see the list of [Spanish POS tags](/languages/es/pos/).

* Spanish uses all 17 universal POS categories, including particles ([`PART`](https://universaldependencies.org/u/pos/PART.html)).
* The only word to be tagged as particle is _no_ “not”.
* TODO: rules for the PRON vs. DET distinction.
* Spanish auxiliary verbs ([`AUX`](https://universaldependencies.org/languages/es/pos/AUX_)) are:
  * _ser_ and _estar_ “to be”, used as copulas
  * _ser_ “to be” for the passive (_la sentencia fue publicada_ “the sentence was published”)
  * _estar_ “to be” for the progressive (_mis hijos están estudiando inglés_ “my children are studying English”)
  * _haber_ “to be/have” for the perfect tenses (_ha venido hoy_ “he came today”)
* There are four main (de)verbal forms, distinguished by the UPOS tag and the value of the [`VerbForm`](https://universaldependencies.org/languages/es/feat/VerbForm) feature:
  * Infinitive `Inf`, tagged [`VERB`](https://universaldependencies.org/languages/es/pos/VERB) or [`AUX`](https://universaldependencies.org/languages/es/pos/AUX_), e.g. _estudiar_ “to study”.
  * Finite verb `Fin`, tagged [`VERB`](https://universaldependencies.org/languages/es/pos/VERB) or [`AUX`](https://universaldependencies.org/languages/es/pos/AUX_), e.g. _estudio_ “I study”.
  * Participle `Part`, tagged [`VERB`](https://universaldependencies.org/languages/es/pos/VERB), [`AUX`](https://universaldependencies.org/languages/es/pos/AUX_) or [`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ), e.g. _estudiado_ “studied”.
  * Gerund `Ger` (Spanish _gerundio_) or present participle, e.g. _estudiando_ “studying”.
    The gerund can be used as a present participle together with the auxiliary _estar_:
    _Adidas está ayudando a limpiar los océanos._ “Adidas is helping to clean up the oceans.”
    It can also be used with a pseudo-copular verb such as _seguir_, in which case it is attached to the pseudo-copula as its [`xcomp`](https://universaldependencies.org/languages/es/dep/xcomp):
    _Este gobierno seguirá teniendo que trabajar con él._ “This government will still have to work with him.”
    Finally, it can be used as a converb, in which case it is attached to the main verb as [`advcl`](https://universaldependencies.org/languages/es/dep/advcl):
    _Lo obtiene viendo a sus amigos._ “She obtains it seeing her friends.”

**Source: `morphology.md`** ([open full Spanish docs](/languages/es/))

****
Morphology

Token level morphology features and lemmas have been added automatically using the parsers/taggers in Bohnet et al. 2013* trained on the Ancora** treebank and converted automatically to UD standards.

Various heuristics have been added to improve the output of the tagger, fix obvious errors and add features that
the tagger did not supply. The changes for v1.2 (November 2015) were done by Miguel Ballesteros, Dan Zeman, and
Héctor Martínez Alonso.

The Spanish UD conforms to the UD guidelines, but there are some exceptions.

* Bohnet, Bernd, et al. "Joint morphological and syntactic analysis for richly inflected languages"
  Transactions of the Association for Computational Linguistics 1 (2013): 415-428.
* Taulé, Mariona, Maria Antònia Martí, and Marta Recasens.
  "AnCora: Multilevel Annotated Corpora for Catalan and Spanish." LREC. 2008.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 228 words</summary>

**Source: `index.md` — Tags** ([open full French docs](/languages/fr/))

This is an overview only. For more detailed discussion and examples, see the list of [French POS tags](/languages/fr/pos/)
and [French features](/languages/fr/feat/).

French uses all 17 universal POS categories:
  - ([`PART`](https://universaldependencies.org/languages/fr/pos/PART)) is used only in **UD_French-ParTUT** for the negation particle *ne* (which is annotated `ADV` in other treebanks) [Grew-match](https://universal.grew.fr/?corpus_list=UD_French-GSD%402.17%2CUD_French-ParisStories%402.17%2CUD_French-ParTUT%402.17%2CUD_French-PUD%402.17%2CUD_French-Rhapsodie%402.17%2CUD_French-Sequoia%402.17%2CUD_French-FQB%402.17&request=pattern { X [form="ne"] }&clust1_key=X.upos)
  - All French corpora only have five auxiliary verbs ([`AUX`](https://universaldependencies.org/languages/fr/pos/AUX_)) ([Grew-match](https://universal.grew.fr/?corpus_list=UD_French-GSD%402.17%2CUD_French-ParisStories%402.17%2CUD_French-ParTUT%402.17%2CUD_French-PUD%402.17%2CUD_French-Rhapsodie%402.17%2CUD_French-Sequoia%402.17%2CUD_French-FQB%402.17&request=pattern { X [upos=AUX] }&clust1_key=X.lemma))
    - *être* (to be) is used as copula, as tense auxiliary and as passive auxiliary
    - *avoir* (to have) is used as tense auxiliary
    - *faire* (to make) and *refaire* (to make again) are used in causative constructions
    - *voir* (to see) in the specific construction *se voir*

**Source: `morphology.md`** ([open full French docs](/languages/fr/))

****
Morphology

The French morphology follows the UD guidelines for POS tagging.

The corpus contains a lemma for each word.
These were automatically generated using French lexicons but not systematically hand-verified.
For words not found in the lexicons, lemmas have been added manually.

The corpus contains a limited number of morphological features. These include
- Number for nouns, adjectives, determiners, some pronouns, and finite verbs
- Gender for nouns, adjectives, determiners, some pronouns, and past participles
- Mood, Tense and VerbFrom for verbs,
- Definite for determiners.

These were automatically generated and have undergone limited validation and hand correction.

</details>

<details>
<summary><strong>Galician (<code>gl</code>)</strong> — 257 words</summary>

**Source: `index.md` — Tags** ([open full Galician docs](/languages/gl/))

* Galician uses all 17 universal tags. However, note that [`PART`](https://universaldependencies.org/u/pos/PART.html) is only used in the Galician treebank.
* Auxiliar verbs ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)) are tagged when they behave as copula (e.g., *ser* and *estar*) as well as in verbal periphrases and other constructions where they depend on the main verb (e.g., "*poderían* chegar").
* The tag [`DET`](https://universaldependencies.org/u/pos/DET.html) is used for articles and pronominal words used with a determiner function, including possessives. The tag [`PRON`](https://universaldependencies.org/u/pos/PRON.html) is reserved for pronouns occurring as the head of a noun phrase.

For more information, see the README file of each Galician UD treebank.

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

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 492 words</summary>

**Source: `index.md` — Tags** ([open full Italian docs](/languages/it/))

* Italian uses all 17 universal tags.
* The use of [`PART`](https://universaldependencies.org/languages/it/pos/PART) is limited to possessive markers in English names: [en] ‘s. Examples: *Wendy 's*, *McDonald 's*.
* The tag [`AUX`](https://universaldependencies.org/languages/it/pos/AUX_) is used to mark the following cases:
  * the copular verb *essere* "be", which in Italian is the only verb that can be a copula;
  * tense auxiliaries, used to form compound tenses represented by _avere_ "to have" and _essere_ "to be";
  * passive auxiliaries, used to form passive verb forms represented by _essere_ "to be" and _venire_ lit. "to come";
  * auxiliaries used for the progressive form, represented by _stare_ followed by a gerund, e.g. _sto arrivando_ "I am coming";
  * modal verbs, e.g. _potere_ "can", _dovere_ "must", _volere_ "want".

  The language-specific part-of-speech tag is VM for modal verbs, VA for the auxiliary verbs and V for copulas.

* The tag [`DET`](https://universaldependencies.org/languages/it/pos/DET) is used for determiners that modify nouns or noun phrases and express the reference of the noun phrase in context. In Italian this tag is used for: articles, predeterminers (e.g. _<b>Tutti</b> gli amici_ "<b>All</b> the friends") and different types of adjectives playing the determiner function (i.e. possessive _mio padre_ "my father", demonstrative _questo libro_ "this book", interrogative , indefinite, exclamative, relative _che libro_ "which book"). Like adjectives, Italian determiners typically agree with the noun they modify for gender and number, e.g. _questo libro_ “this book” (masculin singular), _i libri_ “the books” (masculin plural), _la carta_ “the paper” (feminine singular).

  In Italian, usually a nominal allows for one DET modifier only, with the following exceptions:
  * predeterminers;
  * possessive adjectives, as in _la mia macchina_ lit. “the my car”, _la figlia mia_ lit. “the daughter my”.

* The tag [`PRON`](https://universaldependencies.org/languages/it/pos/PRON) is used for words that substitute nouns or noun phrases, whose meaning is recoverable from the linguistic or extralinguistic context. Specializations of pronouns, corresponding to different language specific PoS, can be recovered by combining  PoS information with the values of the [`PronType`](https://universaldependencies.org/languages/it/feat/PronType) feature (see below).
* Verbal participles (both present and past) when used attributively are generally tagged as [ADJ](pos/ADJ.md).


**Source: `index.md` — Features** ([open full Italian docs](/languages/it/))

* Nouns have inherent [`Gender`](https://universaldependencies.org/languages/it/feat/Gender) (Masc or Fem) and inflect for [`Number`](https://universaldependencies.org/languages/it/feat/Number) (Sing or Plur).
* Verbs inflect for [`Mood`](https://universaldependencies.org/languages/it/feat/Mood) (indicative, imperative, conditional, subjunctive); for [`Tense`](https://universaldependencies.org/languages/it/feat/Tense) (past, present, future or imperfect). There are three types of nonfinite forms: infinitives, participles (present and past), and gerund [`VerbForm`](https://universaldependencies.org/languages/it/feat/VerbForm).
* Adjectives agree with nouns (in both attributive and predicate position) with respect to the features [`Gender`](https://universaldependencies.org/languages/it/feat/Gender) and [`Number`](https://universaldependencies.org/languages/it/feat/Number). In addition, many adjectives inflect for [`Degree`](https://universaldependencies.org/languages/it/feat/Degree) (comparative and superlative).
* Adverbs inflect only for [`Degree`](https://universaldependencies.org/languages/it/feat/Degree).
* Pronouns, determiners, pronominal numerals (quantifiers) and pronominal adverbs may be further specified by the [`PronType`](https://universaldependencies.org/languages/it/feat/PronType) feature. The boolean feature [`Reflex`](https://universaldependencies.org/languages/it/feat/Reflex) applies to reflexive pronouns. The value [`Clitic`](https://universaldependencies.org/languages/it/feat/Clitic) is used for marking clitic pronouns;
* Determiners agree with nouns in the same way as adjectives. They can be definite or indefinite [`Definite`](https://universaldependencies.org/languages/it/feat/Definite).

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 386 words</summary>

**Source: `index.md` — Tags** ([open full Portuguese docs](/languages/pt/))

This is an overview only. We are following the UD rules as close as
possible. Moreover, we are using MWEPOS in the Misc field to specify
the POS tag of multi-word expressions as a whole.

* Portuguese uses all 17 universal POS categories, including particles ([`PART`](https://universaldependencies.org/languages/pt/pos/PART)).
* The particle tag is used for prefixes _anti, pré, pós_ when they appear as separate tokens.
* TODO: rules for the PRON vs. DET distinction.
* Portuguese auxiliary verbs ([`AUX`](https://universaldependencies.org/languages/pt/pos/AUX_)) are:
  * _ser_ and _estar_ “to be”, used as copulas
  * _ser_ “to be” for the passive (_a frase foi publicada_ “the sentence was published”)
  * _estar_ “to be” for the progressive (_meus filhos estão estudando inglês_ “my children are studying English”)
* There are four main (de)verbal forms, distinguished by the UPOS tag and the value of the [`VerbForm`](https://universaldependencies.org/u/feat/VerbForm.html) feature:
  * Infinitive `Inf`, tagged [`VERB`](https://universaldependencies.org/languages/pt/pos/VERB) or [`AUX`](https://universaldependencies.org/languages/pt/pos/AUX_), e.g. _estudar_ “to study”.
  * Finite verb `Fin`, tagged [`VERB`](https://universaldependencies.org/languages/pt/pos/VERB) or [`AUX`](https://universaldependencies.org/languages/pt/pos/AUX_), e.g. _estudo_ “I study”.
  * Participle `Part`, tagged [`VERB`](https://universaldependencies.org/languages/pt/pos/VERB) or [`AUX`](https://universaldependencies.org/languages/pt/pos/AUX_), e.g. _estudado_ “studied”.
  * Gerund `Ger` or present participle, tagged [`VERB`](https://universaldependencies.org/languages/pt/pos/VERB) or [`AUX`](https://universaldependencies.org/languages/pt/pos/AUX_), e.g. _estudando_ “studying”.

**Source: `index.md` — Multiword expressions** ([open full Portuguese docs](/languages/pt/))

As documented in [1], the indication of the POS tags in the case of 'fixed' MWEs is particularly relevant, as these ex-pressions are
crystallized in such way that their components can have completely different POStags from the total expression.  Having the information about the POS-tag of the entire MWE inthe MISC field helps to justify some dependency relations. We use adopted the `MWEPOS=VAL` for such cases, where val is any valid value for the UPOSTAG field.

**Source: `index.md` — Features** ([open full Portuguese docs](/languages/pt/))

Morphological features are included in all corpora, partially in some cases. In some corpora these are added automatically using [MorphoBr](https://github.com/LR-POR/MorphoBr) and in some cases supplemented using information from other annotation layers (e.g. Bosque).

**Source: `index.md` — Lemmas** ([open full Portuguese docs](/languages/pt/))

* For NOUN, we use the singular form.
* For PROPN, we use the same form, preserving the capitalization.
* For ADJ and DET, the masculine and singular form is used.
* For VERB and AUX, the infinitive of the verb is used.
* For PRON, if noun, follow the NOUN rule, if an adjective pronoun,
  follow the ADJ rule.

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 232 words</summary>

**Source: `index.md` — Tags** ([open full Romanian docs](/languages/ro/))

* Romanian uses all 17 universal POS categories.
* The pronoun ([`PRON`](https://universaldependencies.org/u/pos/PRON.html)) vs. determiner ([`DET`](https://universaldependencies.org/u/pos/DET.html)) distinction is based on the syntactic position; `PRON` is
  independent, `DET` is subordinated to a noun or pronoun.
* CONTEMPORARY ROMANIAN (RRT) has three auxiliary verbs ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)), _fi_ (“to be”), _avea_ (“to have”),
  _vrea_ (“to want”). In Nonstandard Romanian, the auxiliaries _putea_ (“can”), _trebui_ (“must”),
  _ști_ (“to know”) were annotated. The auxiliary _vrea_ (“to want”) is used in the old language in many
  forms than in the contemporary, ex.: participle.
  * The copula with non-verbal predicates  was annotated as AUX.
  * Periphrastic future tense (vrea + infinitive of the main verb; vrea + fi+ participle of the main verb).
  * Periphrastic past tense (avea + participle of the main verb).
  * Periphrastic conditional (conditional form of avea + future of the main verb; conditional form of avea+ fi + participle of the main verb).
  * Periphrastic passive (any form of fi, including periphrastic forms, + participle of the main verb).
* There are four main (de)verbal forms, distinguished by the UPOS tag and the value of the VerbForm feature:
  * Infinitive Inf, tagged VERB or AUX.
  * Finite verb Fin, tagged VERB or AUX.
  * Participle Part, tagged VERB or AUX (in the nonstandard treebank) or ADJ (in the RRT treebank).
  * Gerundive verb Ger, tagged VERB or AUX.

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 193 words</summary>

**Source: `index.md` — Tags** ([open full Ligurian docs](/languages/lij/))

* Common auxiliaries ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)) are _ëse_ “to be”, _avei_ “to have”, _dovei_ “must”, _poei_ “can”, _savei_ “to know”, and _voei_ “to want”. _Vegnî_ and _an(d)â_ are also `AUX` when they form part of a passive. Independent lexical uses of these verbs are [`VERB`](https://universaldependencies.org/u/pos/VERB.html).
* The euphonic _l’_ before a vowel-initial finite verb form is [`PART`](https://universaldependencies.org/languages/lij/pos/PART), as in _a l’ammia_ “she looks”. Article _l’_ is [`DET`](https://universaldependencies.org/languages/lij/pos/DET), while object-pronoun _l’_ is [`PRON`](https://universaldependencies.org/u/pos/PRON.html).
* [`DET`](https://universaldependencies.org/languages/lij/pos/DET) includes articles, demonstratives, possessives and quantifiers used with nouns. Ligurian partitive articles are single determiners rather than preposition-article multiword tokens; see the [`DET`](https://universaldependencies.org/languages/lij/pos/DET) for more details.

**Source: `index.md` — Features** ([open full Ligurian docs](/languages/lij/))

* Nouns have [`Gender`](https://universaldependencies.org/u/feat/Gender.html) (`Masc` or `Fem`) and [`Number`](https://universaldependencies.org/u/feat/Number.html) (`Sing` or `Plur`). Adjectives, articles, and many pronouns show the same agreement features.
* Finite verbs bear `VerbForm=Fin`, [`Mood`](https://universaldependencies.org/u/feat/Mood.html), [`Person`](https://universaldependencies.org/u/feat/Person.html), and [`Number`](https://universaldependencies.org/u/feat/Number.html). Indicative and subjunctive forms also bear [`Tense`](https://universaldependencies.org/u/feat/Tense.html); conditionals (`Mood=Cnd`) and imperatives (`Mood=Imp`) do not.
* Infinitives carry `Tense=Pres|VerbForm=Inf`; gerunds carry `Tense=Pres|VerbForm=Ger`; and verbal past participles carry `Tense=Past|VerbForm=Part`.
* Positive degree is unmarked; see [`Degree`](https://universaldependencies.org/languages/lij/feat/Degree) for the other values.
* [`Style`](https://universaldependencies.org/languages/lij/feat/Style) marks expressive spellings (`Expr`) and vernacular forms (`Vrnc`).

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 125 words</summary>

**Source: `index.md` — Tags** ([open full Occitan docs](/languages/oc/))

All UD tags are allowed for Occitan.

The Gascon varieties of Occitan have so-called *enunciative particles*, which are positioned in front of the verb and which signal the modality of a clause or sentence. These are annotated as *PART*.

The only verbs considered as auxiliairies are *aver* (*to have*) and *èsser* (*to be*) and their variants. They are considered as auxiliairies when they are part of a complex verb form, in which case they carry the TAM markers.

---

**Source: `index.md` — Features** ([open full Occitan docs](/languages/oc/))

Occitan displays number (singular and plural) and gender (masculin and feminine) marks on all members of the NP, and the finite verbs are marked for tense, person and number.

---

</details>

<details>
<summary><strong>Sardinian (<code>sc</code>)</strong> — 478 words</summary>

**Source: `index.md` — Tags** ([open full Sardinian docs](/languages/sc/))

Sardinian uses all 17 universal tags
* The only word tagged as PART is *nanca* (lit. "(they) say that")
* The AUX tag is used for the following cases:
	* copular verb *èssere* ("to be")
	* auxiliary verbs *èssere*, *àere* ("to have") used to form tense or passive forms (in the case of *èssere*)
	* auxiliary verb *dare* ("to give") used to form the conditional mood
	* auxiliary verb *èssere* used for the progressive form
	* modal verbs *pòdere* ("can"), *dèpere* ("must"), *chèrrere* ("want"), when they do not function as full lexical (main) verbs

* The DET tag is used for determiners that modify nouns or noun phrases and is used to mark the following cases:
	* article (***su** monte*, "**the** mountain", ***una** manu*, "**a** hand")
	* predeterminers (***totu** sos animales*, "**all** the animals")
	* demonstratives (***custa** 'idda*, "**this** village")
	* indefinites (***donnia** apentu*, "**every** devotion")
	* exclamatives (***ite** bellu!*, "**so** beautiful")

* Possessive adjectives in Sardinian are always postnominal and are tagged as ADJ.
* The tag PRON is used for words that replace nouns or noun phrases, whose meaning is recoverable from the linguistic or extralinguistic context. The following cases are thus considered as PRON:
	* demonstratives (***custa** est *, "**this** is", ***su** chi apo promintu*, lit. "**that** that I have promised")
	* indefinites (*sos **ateros***, "the **others**")
	* possessives (*sos **nostros***, "**ours**")
	* relatives (*chi*, "that")
	* clitics (reflexive pronouns *si*, unstressed personal pronouns *li/lis* "to him-her/them", *los/las* "them", locative particles *bi*,*nche*, partitive particle *nde*)
	* interrogatives (***chie** ses?*, "**who** are (you)?")
* There are some cases of deverbal forms, mostly deverbal nouns, tagged as NOUN (*su mal'istare nostru*) and verbal participles (*intrannadu*).

**Source: `index.md` — Features** ([open full Sardinian docs](/languages/sc/))

* Nouns are inflected for Gender (Masc or Fem) and Number (Sing or Plur).
* Main verbs and auxiliaries are inflected for Mood (indicative, imperative and subjunctive), Tense (present, imperfect and past), Person, and Number.
  * Past participle verbs are also inflected for gender.
* Adjectives (including possessives, except for the 3rd person plural, *issoro*), as well as the numerals *unu* and *duos/duus* agree with nouns for Gender and Number.
* The quantifiers *totu* (“all, every”), *donzi-dogni/cada* (“every”), and *carchi* (“some”) precede the noun and are invariable; likewise *meda* (“much, many”) is generally invariable, but it is preferably postposed.
* Adverbs and adjectives do not generally inflect for degree. The only exception of *mèzus/mèngius/mèllus* (all meaning both "better" and "best") and *peus/pejus* (all meaning both "worse" and "worst"). The suffix *-ìssimu* also exists, but is restricted to poetic language.
* Determiners agree with nouns in the same way as adjectives.
* Pronouns, determiners, quantifiers and pronominal adverbs may be further specified by the PronType feature. The Clitic feature is used for marking clitic pronouns, while the Poss feature is used for possessives (both adjectives and pronouns).

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 340 words</summary>

**Source: `index.md` — Tags** ([open full Sicilian docs](/languages/scn/))

* Sicilian uses all 17 universal tags.
* The only word tagged as PART is the particle *a*, used in the periphrasis: *aviri a* + infinitive, *veniri a diciri*.
* The tag AUX is used in the following cases:
  * *essiri*  which is also the copula;
  * *avíri*, the only auxiliary form for compound tenses: *aju rinisciutu*;
  * *putiri, vuliri, sapiri, duviri* when they are used as modals: *putimu jiri*;
  * passive auxiliary, used to form passive verb forms, is represented by *essiri*: *fu chiamatu*;
  * auxiliary used for the progressive form, represented by *stari* + gerund: *sta liggennu*.
* The tag DET is used for determiners that modify nouns or noun phrases and is used to mark: articles (*l'occhi, na jurnata*), predeterminers (***tutti** i pinzera*), and different types of adjectives playing the determiner function (i.e. possesive ***sa** mugghieri*, demonstrative ***stu** film*, interrogative *quantu*, indefinite ***tanti** furmìculi*, exclamative ***chi** malaffruntu!*).
  In Sicilian, usually a nominal allows for one DET modifier only, with the following exceptions:
  * Predeterminers;
  * Possessive adjectives preceded by the article.
* The tag PRON is used for words that replace nouns or noun phrases, whose meaning is recoverable from the linguistic or extralinguistic context: *pi curpa so*.
* There are some cases of deverbal forms, mostly verbal participles, tagged as ADJ: *è bruciatu*.

**Source: `index.md` — Features** ([open full Sicilian docs](/languages/scn/))

* NOUN is inflected for Gender (Masc or Fem) and Number (Sing or Plur).
* VERB is inflected for Mood, Tense, Person, Number:
  * Past participle verbs are also inflected for gender.
* ADJECTIVE agrees with nouns for Gender and Number. Adjectives can be invariant with respect to Gender and/or Number.
* DETERMINERS agree with nouns in the same way as adjectives. In Sicilian, some determiners can appear in the same form for multiple referents and be invariant for gender or number.
* Pronouns, determiners, quantifiers and pronominal adverbs may be further specified by the PronType feature. The value Clitic is used for marking clitic pronouns.

---

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 32 words</summary>

**Source: `index.md` — Morphology** ([open full Old French docs](/languages/fro/))

The following custom morphological features are used:

+ Morph=VFin : finite verb
+ Morph=VInf : non finite verb
+ Morph=VPar : verbal participle

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 202 words</summary>

**Source: `index.md` — Tags** ([open full Middle French docs](/languages/frm/))

* All UD tags are allowed but ``PART`` is not used in Middle French.

* Participles are tagged as ``VERB`` even when they do not have dependents.

**Source: `index.md` — Features** ([open full Middle French docs](/languages/frm/))

* Morphological annotation is not complete yet. Features that were automatically derivable from the original CATTEX tags are included in the morphological features. Those includes ``PronType``, ``NumType``, ``Tense``, ``VerbForm``, ``Poss`` and ``Definite``. However, ``Number``, ``Gender`` and ``Person`` that are important features in Middle French are not yet annotated.

* In the [Middle French-ALTM](https://github.com/UniversalDependencies/UD_Middle_French-ALTM) treebank, verbs and auxiliaries are annotated in verb forms (VerbForm): Inf (infinitive), Fin (conjugated) and Part (participle). Congujated forms are annotated in Person (1, 2 or 3) and Number (Sing or Masc). Participles are annotated in Tense (Past or Present) Pronouns are annotated in type (PronType: Dem for demonstrative, Ind for indefinite, Prs for personal and Rel for relative). Reflexive and possessive pronouns are also tagged (Reflexive=Yes and Poss=Yes). Determiners are tagged using PronType (Art for article, Dem for demonstrative, Ind for indefinite); possessive determiners have Poss=Yes. Ordinal numerals (tagged as ADJ) bear the feature NumType=Ord, cardinal numerals (annotated as NUM) are tagged NumType=Card.

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 165 words</summary>

**Source: `index.md` — Tags** ([open full Old Occitan docs](/languages/pro/))

All UD tags are allowed for Old Occitan.

In Old Gascon, the emerging enunciative particle "que" signalling an affirmative sentence is annotated as PART.
As in Modern Occitan, only the verbs "to have" (aver) and "to be" (èser, modern "esser") are considered auxiliaries.
Participles without dependents are annotated as ADJ.

**Source: `index.md` — Features** ([open full Old Occitan docs](/languages/pro/))

In the CorAG treebank, finite verbs and auxiliaries are annotated in VerbForm - inifinitives, participles and conjugated forms (Inf, Part and Fin). Finite verbs are annotated in person and number (Person: 1, 2 or 3; Number: Sing or Plur). Annotation of finite verbs in Mood and Tense is underway. Participles are annotated in Tense (Pres, Past and Fut) and Number (Sing or Plur) and Gender (Masc or Fem).

Pronouns are annotated in type (PronType: Dem for demonstrative, Ind for indefinite, Prs for personal and Rel for relative). Reflexive and possessive pronouns are also tagged (Reflexive=Yes and Poss=Yes).

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/02-morphology.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/02-morphology.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat">Dedicated <code>morphology.md</code> page</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>u/overview/morphology.html</code></td>
<td class="lang-ca lang-sep">No (<code>index.md</code> only)</td>
<td class="lang-es">Yes (<code>morphology.md</code>)</td>
<td class="lang-fr">Yes (<code>morphology.md</code>)</td>
<td class="lang-gl">No (<code>index.md</code> only)</td>
<td class="lang-it">No (<code>index.md</code> only)</td>
<td class="lang-pt">No (<code>index.md</code> only)</td>
<td class="lang-ro">No (<code>index.md</code> only)</td>
<td class="lang-lij">No (<code>index.md</code> only)</td>
<td class="lang-oc">No (<code>index.md</code> only)</td>
<td class="lang-sc">No (<code>index.md</code> only)</td>
<td class="lang-scn">No (<code>index.md</code> only)</td>
<td class="lang-fro">No (<code>index.md</code> only)</td>
<td class="lang-frm">No (<code>index.md</code> only)</td>
<td class="lang-pro">No (<code>index.md</code> only)</td>
</tr>
<tr>
<td class="col-feat">Lemmatization rules documented</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Canonical citation forms per POS</td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es">Undocumented</td>
<td class="lang-fr">Undocumented</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Undocumented</td>
<td class="lang-pt">Dedicated <code>### Lemmas</code> (nouns→sg, adj/det→m.sg, verbs→inf, PROPN cap)</td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Participle POS (<code>ADJ</code> vs. <code>VERB</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Attributive = <code>ADJ</code>, verbal/passive = <code>VERB</code></td>
<td class="lang-ca lang-sep">Not explicitly contrasted</td>
<td class="lang-es">Not explicitly contrasted</td>
<td class="lang-fr">Not explicitly contrasted</td>
<td class="lang-gl">Not explicitly contrasted</td>
<td class="lang-it">Attributive participles = <code>ADJ</code></td>
<td class="lang-pt">Not explicitly contrasted</td>
<td class="lang-ro">Varies by treebank (<code>VERB</code>/<code>AUX</code> or <code>ADJ</code>)</td>
<td class="lang-lij">Not explicitly contrasted</td>
<td class="lang-oc">Not explicitly contrasted</td>
<td class="lang-sc">Not explicitly contrasted</td>
<td class="lang-scn">Not explicitly contrasted</td>
<td class="lang-fro">Not explicitly contrasted</td>
<td class="lang-frm">Always <code>VERB</code> even without dependents (diverges from UD)</td>
<td class="lang-pro">Dependent-less participles = <code>ADJ</code></td>
</tr>
<tr>
<td class="col-feat">Completeness of UD <code>FEATS</code></td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Full universal <code>FEATS</code> encouraged</td>
<td class="lang-ca lang-sep">Standard UD <code>FEATS</code></td>
<td class="lang-es">Standard UD <code>FEATS</code></td>
<td class="lang-fr">Standard UD <code>FEATS</code></td>
<td class="lang-gl"><code>gl-CTG</code> uses FreeLing <code>XPOS</code> instead of UD <code>FEATS</code></td>
<td class="lang-it">Standard UD <code>FEATS</code></td>
<td class="lang-pt">Standard UD <code>FEATS</code></td>
<td class="lang-ro">Standard UD <code>FEATS</code></td>
<td class="lang-lij">Standard UD <code>FEATS</code></td>
<td class="lang-oc">Standard UD <code>FEATS</code></td>
<td class="lang-sc">Standard UD <code>FEATS</code></td>
<td class="lang-scn">Standard UD <code>FEATS</code></td>
<td class="lang-fro">Uses custom <code>Morph=VFin/VInf/VPar</code></td>
<td class="lang-frm"><code>Gender</code>/<code>Number</code>/<code>Person</code> omitted in <code>PROFITEROLE</code> (only in <code>ALTM</code>)</td>
<td class="lang-pro">Standard UD <code>FEATS</code></td>
</tr>
</tbody>
</table>
</div>
