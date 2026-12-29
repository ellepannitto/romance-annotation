# 1.2. Morphology

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Basic principles · [UD General Guideline ↗](https://universaldependencies.org/u/overview/morphology.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:<ul><li><a href="#/ud-structure/02-morphology?id=q10-participles-and-gerunds">10. Participles &amp; gerunds (VERB vs. ADJ vs. NOUN)</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/12-features?id=q03-clitic-features">03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)</a> <em>(in 3.2 Features)</em></li><li><a href="#/ud-structure/13-layered-features?id=q09-layered-features">09. Layered features ([psor], [lex], [cxtx])</a> <em>(in 3.3 Layered features)</em></li></ul></div>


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
* Spanish auxiliary verbs ([`AUX`](https://universaldependencies.org/es/pos/AUX_)) are:
  * _ser_ and _estar_ “to be”, used as copulas
  * _ser_ “to be” for the passive (_la sentencia fue publicada_ “the sentence was published”)
  * _estar_ “to be” for the progressive (_mis hijos están estudiando inglés_ “my children are studying English”)
  * _haber_ “to be/have” for the perfect tenses (_ha venido hoy_ “he came today”)
* There are four main (de)verbal forms, distinguished by the UPOS tag and the value of the [`VerbForm`](https://universaldependencies.org/es/feat/VerbForm) feature:
  * Infinitive `Inf`, tagged [`VERB`](https://universaldependencies.org/es/pos/VERB) or [`AUX`](https://universaldependencies.org/es/pos/AUX_), e.g. _estudiar_ “to study”.
  * Finite verb `Fin`, tagged [`VERB`](https://universaldependencies.org/es/pos/VERB) or [`AUX`](https://universaldependencies.org/es/pos/AUX_), e.g. _estudio_ “I study”.
  * Participle `Part`, tagged [`VERB`](https://universaldependencies.org/es/pos/VERB), [`AUX`](https://universaldependencies.org/es/pos/AUX_) or [`ADJ`](https://universaldependencies.org/es/pos/ADJ), e.g. _estudiado_ “studied”.
  * Gerund `Ger` (Spanish _gerundio_) or present participle, e.g. _estudiando_ “studying”.
    The gerund can be used as a present participle together with the auxiliary _estar_:
    _Adidas está ayudando a limpiar los océanos._ “Adidas is helping to clean up the oceans.”
    It can also be used with a pseudo-copular verb such as _seguir_, in which case it is attached to the pseudo-copula as its [`xcomp`](https://universaldependencies.org/es/dep/xcomp):
    _Este gobierno seguirá teniendo que trabajar con él._ “This government will still have to work with him.”
    Finally, it can be used as a converb, in which case it is attached to the main verb as [`advcl`](https://universaldependencies.org/es/dep/advcl):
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
  - ([`PART`](https://universaldependencies.org/fr/pos/PART)) is used only in **UD_French-ParTUT** for the negation particle *ne* (which is annotated `ADV` in other treebanks) [Grew-match](https://universal.grew.fr/?corpus_list=UD_French-GSD%402.19%2CUD_French-ParisStories%402.19%2CUD_French-ParTUT%402.19%2CUD_French-PUD%402.19%2CUD_French-Rhapsodie%402.19%2CUD_French-Sequoia%402.19%2CUD_French-FQB%402.19&request=pattern { X [form="ne"] }&clust1_key=X.upos)
  - All French corpora only have five auxiliary verbs ([`AUX`](https://universaldependencies.org/fr/pos/AUX_)) ([Grew-match](https://universal.grew.fr/?corpus_list=UD_French-GSD%402.19%2CUD_French-ParisStories%402.19%2CUD_French-ParTUT%402.19%2CUD_French-PUD%402.19%2CUD_French-Rhapsodie%402.19%2CUD_French-Sequoia%402.19%2CUD_French-FQB%402.19&request=pattern { X [upos=AUX] }&clust1_key=X.lemma))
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
* The use of [`PART`](https://universaldependencies.org/it/pos/PART) is limited to possessive markers in English names: [en] ‘s. Examples: *Wendy 's*, *McDonald 's*.
* The tag [`AUX`](https://universaldependencies.org/it/pos/AUX_) is used to mark the following cases:
  * the copular verb *essere* "be", which in Italian is the only verb that can be a copula;
  * tense auxiliaries, used to form compound tenses represented by _avere_ "to have" and _essere_ "to be";
  * passive auxiliaries, used to form passive verb forms represented by _essere_ "to be" and _venire_ lit. "to come";
  * auxiliaries used for the progressive form, represented by _stare_ followed by a gerund, e.g. _sto arrivando_ "I am coming";
  * modal verbs, e.g. _potere_ "can", _dovere_ "must", _volere_ "want".

  The language-specific part-of-speech tag is VM for modal verbs, VA for the auxiliary verbs and V for copulas.

* The tag [`DET`](https://universaldependencies.org/it/pos/DET) is used for determiners that modify nouns or noun phrases and express the reference of the noun phrase in context. In Italian this tag is used for: articles, predeterminers (e.g. _<b>Tutti</b> gli amici_ "<b>All</b> the friends") and different types of adjectives playing the determiner function (i.e. possessive _mio padre_ "my father", demonstrative _questo libro_ "this book", interrogative , indefinite, exclamative, relative _che libro_ "which book"). Like adjectives, Italian determiners typically agree with the noun they modify for gender and number, e.g. _questo libro_ “this book” (masculin singular), _i libri_ “the books” (masculin plural), _la carta_ “the paper” (feminine singular).

  In Italian, usually a nominal allows for one DET modifier only, with the following exceptions:
  * predeterminers;
  * possessive adjectives, as in _la mia macchina_ lit. “the my car”, _la figlia mia_ lit. “the daughter my”.

* The tag [`PRON`](https://universaldependencies.org/it/pos/PRON) is used for words that substitute nouns or noun phrases, whose meaning is recoverable from the linguistic or extralinguistic context. Specializations of pronouns, corresponding to different language specific PoS, can be recovered by combining  PoS information with the values of the [`PronType`](https://universaldependencies.org/it/feat/PronType) feature (see below).
* Verbal participles (both present and past) when used attributively are generally tagged as [ADJ](pos/ADJ.md).


**Source: `index.md` — Features** ([open full Italian docs](/languages/it/))

* Nouns have inherent [`Gender`](https://universaldependencies.org/it/feat/Gender) (Masc or Fem) and inflect for [`Number`](https://universaldependencies.org/it/feat/Number) (Sing or Plur).
* Verbs inflect for [`Mood`](https://universaldependencies.org/it/feat/Mood) (indicative, imperative, conditional, subjunctive); for [`Tense`](https://universaldependencies.org/it/feat/Tense) (past, present, future or imperfect). There are three types of nonfinite forms: infinitives, participles (present and past), and gerund [`VerbForm`](https://universaldependencies.org/it/feat/VerbForm).
* Adjectives agree with nouns (in both attributive and predicate position) with respect to the features [`Gender`](https://universaldependencies.org/it/feat/Gender) and [`Number`](https://universaldependencies.org/it/feat/Number). In addition, many adjectives inflect for [`Degree`](https://universaldependencies.org/it/feat/Degree) (comparative and superlative).
* Adverbs inflect only for [`Degree`](https://universaldependencies.org/it/feat/Degree).
* Pronouns, determiners, pronominal numerals (quantifiers) and pronominal adverbs may be further specified by the [`PronType`](https://universaldependencies.org/it/feat/PronType) feature. The boolean feature [`Reflex`](https://universaldependencies.org/it/feat/Reflex) applies to reflexive pronouns. The value [`Clitic`](https://universaldependencies.org/it/feat/Clitic) is used for marking clitic pronouns;
* Determiners agree with nouns in the same way as adjectives. They can be definite or indefinite [`Definite`](https://universaldependencies.org/it/feat/Definite).

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 386 words</summary>

**Source: `index.md` — Tags** ([open full Portuguese docs](/languages/pt/))

This is an overview only. We are following the UD rules as close as
possible. Moreover, we are using MWEPOS in the Misc field to specify
the POS tag of multi-word expressions as a whole.

* Portuguese uses all 17 universal POS categories, including particles ([`PART`](https://universaldependencies.org/pt/pos/PART)).
* The particle tag is used for prefixes _anti, pré, pós_ when they appear as separate tokens.
* TODO: rules for the PRON vs. DET distinction.
* Portuguese auxiliary verbs ([`AUX`](https://universaldependencies.org/pt/pos/AUX_)) are:
  * _ser_ and _estar_ “to be”, used as copulas
  * _ser_ “to be” for the passive (_a frase foi publicada_ “the sentence was published”)
  * _estar_ “to be” for the progressive (_meus filhos estão estudando inglês_ “my children are studying English”)
* There are four main (de)verbal forms, distinguished by the UPOS tag and the value of the [`VerbForm`](https://universaldependencies.org/u/feat/VerbForm.html) feature:
  * Infinitive `Inf`, tagged [`VERB`](https://universaldependencies.org/pt/pos/VERB) or [`AUX`](https://universaldependencies.org/pt/pos/AUX_), e.g. _estudar_ “to study”.
  * Finite verb `Fin`, tagged [`VERB`](https://universaldependencies.org/pt/pos/VERB) or [`AUX`](https://universaldependencies.org/pt/pos/AUX_), e.g. _estudo_ “I study”.
  * Participle `Part`, tagged [`VERB`](https://universaldependencies.org/pt/pos/VERB) or [`AUX`](https://universaldependencies.org/pt/pos/AUX_), e.g. _estudado_ “studied”.
  * Gerund `Ger` or present participle, tagged [`VERB`](https://universaldependencies.org/pt/pos/VERB) or [`AUX`](https://universaldependencies.org/pt/pos/AUX_), e.g. _estudando_ “studying”.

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
* The euphonic _l’_ before a vowel-initial finite verb form is [`PART`](https://universaldependencies.org/lij/pos/PART), as in _a l’ammia_ “she looks”. Article _l’_ is [`DET`](https://universaldependencies.org/lij/pos/DET), while object-pronoun _l’_ is [`PRON`](https://universaldependencies.org/u/pos/PRON.html).
* [`DET`](https://universaldependencies.org/lij/pos/DET) includes articles, demonstratives, possessives and quantifiers used with nouns. Ligurian partitive articles are single determiners rather than preposition-article multiword tokens; see the [`DET`](https://universaldependencies.org/lij/pos/DET) for more details.

**Source: `index.md` — Features** ([open full Ligurian docs](/languages/lij/))

* Nouns have [`Gender`](https://universaldependencies.org/u/feat/Gender.html) (`Masc` or `Fem`) and [`Number`](https://universaldependencies.org/u/feat/Number.html) (`Sing` or `Plur`). Adjectives, articles, and many pronouns show the same agreement features.
* Finite verbs bear `VerbForm=Fin`, [`Mood`](https://universaldependencies.org/u/feat/Mood.html), [`Person`](https://universaldependencies.org/u/feat/Person.html), and [`Number`](https://universaldependencies.org/u/feat/Number.html). Indicative and subjunctive forms also bear [`Tense`](https://universaldependencies.org/u/feat/Tense.html); conditionals (`Mood=Cnd`) and imperatives (`Mood=Imp`) do not.
* Infinitives carry `Tense=Pres|VerbForm=Inf`; gerunds carry `Tense=Pres|VerbForm=Ger`; and verbal past participles carry `Tense=Past|VerbForm=Part`.
* Positive degree is unmarked; see [`Degree`](https://universaldependencies.org/lij/feat/Degree) for the other values.
* [`Style`](https://universaldependencies.org/lij/feat/Style) marks expressive spellings (`Expr`) and vernacular forms (`Vrnc`).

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


## 5. Grew Query Results (51 Curated Treebanks, UD v2.19)

Expand any query suite below to inspect copyable Grew patterns, `universal.grew.fr` links, 14-language summaries, editable 51-treebank tables, and matched example sentences.

<details id="q10-participles-and-gerunds" class="ud-texts-box grew-query-box">
<summary><strong>10. Participles &amp; gerunds (<code>VERB</code> vs. <code>ADJ</code> vs. nominalized <code>NOUN</code>)</strong> — 4 patterns · 135,904 matches in 13/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q10-participles-and-gerunds.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q10-participles-and-gerunds.csv)

Examines how participles (`VerbForm=Part`) and gerunds (`VerbForm=Ger`) are distributed across `VERB`, `ADJ`, and `NOUN` (including nominalized participles and `frm`'s always-`VERB` rule).

### Grew Queries

#### 1. Participle as `VERB`

```text
pattern { X [VerbForm=Part, upos=VERB] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVerbForm%3DPart%2C%20upos%3DVERB%5D%20%7D&clust1_key=X.Tense" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. Participle as `ADJ`

```text
pattern { X [VerbForm=Part, upos=ADJ] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVerbForm%3DPart%2C%20upos%3DADJ%5D%20%7D&clust1_key=X.Tense" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. Participle as `NOUN`

```text
pattern { X [VerbForm=Part, upos=NOUN] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVerbForm%3DPart%2C%20upos%3DNOUN%5D%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. Gerund (`VerbForm=Ger`)

```text
pattern { X [VerbForm=Ger] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVerbForm%3DGer%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | Participle as `VERB` | Participle as `ADJ` | Participle as `NOUN` | Gerund (`VerbForm=Ger`) | Top `X.Tense` (Participle as `VERB`) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **6,831** | **5,589** | 0 | **1,194** | `Past` (6,830), `_` (1) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **12,201** | **8,809** | **333** | **3,579** | `Past` (8,363), `_` (3,836), `Pres` (2) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **22,099** | **61** | 0 | 0 | `Past` (18,530), `Pres` (2,288), `_` (1,281) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **479** | 0 | 0 | **188** | `_` (477), `Past` (2) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **24,373** | **6** | **11** | **2,295** | `Past` (22,536), `_` (1,439), `Pres` (396), `Fut` (2) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **27,259** | **1,926** | 0 | **5,432** | `_` (27,258), `Past` (1) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **28,838** | 0 | 0 | **7,456** | `_` (28,837), `Pres` (1) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **186** | 0 | 0 | **1** | `Past` (186) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | 0 | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **265** | 0 | 0 | **47** | `Past` (262), `Pres` (2), `_` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **116** | 0 | 0 | **52** | `Past` (116) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **6,458** | **11** | **55** | 0 | `Past` (5,994), `Pres` (459), `_` (5) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **3,293** | 0 | 0 | 0 | `Past` (2,906), `Pres` (387) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **3,506** | **516** | 0 | 0 | `Past` (3,091), `Pres` (395), `Fut` (19), `_` (1) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **135,904** | **16,918** | **399** | **20,244** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q10-participles-and-gerunds.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q10-participles-and-gerunds.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">Participle as <code>VERB</code></th>
<th class="lang-ud">Participle as <code>ADJ</code></th>
<th class="lang-ud">Participle as <code>NOUN</code></th>
<th class="lang-ud">Gerund (<code>VerbForm=Ger</code>)</th>
<th class="lang-ud">Top <code>X.Tense</code> (Participle as <code>VERB</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>6,831</strong></td>
<td class="lang-ca"><strong>5,589</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>1,194</strong></td>
<td class="lang-ca" style="text-align:left;"><code>Past</code> (6,830), <code>_</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>12,680</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (11,164), <code>Pres</code> (1,516)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>2,339</strong></td>
<td class="lang-fr"><strong>52</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>_</code> (1,280), <code>Past</code> (957), <code>Pres</code> (102)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>2,574</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (2,251), <code>Pres</code> (323)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>1,123</strong></td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (1,099), <code>Pres</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>763</strong></td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (705), <code>Pres</code> (58)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>897</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (746), <code>Pres</code> (150), <code>_</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>930</strong></td>
<td class="lang-fr"><strong>4</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (836), <code>Pres</code> (94)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>793</strong></td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (772), <code>Pres</code> (21)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>243</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>Past</code> (221), <code>Pres</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>3,050</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>Past</code> (2,685), <code>Pres</code> (365)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>624</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>Past</code> (601), <code>Pres</code> (23)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>5,834</strong></td>
<td class="lang-fro"><strong>11</strong></td>
<td class="lang-fro"><strong>55</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>Past</code> (5,393), <code>Pres</code> (436), <code>_</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>237</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>112</strong></td>
<td class="lang-gl" style="text-align:left;"><code>_</code> (237)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>242</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>76</strong></td>
<td class="lang-gl" style="text-align:left;"><code>_</code> (240), <code>Past</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>8,363</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it"><strong>721</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (8,135), <code>Pres</code> (228)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>7,813</strong></td>
<td class="lang-it"><strong>4</strong></td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it"><strong>730</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (7,781), <code>Pres</code> (32)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>2,404</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>_</code> (1,439), <code>Past</code> (958), <code>Pres</code> (5), <code>Fut</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>478</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>59</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (478)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>385</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>54</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (385)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>550</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>79</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (539), <code>Pres</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>1,539</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>173</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (1,448), <code>Pres</code> (91)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>505</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>51</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (504), <code>Pres</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>1,607</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>244</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (1,598), <code>Pres</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>729</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>184</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (710), <code>Pres</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>186</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>1</strong></td>
<td class="lang-lij" style="text-align:left;"><code>Past</code> (186)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>807</strong></td>
<td class="lang-pro"><strong>127</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>Past</code> (682), <code>Pres</code> (125)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>2,699</strong></td>
<td class="lang-pro"><strong>389</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>Past</code> (2,409), <code>Pres</code> (270), <code>Fut</code> (19), <code>_</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>3,876</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>855</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (3,875), <code>Past</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>901</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>345</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (901)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>8,033</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>380</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (8,033)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>8,839</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,880</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (8,839)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>2,141</strong></td>
<td class="lang-pt"><strong>1,049</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>747</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (2,141)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>2,749</strong></td>
<td class="lang-pt"><strong>583</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>518</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (2,749)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>161</strong></td>
<td class="lang-pt"><strong>148</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>121</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (161)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>92</strong></td>
<td class="lang-pt"><strong>100</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>58</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (92)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>467</strong></td>
<td class="lang-pt"><strong>46</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>528</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (467)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>7,633</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,161</strong></td>
<td class="lang-ro" style="text-align:left;"><code>_</code> (7,633)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>3,889</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>693</strong></td>
<td class="lang-ro" style="text-align:left;"><code>_</code> (3,889)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>17,316</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>5,602</strong></td>
<td class="lang-ro" style="text-align:left;"><code>_</code> (17,315), <code>Pres</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>265</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>47</strong></td>
<td class="lang-sc" style="text-align:left;"><code>Past</code> (262), <code>Pres</code> (2), <code>_</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>116</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>52</strong></td>
<td class="lang-scn" style="text-align:left;"><code>Past</code> (116)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>4,819</strong></td>
<td class="lang-es"><strong>6,592</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es"><strong>1,405</strong></td>
<td class="lang-es" style="text-align:left;"><code>Past</code> (4,817), <code>_</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>6,937</strong></td>
<td class="lang-es"><strong>2,083</strong></td>
<td class="lang-es"><strong>332</strong></td>
<td class="lang-es"><strong>2,033</strong></td>
<td class="lang-es" style="text-align:left;"><code>_</code> (3,820), <code>Past</code> (3,116), <code>Pres</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>399</strong></td>
<td class="lang-es"><strong>108</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>108</strong></td>
<td class="lang-es" style="text-align:left;"><code>Past</code> (384), <code>_</code> (14), <code>Pres</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>46</strong></td>
<td class="lang-es"><strong>26</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>33</strong></td>
<td class="lang-es" style="text-align:left;"><code>Past</code> (46)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (13 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s1`): Fundació Privada Fira de Manresa ha **fet** un balanç de l' activitat de el Palau Firal durant els primers cinc mesos de l' any .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s7`): Miquilena , mientras tanto , se ha **convertido** una vez más desde que Chávez ocupa la Presidencia en el " comodín " de la partida , pues marcará la pauta sobre el inmediato futuro político .
- **`fr-GSD`** (`fr-ud-dev_00004`): … poissons , de crustacés , de poulpes dans des zones **pensées** jusqu' alors désertiques .
- **`gl-TreeGal`** (`7`): … e pobos a vivir en liberdade é irrenunciábel , e **convencidos** de que o dereito a o autogoberno é de natureza fundamental e de que non …
- **`it-ISDT`** (`isst_tanl-58`): I tre avevano da poco **lasciato** la cima e stavano cominciando la discesa .
- **`pt-Bosque`** (`CF876-6`): Pelo menos três acontecimentos podem ser **destacados** por o seu papel indutor de transformações :
- **`ro-RRT`** (`dev-1`): … ceasurile băteau ora treisprezece , Winston Smith , cu bărbia **înfundată** în piept pentru a scăpa de vântul care -l lua pe sus , se strecură …
- **`lij-GLT`** (`bdl-c00-p003-s001`): Graçie de i çetroin , che me son **arrivæ** ; m' é arrivou ascì a vòstra lettia de a settemaña passâ , à a …
- **`sc-ContSar`** (`casteddu-wiki-4`): Cittadi antiga cund una storia longa , Casteddu at **connottu** unus cantu de civiltadis .
- **`scn-STB`** (`amarasapi_4`): A màchina fu **arrivutata** di lu fetu pizzutu di gumma sbampata , Nardu tussìu e grapìu u finistrinu pi fari tràsiri aria .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … dedens l' an et le jor que il l' a **achatée** comme son meuble , sans ce que l' en le puist rapeler par don desavenant …
- **`frm-ALTM`** (`1425_Style_1_1_1_1_1`): … cesse , ne les vacacions de messions et l' Eschiquier **séant** .
- **`pro-CronOc`** (`13th_Lagrasse_1230`): Per estiers cresatz que Karles ha **donada** Narbona ad .I. N' Aymeric que es de los pus nobles baros de Franssa e de los pus pros segon que ey ausit comtar .

</details>

</details>

### Related Grew Queries in Other UD Sections

- [**03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)**](/ud-structure/12-features?id=q03-clitic-features) *(in 3.2 Features)*
- [**09. Layered features ([psor], [lex], [cxtx])**](/ud-structure/13-layered-features?id=q09-layered-features) *(in 3.3 Layered features)*
