<!-- Editable language-specific texts for `pos/VERB` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: verb* · [Open original page](/languages/es/pos/VERB)

**Definition**

Spanish verbs play a central role in sentence structure and are characterized by their conjugation patterns, which
reflect person, number, tense, mood, and aspect.

It is important to note that the VERB tag is used for main verbs (content verbs) but not for auxiliary verbs and
copulas. Instead, the [`AUX`](https://universaldependencies.org/languages/es/pos/AUX_) tag is assigned to these verbs. Auxiliary verbs help form compound tenses, passive voice,
and other grammatical constructions, while copulas serve as linking verbs, often expressing states or conditions.
In the case of Spanish, the copula verbs _ser_ and _estar_ "to be" are generally tagged as AUX when they function
as linking verbs.

Note that in Spanish, participles are word forms that may share properties and usage of adjectives and verbs.
Depending on context, they may be classified as either VERB or [`ADJ`](https://universaldependencies.org/languages/es/pos/ADJ). Similarly, infinitives  can be either VERB or
[`NOUN`](https://universaldependencies.org/languages/es/pos/NOUN); _comer_ "to eat" could be a verb (`VerbForm=Inf`) or a noun in a context like _el comer_ "the eating".

**Spanish enclitics**

In Spanish, clitics are pronouns that attach to verbs as enclitics, functioning as reflexive, direct object, or
indirect 'object' ([`obl`](https://universaldependencies.org/u/dep/obl.html)) pronouns. They agree in person, number, and sometimes gender with their referents.
The UD framework handles clitics as separate tokens with their own part-of-speech tags and dependency relations.
Enclitics create orthographic words by combining multiple syntactic words, and the UD framework uses a two-level
scheme to manage tokenization and word segmentation, represented in the CoNLL-U format:

Consider the sentence _Vámonos al mar_ "Let's go to the sea":

Syntactic words: [Vamos, nos, a, el, mar]
Orthographic words: [Vámonos, al, mar]

Here is the CoNLL-U representation of the sentence, including the multi-word tokens:

```conllu
**text = Vámonos al mar**
**text_en = Let's go to the sea**
1-2 Vámonos      _           _       _   _                                                   _   _       _   _
1   Vamos        ir          VERB    _   Mood=Imp|Number=Plur|Person=1|VerbForm=Fin          0   root    _   _
2   nos          nos         PRON    _   Number=Plur|Person=1|PronType=Prs                   1   obj     _   _
3-4 al           _           _       _   _                                                   _   _       _   _
3   a            a           ADP     _   _                                                   5   case    _   _
4   el           el          DET     _   Definite=Def|Gender=Masc|Number=Sing|PronType=Art   5   det     _   _
5   mar          mar         NOUN    _   Gender=Masc|Number=Sing                             1   obl     _   _
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:30 CET -->

## French (`fr`)

*Shortdef: verb* · [Open original page](/languages/fr/pos/VERB)

**Definition**

A verb is a member of the syntactic class of words that typically signal events and actions, can constitute a minimal predicate in a clause, and govern the number and types of other constituents which may occur in the clause.

The tag `VERB` is reserved for full lexical verbs, while auxiliary verbs are tagged `AUX`.

**Examples**

- _je <b>vois</b>_ "I <b>see</b>"
- _à <b>lire</b>_ "to <b>read</b>"
- _en <b>marchant</b>_ "<b>walking</b>"
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:30 CET -->

## Italian (`it`)

*Shortdef: verb* · [Open original page](/languages/it/pos/VERB)

**Definition**

A verb is a member of the syntactic class of words typically denoting events and actions, constituting a minimal predicate in a clause, governing the number and types of dependents which may occur in the clause. In Italian verbs are associated with grammatical properties such as: tense, mood and person, which can either be expressed inflectionally or using auxiliary verbs or particles.

Note that the `VERB` tag covers main verbs (content verbs) but it does not cover auxiliary verbs and, **from version 2**, copulas, for which the [`AUX`](https://universaldependencies.org/languages/it/pos/AUX_) tag is used. 

Participles used as adjectives are classified as [`ADJ`](https://universaldependencies.org/languages/it/pos/ADJ).


**Corresponding language-specific part-of-speech tags**

V:	Main verb


**Examples**

- _correre_ "run", _mangiare_ "eat"
- _corse_ "ran", _mangiò_ "ate"
- _correndo_ "running", _mangiando_ "eating"
- è stata _mangiata_ "(has been) eaten"
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:30 CET -->

## Portuguese (`pt`)

*Shortdef: verb* · [Open original page](/languages/pt/pos/VERB)

**Definition**

A verb is a member of the syntactic class of words that typically
signal events and actions, can constitute a minimal predicate in a
clause, and govern the number and types of other constituents which
may occur in the clause. Verbs are often associated with grammatical
categories like tense, mood, aspect and voice, which can either be
expressed inflectionally or using auxilliary verbs or particles.

Note that the `VERB` tag covers main verbs _(content verbs)_ and
_copulas_ but it does not cover _auxiliary verbs_, for which there is
the [`AUX`](https://universaldependencies.org/languages/pt/pos/AUX_) tag. Auxiliares are verbs that are used in verb phrases expressing 
only grammatical function (as tense or mood) and do not have semantic content. 
For example, _estava comendo_ ("was eating"), where "estar/be" is the auxiliary verb.

Portuguese traditional grammar also considers as auxiliary some verbs that in English would not be considered so, such as
_começar, acabar, permanecer_ ("begin, finish, stay") as in  _começou a fazer_ ("began to do"), 
where  "começar/begin" is  auxiliar.

Note that we can have more than one auxiliary in a verbal phrase. A simple example would be
_tendo sido nomeado_ ("had been appointed") where both "tendo" and "sido" are auxiliaries. 
Again a Portuguese only example would be _parece estar a influenciar_, ("seems to be influencing"),
where "parece" and "estar" would be tagged as auxiliaries.


Note that _participles_ are word forms that may share properties and
usage of adjectives and verbs. Depending on language and context, they
may be classified as either `VERB` or [`ADJ`](https://universaldependencies.org/languages/pt/pos/ADJ), e.g. "nomeado/appointed".

_Gerunds_ ("comendo/eating") and _infinitives_ ("nomear/appoint") are classified as `VERB`.

<!-- Note that there are verb forms such as _transgressives_ or _adverbial
participles_ that share properties and usage of adverbs and
verbs. Depending on language and context, they may be classified as
either `VERB` or [`ADV`](https://universaldependencies.org/languages/pt/pos/ADV). -->

**Examples**

- _correr, comer_
- _correu, comia_
- _correndo, comendo_

!--
**References**
- Câmara Jr (1979, p. 163-170) for traditional Portuguese grammar
- Wachowitz, T. C. AUXILIARY AND ASPECTUALIZER VERBS: SOME SYNTACTIC AND SEMANTIC DISTINCTIONS, 2007, for a perspective more aligned with English grammar

<!--
- [Loos, Eugene E., et al. 2003. Glossary of linguistic terms: What is a verb?](http://www-01.sil.org/linguistics/GlossaryOfLinguisticTerms/WhatIsAVerbLinguistics.htm)
- [Wikipedia](http://en.wikipedia.org/wiki/Verb) -->
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:30 CET -->

## Old French (`fro`)

*Shortdef: verb* · [Open original page](/languages/fro/pos/VERB)

**Definition**

A verb is a member of the syntactic class of words that typically signal events and actions, can constitute a minimal predicate in a clause, and govern the number and types of other constituents which may occur in the clause.

The tag `VERB` is reserved for full lexical verbs, while auxiliary verbs are tagged `AUX`.

**Examples**

- _li compaignon se <b>leverent</b> de leur siege_
- _et <b>trova</b> le non Galaad qu' il <b>desirroit</b> mout a <b>savoir</b>_
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:30 CET -->
