# `ADP` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/ADP.html)

## UD General Definition

**`ADP`** — *adposition* ([UD General ↗](https://universaldependencies.org/u/pos/ADP.html))

> An adposition is a word that links a nominal to its head. Adpositions are often subdivided into prepositions and postpositions depending on whether they precede or succeed the nominal. (In addition, there exist circumpositions, which are discontiguous expressions that enclose the nominal.)
>
> Clarifications on how to distinguish `ADP` from `SCONJ`, `PART` and `VERB`, and on fixed expressions:
>
> * In many languages, words that function as adpositions may also be used to mark adverbial clauses, like [en] _before_ and _after_. 
> If one of the functions is clearly dominant, the tag corresponding to that function (`ADP` or `SCONJ`) should be used for all occurrences,
> and the difference in syntactic function be marked only by the syntactic relation (`case` vs. `mark`).
> If both functions are equally regular, then the tag may alternate with the syntactic relation (`case`/`ADP` vs. `mark`/`SCONJ`).
>
> * Note that in Germanic languages, some prepositions may also function
> as verbal particles, as in _give <b>in</b>_ or _hold <b>on</b>_. They
> are still tagged `ADP` and not `PART`.

**Documented in 5/14 curated varieties**: [`es`](/languages/es/pos/ADP), [`fr`](/languages/fr/pos/ADP), [`it`](/languages/it/pos/ADP), [`pt`](/languages/pt/pos/ADP), [`fro`](/languages/fro/pos/ADP)

No dedicated `pos/ADP.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | adposition | 327 | 0 | [`es/pos/ADP`](/languages/es/pos/ADP) |
| **French** | `fr` | Tier 1 | adposition | 41 | 0 | [`fr/pos/ADP`](/languages/fr/pos/ADP) |
| **Italian** | `it` | Tier 1 | adposition | 229 | 0 | [`it/pos/ADP`](/languages/it/pos/ADP) |
| **Portuguese** | `pt` | Tier 1 | adposition | 165 | 0 | [`pt/pos/ADP`](/languages/pt/pos/ADP) |
| **Old French** | `fro` | Tier 3 | adposition | 40 | 0 | [`fro/pos/ADP`](/languages/fro/pos/ADP) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/ADP.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/ADP.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 315 words</summary>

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

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 34 words</summary>

*Shortdef: adposition* · [Open original page](/languages/fr/pos/ADP)

**Definition**

Adposition is a cover term for prepositions and postpositions. French has only prepositions.

**Examples**

- _pour_ "for"
- _de_ "of, to"
- _à_ "to"
- _dans_ "in"

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 221 words</summary>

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

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 105 words</summary>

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
**Examples**

- _em_, _de_
- _para_, _a_ (preposition)
- _durante_

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 33 words</summary>

*Shortdef: adposition* · [Open original page](/languages/fro/pos/ADP)

**Definition**

Adposition is a cover term for prepositions and postpositions.
Sometimes, `DET` and `ADP` are contracted.

**Examples**

- _il sera <b>avec</b> nos_
- _la queste <b>dou</b> Graal_

</details>

</details>
