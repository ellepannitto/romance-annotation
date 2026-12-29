# 3.1. POS tags

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Documentation of tags, features and relations · [UD General Guideline ↗](https://universaldependencies.org/u/pos/index.html)
> **Specific pages comparison:** [Page-by-Page POS Recap (17 tags) →](/ud-structure/recap/pos)


<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:<ul><li><a href="#/ud-structure/11-pos-tags?id=q01-part-tag">01. PART tag usage &amp; lemma inventory</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/02-morphology?id=q10-participles-and-gerunds">10. Participles &amp; gerunds (VERB vs. ADJ vs. NOUN)</a> <em>(in 1.2 Morphology)</em></li></ul></div>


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

**Dedicated `pos/` pages (16)**: [`ADJ`](/languages/es/pos/ADJ), [`ADP`](/languages/es/pos/ADP), [`ADV`](/languages/es/pos/ADV), [`AUX`](/languages/es/pos/AUX_), [`CCONJ`](/languages/es/pos/CCONJ), [`DET`](/languages/es/pos/DET), [`INTJ`](/languages/es/pos/INTJ), [`NOUN`](/languages/es/pos/NOUN), [`NUM`](/languages/es/pos/NUM), [`PRON`](/languages/es/pos/PRON), [`PROPN`](/languages/es/pos/PROPN), [`PUNCT`](/languages/es/pos/PUNCT), [`SCONJ`](/languages/es/pos/SCONJ), [`SYM`](/languages/es/pos/SYM), [`VERB`](/languages/es/pos/VERB), [`X`](/languages/es/pos/X)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 144 words</summary>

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


**Dedicated `pos/` pages (17)**: [`ADJ`](/languages/it/pos/ADJ), [`ADP`](/languages/it/pos/ADP), [`ADV`](/languages/it/pos/ADV), [`AUX`](/languages/it/pos/AUX_), [`CCONJ`](/languages/it/pos/CCONJ), [`DET`](/languages/it/pos/DET), [`INTJ`](/languages/it/pos/INTJ), [`NOUN`](/languages/it/pos/NOUN), [`NUM`](/languages/it/pos/NUM), [`PART`](/languages/it/pos/PART), [`PRON`](/languages/it/pos/PRON), [`PROPN`](/languages/it/pos/PROPN), [`PUNCT`](/languages/it/pos/PUNCT), [`SCONJ`](/languages/it/pos/SCONJ), [`SYM`](/languages/it/pos/SYM), [`VERB`](/languages/it/pos/VERB), [`X`](/languages/it/pos/X)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 212 words</summary>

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
* The euphonic _l’_ before a vowel-initial finite verb form is [`PART`](https://universaldependencies.org/lij/pos/PART), as in _a l’ammia_ “she looks”. Article _l’_ is [`DET`](https://universaldependencies.org/lij/pos/DET), while object-pronoun _l’_ is [`PRON`](https://universaldependencies.org/u/pos/PRON.html).
* [`DET`](https://universaldependencies.org/lij/pos/DET) includes articles, demonstratives, possessives and quantifiers used with nouns. Ligurian partitive articles are single determiners rather than preposition-article multiword tokens; see the [`DET`](https://universaldependencies.org/lij/pos/DET) for more details.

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


## 5. Grew Query Results (51 Curated Treebanks, UD v2.19)

Expand any query suite below to inspect copyable Grew patterns, `universal.grew.fr` links, 14-language summaries, editable 51-treebank tables, and matched example sentences.

<details id="q01-part-tag" class="ud-texts-box grew-query-box">
<summary><strong>01. PART tag usage &amp; lemma inventory</strong> — 1 pattern · 20,557 matches in 11/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q01-part-tag.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q01-part-tag.csv)

Tests how each Romance treebank uses `PART` — checking the 7-way split documented across Romance (negators, `fr-ParTUT` `ne`, `it` English `'s`, `lij` euphonic `l'`, `oc`/`pro` Gascon enunciatives, `sc` `nanca`, `scn` `a`, `ro` `să`/`nu`, `gl-CTG` vs. `TreeGal`, `ca`/`es` stale `no` claim).

### Grew Queries

#### 1. All `PART` tokens

```text
pattern { X [upos=PART] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5Bupos%3DPART%5D%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | All `PART` tokens | Top `X.lemma` (All `PART` tokens) |
|---|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | 0 | — |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **40** | `hola` (5), `ex` (4), `not` (4), `re` (3), `l` (2) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **190** | `ne` (190) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **688** | `non` (683), `senon` (3), `föhn` (1), `ln` (1) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **155** | `o` (75), `oh` (33), `'s` (28), `proto` (5), `tris` (3) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **568** | `se` (286), `ex` (100), `vice` (42), `pré` (28), `claro` (7) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **18,530** | `să` (13,584), `a` (2,682), `nu` (2,193), `sine` (28), `avea` (18) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **134** | `l'` (134) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **153** | `que` (132), `non` (7), `e` (5), `de` (3), `n` (2) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **1** | `nanca` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **45** | `a` (45) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | 0 | — |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | 0 | — |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **53** | `que-` (36), `que` (15), `-que` (1), `qe` (1) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **20,557** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q01-part-tag.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q01-part-tag.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">All <code>PART</code> tokens</th>
<th class="lang-ud">Top <code>X.lemma</code> (All <code>PART</code> tokens)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>190</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ne</code> (190)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>688</strong></td>
<td class="lang-gl" style="text-align:left;"><code>non</code> (683), <code>senon</code> (3), <code>föhn</code> (1), <code>ln</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>26</strong></td>
<td class="lang-it" style="text-align:left;"><code>&#x27;s</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it" style="text-align:left;"><code>&#x27;s</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>109</strong></td>
<td class="lang-it" style="text-align:left;"><code>o</code> (75), <code>oh</code> (33), <code>ohi</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>12</strong></td>
<td class="lang-it" style="text-align:left;"><code>proto</code> (5), <code>tris</code> (3), <code>ex</code> (2), <code>pre</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>7</strong></td>
<td class="lang-it" style="text-align:left;"><code>avanti</code> (3), <code>ci</code> (1), <code>&#x27;s</code> (1), <code>via</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>134</strong></td>
<td class="lang-lij" style="text-align:left;"><code>l&#x27;</code> (134)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>153</strong></td>
<td class="lang-oc" style="text-align:left;"><code>que</code> (132), <code>non</code> (7), <code>e</code> (5), <code>de</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>53</strong></td>
<td class="lang-pro" style="text-align:left;"><code>que-</code> (36), <code>que</code> (15), <code>-que</code> (1), <code>qe</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>3</strong></td>
<td class="lang-pt" style="text-align:left;"><code>pré</code> (1), <code>anti</code> (1), <code>pós</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>565</strong></td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (286), <code>ex</code> (100), <code>vice</code> (42), <code>pré</code> (27)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>4,885</strong></td>
<td class="lang-ro" style="text-align:left;"><code>să</code> (2,409), <code>nu</code> (1,626), <code>a</code> (840), <code>o</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>1,189</strong></td>
<td class="lang-ro" style="text-align:left;"><code>nu</code> (563), <code>să</code> (324), <code>a</code> (302)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>12,456</strong></td>
<td class="lang-ro" style="text-align:left;"><code>să</code> (10,851), <code>a</code> (1,540), <code>sine</code> (28), <code>avea</code> (18)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>1</strong></td>
<td class="lang-sc" style="text-align:left;"><code>nanca</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>45</strong></td>
<td class="lang-scn" style="text-align:left;"><code>a</code> (45)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>38</strong></td>
<td class="lang-es" style="text-align:left;"><code>hola</code> (5), <code>ex</code> (4), <code>re</code> (3), <code>l</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>2</strong></td>
<td class="lang-es" style="text-align:left;"><code>not</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (11 examples)</summary>

- **`es-GSD`** (`es-dev-001-s436`): **Hola** , la recomiendo 100 % yo le sulo comprar postes para las vallas y puertas tambien y es de lo mejorcito en precio y con muy buena calidad de acabado .
- **`fr-ParTUT`** (`fr_partut-ud-2`): Creative Commons **n'** est pas un cabinet d' avocats et ne fournit pas de services de conseil juridique .
- **`gl-CTG`** (`dev-17`): … cancro de mama e normal que a paciente chore e **non** se considera prexudicial , posto que as bagoas axudaran a aliviar o estres que esta …
- **`it-ISDT`** (`isst_tanl-509`): Il messaggio che l' economista italoamericano manda da Martha **'s** Vineyard , l' isoletta di il Massachusetts dove da anni trascorre le vacanze estive , è chiarissimo :
- **`pt-Bosque`** (`CF565-2`): … conteudista , derivava de as experiências realizadas em o período **pré** 64 por os Centros Populares de Cultura ( CPCs ) , ligados a a União …
- **`ro-RRT`** (`dev-1`): … , Winston Smith , cu bărbia înfundată în piept pentru **a** scăpa de vântul care -l lua pe sus , se strecură iute prin ușile de …
- **`lij-GLT`** (`bdl-c00-p003-s001`): … a quæ daggo replica , e no capiscio comm' a **l'** é che no m' aggiæ mandou o conto de sta spediçion insemme à l' atro …
- **`oc-TTB`** (`Lavit_Hont_gascon.conllu.s35`): Rénder l' amna **que** va , rénder l' amna non vòu pas .
- **`sc-ContSar`** (`mannoi-103`): - A dolu mannu miu ! - cuffrimat Mossaforte - su mere non mi cheret prus ca **nanca** no apo fattu bona guardia .
- **`scn-STB`** (`amarasapi_10`): « Ma com' avissi **a** fari , ca cu ḍḍa facci janca cirusa già u tabbutu ti pozzu 'ccuminzari a 'bbirsari ! »
- **`pro-CorAG`** (`1214-1342_Deux_1_1_7_106_1`): **Que** li homes de la terra foren compillitz edifficar lo castet de Blanhac a lurs propres …

</details>

</details>

### Related Grew Queries in Other UD Sections

- [**10. Participles & gerunds (VERB vs. ADJ vs. NOUN)**](/ud-structure/02-morphology?id=q10-participles-and-gerunds) *(in 1.2 Morphology)*
