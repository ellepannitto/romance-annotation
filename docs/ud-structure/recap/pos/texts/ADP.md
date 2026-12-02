<!-- Editable language-specific texts for `pos/ADP` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: adposition* · [Open original page](/languages/es/pos/ADP)

**Definition**

The ADP tag is used exclusively for prepositions in Spanish, as the language does not have postpositions. Prepositions typically precede a noun or pronoun and provide additional information about its role in the sentence. They can indicate location, direction, time, manner, or other relationships.

List of prepositions in Spanish:

* _a_ "to, at"
* _ante_ "before, in the presence of"
* _bajo_ "under, below"
* _cabe_ "beside"
* _con_ "with"
* _contra_ "against"
* _de_ "of, from"
* _desde_ "since, from"
* _en_ "in, on, at"
* _entre_ "between, among"
* _hacia_ "toward"
* _hasta_ "until, up to"
* _para_ "for, in order to"
* _por_ "by, for, through"
* _según_ "according to"
* _sin_ "without"
* _sobre_ "on, over, about"
* _tras_ "after, behind"

Note that some prepositions can be followed by a pronoun, creating contractions. In Universal Dependencies, these contractions are represented as multi-word tokens, with each part assigned its original POS tag. Here are two examples of sentences featuring the contractions _al_ (a + el) "to the" and _del_ (de + el) "of/from the", which are the two typical contractions with prepositions in Spanish.

**Example 1**

```
**text = Vamos al parque**
**text_en = Let's go to the park**
1     Vamos    ir       VERB
2-3   al       _        _
2     a        a        ADP
3     el       el       DET
4     parque   parque   NOUN
```

**Example 2**

```
**text = La llave está debajo del coche**
**text_en = The key is under the car**
1     La       el       DET
2     llave    llave    NOUN
3     está     estar    AUX
4     debajo   debajo   ADP
5-6   del      _        _
5     de       de       ADP
6     el       el       DET
7     coche    coche    NOUN
```

In both examples, the contractions _al_ and _del_ are represented as multi-word tokens (2-3 and 5-6, respectively), with each part assigned its original POS tag (ADP for _a_ and _de_ DET for "el").

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:24 CET -->

## French (`fr`)

*Shortdef: adposition* · [Open original page](/languages/fr/pos/ADP)

**Definition**

Adposition is a cover term for prepositions and postpositions. French has only prepositions.

**Examples**

- _pour_ "for"
- _de_ "of, to"
- _à_ "to"
- _dans_ "in"
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:24 CET -->

## Italian (`it`)

*Shortdef: adposition* · [Open original page](/languages/it/pos/ADP)

**Definition**

Adposition is a cover term for prepositions and postpositions.
In Italian, there are only _prepositions_.

Italian prepositions can take the form of fixed multi-word
expressions, such as _invece di_ "instead of", _a causa di_ "because of", _davanti a_ "in front of". The
component words are then still tagged according to their basic use
(i.e. _a_ is `ADP`, _causa_ is [`NOUN`](https://universaldependencies.org/languages/it/pos/NOUN), _di_ is `ADP`) and their status as a
multi-word expression is accounted for at the level of syntactic annotation.
See [`fixed`](https://universaldependencies.org/languages/it/dep/fixed) for more details on the representation of multi-word expressions.

Italian prepositions are also used for introducing non-finite clausal complements, as in _Maria ha deciso <b>di</b> partire_ "Mary decided to leave" or _Maria è andata <b>a</b> congratularsi con loro_ "Mary went to congratulate them".

Italian distinguishes between simple and articulated prepositions: note however that to comply with the UD `Tokenization` guidelines the latter are systematically splitted into the following sequence of part-of-speech tags, `ADP` and `DET` (e.g. _nello_ "in the" is splitted into _in_ `ADP` _lo_ `DET`).

**Corresponding language-specific part-of-speech tags**

E:  Preposition 

**Examples**

- _<b>in</b> casa_ "at home"
- _<b>a</b> Milano_ "in Milan"
- _<b>durante</b> la notte_ "during the night"
- _<b>davanti al</b> cancello_ "in front of the gate"
- _ha promesso <b>di</b> invitarlo <b>a</b> cena_ "he promised to invite him to dinner"
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:24 CET -->

## Portuguese (`pt`)

*Shortdef: adposition* · [Open original page](/languages/pt/pos/ADP)

**Definition**

Adposition is a cover term for prepositions and postpositions.
Adpositions belong to a closed set of items that occur before
(preposition) or after (postposition) a complement composed of a noun
phrase, noun, pronoun, or clause that functions as a noun phrase, and
that form a single structure with the complement to express its
grammatical and semantic relation to another unit within a clause.

In many languages, as Portuguese, adpositions can take the form of fixed multiword
expressions, such as _graças a_, _por causa de_ ("thanks to", "because of"). 
<!-- The component words are then still tagged according to their basic use
(_in_ is `ADP`, _spite_ is [`NOUN`](https://universaldependencies.org/languages/pt/pos/NOUN), etc.) and their status as
multiword expressions are accounted for in the syntactic annotation. -->


**Examples**

- _em_, _de_
- _para_, _a_ (preposition)
- _durante_

<!--- ### References

[Loos, Eugene E., et al. 2003. Glossary of linguistic terms: What is an adposition?](http://www-01.sil.org/linguistics/GlossaryOfLinguisticTerms/WhatIsAnAdposition.htm)
- [Wikipedia](http://en.wikipedia.org/wiki/Preposition_and_postposition)-->
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:25 CET -->

## Old French (`fro`)

*Shortdef: adposition* · [Open original page](/languages/fro/pos/ADP)

**Definition**

Adposition is a cover term for prepositions and postpositions.
Sometimes, `DET` and `ADP` are contracted.

**Examples**

- _il sera <b>avec</b> nos_
- _la queste <b>dou</b> Graal_
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:24 CET -->
