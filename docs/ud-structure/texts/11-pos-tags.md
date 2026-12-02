<!-- Editable language-specific documentation texts for: 3.1. POS tags -->
<!-- Add inline notes anywhere on their own line using: @NoteYourName: your comment -->
<!-- Example: @NoteLudovica: this section is useless because it's not language-specific -->

## Catalan (`ca`)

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

## Spanish (`es`)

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

## French (`fr`)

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

## Galician (`gl`)

**Source: `index.md` — Tags** ([open full Galician docs](/languages/gl/))

* Galician uses all 17 universal tags. However, note that [`PART`](https://universaldependencies.org/u/pos/PART.html) is only used in the Galician treebank.
* Auxiliar verbs ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)) are tagged when they behave as copula (e.g., *ser* and *estar*) as well as in verbal periphrases and other constructions where they depend on the main verb (e.g., "*poderían* chegar").
* The tag [`DET`](https://universaldependencies.org/u/pos/DET.html) is used for articles and pronominal words used with a determiner function, including possessives. The tag [`PRON`](https://universaldependencies.org/u/pos/PRON.html) is reserved for pronouns occurring as the head of a noun phrase.

For more information, see the README file of each Galician UD treebank.

## Italian (`it`)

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


<!--For more information, see the list of [Italian POS tags](pos-index.md).-->

**Dedicated `pos/` pages (17)**: [`ADJ`](/languages/it/pos/ADJ), [`ADP`](/languages/it/pos/ADP), [`ADV`](/languages/it/pos/ADV), [`AUX`](/languages/it/pos/AUX_), [`CCONJ`](/languages/it/pos/CCONJ), [`DET`](/languages/it/pos/DET), [`INTJ`](/languages/it/pos/INTJ), [`NOUN`](/languages/it/pos/NOUN), [`NUM`](/languages/it/pos/NUM), [`PART`](/languages/it/pos/PART), [`PRON`](/languages/it/pos/PRON), [`PROPN`](/languages/it/pos/PROPN), [`PUNCT`](/languages/it/pos/PUNCT), [`SCONJ`](/languages/it/pos/SCONJ), [`SYM`](/languages/it/pos/SYM), [`VERB`](/languages/it/pos/VERB), [`X`](/languages/it/pos/X)

## Portuguese (`pt`)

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

## Romanian (`ro`)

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

## Ligurian (`lij`)

**Source: `index.md` — Tags** ([open full Ligurian docs](/languages/lij/))

* Common auxiliaries ([`AUX`](https://universaldependencies.org/u/pos/AUX.html)) are _ëse_ “to be”, _avei_ “to have”, _dovei_ “must”, _poei_ “can”, _savei_ “to know”, and _voei_ “to want”. _Vegnî_ and _an(d)â_ are also `AUX` when they form part of a passive. Independent lexical uses of these verbs are [`VERB`](https://universaldependencies.org/u/pos/VERB.html).
* The euphonic _l’_ before a vowel-initial finite verb form is [`PART`](https://universaldependencies.org/languages/lij/pos/PART), as in _a l’ammia_ “she looks”. Article _l’_ is [`DET`](https://universaldependencies.org/languages/lij/pos/DET), while object-pronoun _l’_ is [`PRON`](https://universaldependencies.org/u/pos/PRON.html).
* [`DET`](https://universaldependencies.org/languages/lij/pos/DET) includes articles, demonstratives, possessives and quantifiers used with nouns. Ligurian partitive articles are single determiners rather than preposition-article multiword tokens; see the [`DET`](https://universaldependencies.org/languages/lij/pos/DET) for more details.

**Dedicated `pos/` pages (2)**: [`DET`](/languages/lij/pos/DET), [`PART`](/languages/lij/pos/PART)

## Occitan (`oc`)

**Source: `index.md` — Tags** ([open full Occitan docs](/languages/oc/))

All UD tags are allowed for Occitan.

The Gascon varieties of Occitan have so-called *enunciative particles*, which are positioned in front of the verb and which signal the modality of a clause or sentence. These are annotated as *PART*.

The only verbs considered as auxiliairies are *aver* (*to have*) and *èsser* (*to be*) and their variants. They are considered as auxiliairies when they are part of a complex verb form, in which case they carry the TAM markers.

---

## Sardinian (`sc`)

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

## Sicilian (`scn`)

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

## Old French (`fro`)

**Dedicated `pos/` pages (13)**: [`ADJ`](/languages/fro/pos/ADJ), [`ADP`](/languages/fro/pos/ADP), [`ADV`](/languages/fro/pos/ADV), [`AUX`](/languages/fro/pos/AUX_), [`CCONJ`](/languages/fro/pos/CCONJ), [`DET`](/languages/fro/pos/DET), [`INTJ`](/languages/fro/pos/INTJ), [`NOUN`](/languages/fro/pos/NOUN), [`NUM`](/languages/fro/pos/NUM), [`PRON`](/languages/fro/pos/PRON), [`PROPN`](/languages/fro/pos/PROPN), [`SCONJ`](/languages/fro/pos/SCONJ), [`VERB`](/languages/fro/pos/VERB)

## Middle French (`frm`)

**Source: `index.md` — Tags** ([open full Middle French docs](/languages/frm/))

* All UD tags are allowed but ``PART`` is not used in Middle French.

* Participles are tagged as ``VERB`` even when they do not have dependents.

## Old Occitan (`pro`)

**Source: `index.md` — Tags** ([open full Old Occitan docs](/languages/pro/))

All UD tags are allowed for Old Occitan.

In Old Gascon, the emerging enunciative particle "que" signalling an affirmative sentence is annotated as PART.
As in Modern Occitan, only the verbs "to have" (aver) and "to be" (èser, modern "esser") are considered auxiliaries.
Participles without dependents are annotated as ADJ.
