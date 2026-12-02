# 3.1. POS tags

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Documentation of tags, features and relations · [UD General Guideline ↗](https://universaldependencies.org/u/pos/index.html)
> **Specific pages comparison:** [Page-by-Page POS Recap (17 tags) →](/ud-structure/recap/pos)


<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q01-part-tag">01. PART tag usage &amp; lemma inventory</a></li><li><a href="#/grew-results/q10-participles-and-gerunds">10. Participles &amp; gerunds (VERB vs. ADJ vs. NOUN)</a></li></ul></div>


## 1. UD General Reference

> UD defines **17 Universal POS tags** (`u/pos/index.html`). Each language should document language-specific criteria for borderline tags, especially `AUX`, `PART`, `DET` vs. `PRON`, `ADJ` vs. `VERB` (participles), `SCONJ` vs. `ADP`/`PRON`, and `X`.

Official UD page: [https://universaldependencies.org/u/pos/index.html](https://universaldependencies.org/u/pos/index.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 14/14 curated varieties** · Covered by all 14 curated varieties.

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Morphology › Tags` | — | [5 `pos/`](/languages/ca/pos/) | 157 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Morphology › Tags` | — | [16 `pos/`](/languages/es/pos/) | 277 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Morphology › Tags` | — | [17 `pos/`](/languages/fr/pos/) | 115 | [Docs](/languages/fr/) |
| ✓ **Galician** | `gl` | Tier 1 | `Morphology › Tags` | — | — | 97 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | `Morphology › Tags` | — | [17 `pos/`](/languages/it/pos/) | 353 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | `Morphology › Tags` | — | [16 `pos/`](/languages/pt/pos/) | 184 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Morphology › Tags` | — | — | 224 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | `Morphology › Tags` | — | [2 `pos/`](/languages/lij/pos/) | 98 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | `Morphology › Tags` | — | — | 79 | [Docs](/languages/oc/) |
| ✓ **Sardinian** | `sc` | Tier 2 | `Morphology › Tags` | — | — | 276 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | `Morphology › Tags` | — | — | 217 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | — | — | [13 `pos/`](/languages/fro/pos/) | 0 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | `Morphology › Tags` | — | — | 27 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | `Morphology › Tags` | — | — | 50 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/11-pos-tags.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/11-pos-tags.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (14 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 174 words</summary>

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

**Dedicated `pos/` pages (5)**: [`ADJ`](/languages/ca/pos/ADJ), [`ADV`](/languages/ca/pos/ADV), [`INTJ`](/languages/ca/pos/INTJ), [`NOUN`](/languages/ca/pos/NOUN), [`PUNCT`](/languages/ca/pos/PUNCT)

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 305 words</summary>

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

**Dedicated `pos/` pages (16)**: [`ADJ`](/languages/es/pos/ADJ), [`ADP`](/languages/es/pos/ADP), [`ADV`](/languages/es/pos/ADV), [`AUX`](/languages/es/pos/AUX_), [`CCONJ`](/languages/es/pos/CCONJ), [`DET`](/languages/es/pos/DET), [`INTJ`](/languages/es/pos/INTJ), [`NOUN`](/languages/es/pos/NOUN), [`NUM`](/languages/es/pos/NUM), [`PRON`](/languages/es/pos/PRON), [`PROPN`](/languages/es/pos/PROPN), [`PUNCT`](/languages/es/pos/PUNCT), [`SCONJ`](/languages/es/pos/SCONJ), [`SYM`](/languages/es/pos/SYM), [`VERB`](/languages/es/pos/VERB), [`X`](/languages/es/pos/X)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 144 words</summary>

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

**Dedicated `pos/` pages (17)**: [`ADJ`](/languages/fr/pos/ADJ), [`ADP`](/languages/fr/pos/ADP), [`ADV`](/languages/fr/pos/ADV), [`AUX`](/languages/fr/pos/AUX_), [`CCONJ`](/languages/fr/pos/CCONJ), [`DET`](/languages/fr/pos/DET), [`INTJ`](/languages/fr/pos/INTJ), [`NOUN`](/languages/fr/pos/NOUN), [`NUM`](/languages/fr/pos/NUM), [`PART`](/languages/fr/pos/PART), [`PRON`](/languages/fr/pos/PRON), [`PROPN`](/languages/fr/pos/PROPN), [`PUNCT`](/languages/fr/pos/PUNCT), [`SCONJ`](/languages/fr/pos/SCONJ), [`SYM`](/languages/fr/pos/SYM), [`VERB`](/languages/fr/pos/VERB), [`X`](/languages/fr/pos/X)

</details>

<details>
<summary><strong>Galician (<code>gl</code>)</strong> — 105 words</summary>

**Source: `index.md` — Tags** ([open full Galician docs](/languages/gl/))

* Galician uses all 17 universal tags. However, note that [`PART`](https://universaldependencies.org/u/pos/PART.html) is only used in the Galician treebank.
* Auxiliar verbs ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)) are tagged when they behave as copula (e.g., *ser* and *estar*) as well as in verbal periphrases and other constructions where they depend on the main verb (e.g., "*poderían* chegar").
* The tag [`DET`](https://universaldependencies.org/u/pos/DET.html) is used for articles and pronominal words used with a determiner function, including possessives. The tag [`PRON`](https://universaldependencies.org/u/pos/PRON.html) is reserved for pronouns occurring as the head of a noun phrase.

For more information, see the README file of each Galician UD treebank.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 372 words</summary>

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


**Dedicated `pos/` pages (17)**: [`ADJ`](/languages/it/pos/ADJ), [`ADP`](/languages/it/pos/ADP), [`ADV`](/languages/it/pos/ADV), [`AUX`](/languages/it/pos/AUX_), [`CCONJ`](/languages/it/pos/CCONJ), [`DET`](/languages/it/pos/DET), [`INTJ`](/languages/it/pos/INTJ), [`NOUN`](/languages/it/pos/NOUN), [`NUM`](/languages/it/pos/NUM), [`PART`](/languages/it/pos/PART), [`PRON`](/languages/it/pos/PRON), [`PROPN`](/languages/it/pos/PROPN), [`PUNCT`](/languages/it/pos/PUNCT), [`SCONJ`](/languages/it/pos/SCONJ), [`SYM`](/languages/it/pos/SYM), [`VERB`](/languages/it/pos/VERB), [`X`](/languages/it/pos/X)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 212 words</summary>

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

**Dedicated `pos/` pages (16)**: [`ADJ`](/languages/pt/pos/ADJ), [`ADP`](/languages/pt/pos/ADP), [`ADV`](/languages/pt/pos/ADV), [`AUX`](/languages/pt/pos/AUX_), [`CCONJ`](/languages/pt/pos/CCONJ), [`DET`](/languages/pt/pos/DET), [`INTJ`](/languages/pt/pos/INTJ), [`NOUN`](/languages/pt/pos/NOUN), [`NUM`](/languages/pt/pos/NUM), [`PART`](/languages/pt/pos/PART), [`PRON`](/languages/pt/pos/PRON), [`PROPN`](/languages/pt/pos/PROPN), [`PUNCT`](/languages/pt/pos/PUNCT), [`SCONJ`](/languages/pt/pos/SCONJ), [`SYM`](/languages/pt/pos/SYM), [`VERB`](/languages/pt/pos/VERB)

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
<summary><strong>Ligurian (<code>lij</code>)</strong> — 112 words</summary>

**Source: `index.md` — Tags** ([open full Ligurian docs](/languages/lij/))

* Common auxiliaries ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)) are _ëse_ “to be”, _avei_ “to have”, _dovei_ “must”, _poei_ “can”, _savei_ “to know”, and _voei_ “to want”. _Vegnî_ and _an(d)â_ are also `AUX` when they form part of a passive. Independent lexical uses of these verbs are [`VERB`](https://universaldependencies.org/u/pos/VERB.html).
* The euphonic _l’_ before a vowel-initial finite verb form is [`PART`](https://universaldependencies.org/languages/lij/pos/PART), as in _a l’ammia_ “she looks”. Article _l’_ is [`DET`](https://universaldependencies.org/languages/lij/pos/DET), while object-pronoun _l’_ is [`PRON`](https://universaldependencies.org/u/pos/PRON.html).
* [`DET`](https://universaldependencies.org/languages/lij/pos/DET) includes articles, demonstratives, possessives and quantifiers used with nouns. Ligurian partitive articles are single determiners rather than preposition-article multiword tokens; see the [`DET`](https://universaldependencies.org/languages/lij/pos/DET) for more details.

**Dedicated `pos/` pages (2)**: [`DET`](/languages/lij/pos/DET), [`PART`](/languages/lij/pos/PART)

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 87 words</summary>

**Source: `index.md` — Tags** ([open full Occitan docs](/languages/oc/))

All UD tags are allowed for Occitan.

The Gascon varieties of Occitan have so-called *enunciative particles*, which are positioned in front of the verb and which signal the modality of a clause or sentence. These are annotated as *PART*.

The only verbs considered as auxiliairies are *aver* (*to have*) and *èsser* (*to be*) and their variants. They are considered as auxiliairies when they are part of a complex verb form, in which case they carry the TAM markers.

---

</details>

<details>
<summary><strong>Sardinian (<code>sc</code>)</strong> — 284 words</summary>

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

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 225 words</summary>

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

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 17 words</summary>

**Dedicated `pos/` pages (13)**: [`ADJ`](/languages/fro/pos/ADJ), [`ADP`](/languages/fro/pos/ADP), [`ADV`](/languages/fro/pos/ADV), [`AUX`](/languages/fro/pos/AUX_), [`CCONJ`](/languages/fro/pos/CCONJ), [`DET`](/languages/fro/pos/DET), [`INTJ`](/languages/fro/pos/INTJ), [`NOUN`](/languages/fro/pos/NOUN), [`NUM`](/languages/fro/pos/NUM), [`PRON`](/languages/fro/pos/PRON), [`PROPN`](/languages/fro/pos/PROPN), [`SCONJ`](/languages/fro/pos/SCONJ), [`VERB`](/languages/fro/pos/VERB)

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 36 words</summary>

**Source: `index.md` — Tags** ([open full Middle French docs](/languages/frm/))

* All UD tags are allowed but ``PART`` is not used in Middle French.

* Participles are tagged as ``VERB`` even when they do not have dependents.

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 59 words</summary>

**Source: `index.md` — Tags** ([open full Old Occitan docs](/languages/pro/))

All UD tags are allowed for Old Occitan.

In Old Gascon, the emerging enunciative particle "que" signalling an affirmative sentence is annotated as PART.
As in Modern Occitan, only the verbs "to have" (aver) and "to be" (èser, modern "esser") are considered auxiliaries.
Participles without dependents are annotated as ADJ.

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/11-pos-tags.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/11-pos-tags.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat">Dedicated <code>pos/*.md</code> page count</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">17 universal tags</td>
<td class="lang-ca lang-sep">5</td>
<td class="lang-es">16</td>
<td class="lang-fr">17</td>
<td class="lang-gl">0</td>
<td class="lang-it">17</td>
<td class="lang-pt">16</td>
<td class="lang-ro">0</td>
<td class="lang-lij">2 (<code>DET</code>, <code>PART</code>)</td>
<td class="lang-oc">0</td>
<td class="lang-sc">0</td>
<td class="lang-scn">0</td>
<td class="lang-fro">13</td>
<td class="lang-frm">0</td>
<td class="lang-pro">0</td>
</tr>
<tr>
<td class="col-feat"><code>PART</code> tag inventory (7-way split!)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Uninflected function particles not fitting other tags</td>
<td class="lang-ca lang-sep"><code>no</code> only (stale: <code>ADV</code> in v2.19 data)</td>
<td class="lang-es"><code>no</code> only (stale: <code>ADV</code> in v2.19 data)</td>
<td class="lang-fr"><code>ne</code> in <code>ParTUT</code> only (<code>ADV</code> elsewhere)</td>
<td class="lang-gl">Only in <code>gl-CTG</code> (absent in <code>TreeGal</code>/<code>PUD</code>)</td>
<td class="lang-it">English possessive <code>&#x27;s</code> only</td>
<td class="lang-pt">Prefixes + predicative negators (<code>não</code>, <code>nem</code>)</td>
<td class="lang-ro">Subjunctive <code>să</code> + negator <code>nu</code> + <code>ne-</code></td>
<td class="lang-lij">Euphonic <code>l&#x27;</code> before vowel-initial finite verbs</td>
<td class="lang-oc">Gascon enunciative particles (<code>que</code>, <code>e</code>)</td>
<td class="lang-sc">Reportative <code>nanca</code> only</td>
<td class="lang-scn">Obligation particle <code>a</code> (<code>aviri a</code> + inf)</td>
<td class="lang-fro">Unused / not listed</td>
<td class="lang-frm">Explicitly unused</td>
<td class="lang-pro">Old Gascon affirmative <code>que</code></td>
</tr>
<tr>
<td class="col-feat"><code>AUX</code> lemma inventory</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Copula + grammaticalized tense/aspect/mood/voice auxiliaries</td>
<td class="lang-ca lang-sep"><code>ser</code>, <code>estar</code>, <code>haver</code></td>
<td class="lang-es"><code>ser</code>, <code>estar</code>, <code>haber</code> + modals (<code>poder</code>, <code>deber</code>)</td>
<td class="lang-fr"><code>être</code>, <code>avoir</code>, <code>faire</code>, <code>refaire</code>, <code>voir</code> (NO modals)</td>
<td class="lang-gl"><code>ser</code>, <code>estar</code> + periphrastic/modals</td>
<td class="lang-it"><code>essere</code>, <code>avere</code>, <code>venire</code>, <code>stare</code> + modals</td>
<td class="lang-pt"><code>ser</code>, <code>estar</code>, <code>ter</code>, <code>ir</code> + modals (<code>poder</code>, <code>dever</code>, <code>continuar</code>)</td>
<td class="lang-ro"><code>fi</code>, <code>avea</code>, <code>vrea</code> (+ <code>putea</code>/<code>trebui</code>/<code>ști</code> in <code>Nonstandard</code>)</td>
<td class="lang-lij"><code>ëse</code>, <code>stâ</code>, <code>avei</code>, <code>vegnî</code>, <code>an(d)â</code> + 4 modals</td>
<td class="lang-oc"><code>aver</code>, <code>èsser</code></td>
<td class="lang-sc"><code>èssere</code>, <code>àere</code>, <code>dare</code> (cond.) + 3 modals</td>
<td class="lang-scn"><code>essiri</code>, <code>avíri</code>, <code>stari</code> + 4 modals</td>
<td class="lang-fro">Generic UD definition only</td>
<td class="lang-frm">Not enumerated</td>
<td class="lang-pro">Strictly <code>aver</code>, <code>èser</code> only</td>
</tr>
</tbody>
</table>
</div>
