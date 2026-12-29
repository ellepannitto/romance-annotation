# `AUX` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/AUX_.html)

## UD General Definition

**`AUX`** — *auxiliary* ([UD General ↗](https://universaldependencies.org/u/pos/AUX_.html))

> An auxiliary is a function word that accompanies the lexical verb of a
> verb phrase and expresses grammatical distinctions not carried by the
> lexical verb, such as person, number, tense, mood, aspect, voice or evidentiality.
> It is often a verb (which may have non-auxiliary uses as well) but many languages
> have nonverbal TAMVE markers and these should also be tagged `AUX`. The class `AUX`
> also include copulas (in the narrow sense of pure linking words for nonverbal predication).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/07-simple-clauses?id=q04-aux-and-modals">04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) &amp; stale auxpass</a> <em>(2.2 Simple clauses)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q05-copula-constructions">05. Copula constructions (cop lemma inventory)</a> <em>(2.2 Simple clauses)</em></li></ul></div>

**Documented in 5/14 curated varieties**: [`es`](/languages/es/pos/AUX_), [`fr`](/languages/fr/pos/AUX_), [`it`](/languages/it/pos/AUX_), [`pt`](/languages/pt/pos/AUX_), [`fro`](/languages/fro/pos/AUX_)

No dedicated `pos/AUX_.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | auxiliary verbs | 226 | 0 | [`es/pos/AUX_`](/languages/es/pos/AUX_) |
| **French** | `fr` | Tier 1 | auxiliary verb | 225 | 0 | [`fr/pos/AUX_`](/languages/fr/pos/AUX_) |
| **Italian** | `it` | Tier 1 | auxiliary verb | 154 | 0 | [`it/pos/AUX_`](/languages/it/pos/AUX_) |
| **Portuguese** | `pt` | Tier 1 | auxiliary verb | 69 | 0 | [`pt/pos/AUX_`](/languages/pt/pos/AUX_) |
| **Old French** | `fro` | Tier 3 | auxiliary verb | 78 | 0 | [`fro/pos/AUX_`](/languages/fro/pos/AUX_) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/AUX_.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/AUX_.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 222 words</summary>

*Shortdef: auxiliary verbs* · [Open original page](/languages/es/pos/AUX_)

An auxiliary verb, as the name suggests, assists the main verb in a sentence. Its primary function is not to convey a semantic meaning but to deliver grammatical or functional details including tense, aspect, mood, number, person, and voice. A defining characteristic of auxiliary verbs is that they do not subcategorize for the subject or other sentence complements.

In Spanish, typical examples of auxiliary verbs include _ser_ and _estar_ "to be" used as copulas, _haber_ for perfect tenses, and modal verbs like _poder_ "can" and _deber_ "must". However, it's essential to note that if a verb retains its semantic content, it's classified as a VERB and not an AUX, as might be the case with _coser_ "to sew".

Moreover, some verbs, termed _semiauxiliars,_ partake in periphrastic constructions, contributing to the overall meaning of the verb phrase. Despite their supportive role, these semiauxiliars might still be tagged as VERBS due to their maintained semantic contribution.

* Spanish auxiliary verbs ([`AUX`](https://universaldependencies.org/es/pos/AUX_)) are:
  * _ser_ and _estar_ “to be”, used as copulas
  * _ser_ “to be” for the passive (_la sentencia fue publicada_ “the sentence was published”)
  * _estar_ “to be” for the progressive (_mis hijos están estudiando inglés_ “my children are studying English”)
  * _haber_ “to be/have” for the perfect tenses (_ha venido hoy_ “he came today”)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 219 words</summary>

*Shortdef: auxiliary verb* · [Open original page](/languages/fr/pos/AUX_)

**Definition**
An auxiliary verb is a verb that accompanies the lexical verb of a verb phrase and expresses grammatical distinctions not carried by the lexical verb, such as person, number, tense, mood, aspect, and voice.

French auxiliary verbs can be divided into tense, passive and causative auxiliaries

**Delimitation**

At the opposite of the original Google annotation and the universal UD guidelines, French corpora don't use modal auxiliaries.
Verbs likes _savoir_, _pouvoir_, _devoir_, _vouloir_, _falloir_, _voir_, _aimer_, _souhaiter_ are considered as normal verbs.

French corpora has just three main auxiliary verb ([`AUX`](https://universaldependencies.org/fr/pos/AUX_))

 - *être* (to be) is used as a copule, as a tense auxiliary and as a passive auxiliary,
 - *avoir* (to have) is used as a tense auxiliary,
 - *faire* (to make) is used in causative constructions.

There are a few other lemmas which can be annotated as ([`AUX`](https://universaldependencies.org/fr/pos/AUX_)):
 - *voir* (to see) in the specific meaning of *se voir* (to be awarded)
   - ex: *il se voit décerner le grade de docteur en théologie.* (he was awarded the degree of Doctor of Theology.)
 - *refaire* (to make again) when it is used in a causative construction
   - ex: *on a mis du temps à le refaire revenir chez nous* (it took us a long time to get him back home)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 147 words</summary>

*Shortdef: auxiliary verb* · [Open original page](/languages/it/pos/AUX_)

**Definition**

Italian auxiliary verbs can be divided into:
- copulas
- _stare_ in "sto arrivando"
- tense auxiliaries, used to form compound tenses represented by _avere_ "to have" and _essere_ "to be";
- passive auxiliaries, used to form passive verb forms represented by _essere_ "to be" and _venire_ lit. "to come".

Following the UD guidelines, Italian modal verbs are handled as modal auxiliaries (e.g. _potere_ "can", _dovere_ "must").

**Corresponding language-specific part-of-speech tags**

VA: Auxiliary verb, copula

VM: Modal verb

**Examples**

- Tense auxiliaries: _<b>ha</b> fatto_ "he has done", _<b>è</b> arrivato_ "he has arrived", _<b>sarà</b> finito_ "it will be finished"
- Passive auxiliaries: _<b>fu</b> distrutto_ "it was destroyed", _<b>è stato</b> comprato_ "it has been bought"
- Modal auxiliaries: _<b>dovrebbe</b> fare_ "he should do", _<b>può</b> avere successo_ "he can have success"
- Copulas: _<b>è</b> una ragazza intelligente_ "she is a smart girl"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 63 words</summary>

*Shortdef: auxiliary verb* · [Open original page](/languages/pt/pos/AUX_)

**Definition**

An auxiliary verb is a verb that accompanies the lexical verb of a verb phrase and expresses grammatical distinctions not carried by the lexical verb, such as person, number, tense, mood, aspect, and voice.


**Examples**

- Tense auxiliary: _ir_ (futuro perifrástico),
- Modal auxiliary (+ infinitive): _poder_, _dever_, _continuar_,
- Passive auxiliary: _ser_, _ter_, _ir_.

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 72 words</summary>

*Shortdef: auxiliary verb* · [Open original page](/languages/fro/pos/AUX_)

**Definition**

An auxiliary verb is a verb that accompanies the lexical verb of a verb phrase and expresses grammatical distinctions not carried by the lexical verb, such as person, number, tense, mood, aspect, and voice.
Semi auxiliaries are annotated `AUX` too (voloir, devoir, povoir, savoir, soloir).
**Examples**

- _les espices terriennes i <b>fussent</b> espandues_
- _grant honor lor <b>avoit</b> fete_
- _je le <b>puisse</b> veoir_

</details>

</details>
