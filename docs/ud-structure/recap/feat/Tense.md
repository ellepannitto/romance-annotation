# `Tense` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Tense.html)

## UD General Definition

**`Tense`** — *tense* ([UD General ↗](https://universaldependencies.org/u/feat/Tense.html))

**Universal values:** `Fut`, `Imp`, `Past`, `Pqp`, `Pres`

> Tense is typically a feature of [verbs](https://universaldependencies.org/u/pos/VERB.html).
> It may also occur with other parts of speech
> ([nouns](https://universaldependencies.org/u/pos/NOUN.html), [adjectives](https://universaldependencies.org/u/pos/ADJ.html), [adverbs](https://universaldependencies.org/u/pos/ADV.html)),
> depending on whether borderline word forms such as participles
> are classified as verbs or as the other category.
>
> Tense is a feature that specifies the time when the action took /
> takes / will take place, in relation to a reference point.
> The reference is often the moment of producing the sentence,
> but it can be also another event in the context.
> In some languages (e.g. English),
> some tenses are actually combinations of tense and
> [aspect](Aspect). In other languages (e.g. Czech), aspect and tense
> are separate, although not completely independent of each other.

**Documented in 3/14 curated varieties**: [`es`](/languages/es/feat/Tense), [`fr`](/languages/fr/feat/Tense), [`it`](/languages/it/feat/Tense)

No dedicated `feat/Tense.md` page in: `ca`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | tense | 218 | 0 | [`es/feat/Tense`](/languages/es/feat/Tense) |
| **French** | `fr` | Tier 1 | tense | 93 | 0 | [`fr/feat/Tense`](/languages/fr/feat/Tense) |
| **Italian** | `it` | Tier 1 | tense | 90 | 0 | [`it/feat/Tense`](/languages/it/feat/Tense) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Tense.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Tense.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 205 words</summary>

*Shortdef: tense* · [Open original page](/languages/es/feat/Tense)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Imp">Imp</a></td>
  <td><a href="#Pres">Pres</a></td>
  <td><a href="#Past">Past</a></td>
  <td><a href="#Fut">Fut</a></td>
</tr>
</table>

`Tense` is an inflectional feature of [verbs](VERB) and [auxiliaries](AUX) that specifies the time when the action took / takes / will take place, in relation to the current moment or to another action in the utterance.


**<a name="Imp">`Imp`</a>: imperfect tense**

The imperfect past tense denotes actions that were ongoing or used to occur in the past.

**Examples**

* _Yo hablaba español._ "I used to speak Spanish."
* _Ellos leían el libro._ "They were reading the book."


**<a name="Pres">`Pres`</a>: present tense**

The present tense denotes actions that are happening right now or that usually happen.

**Examples**

* _Yo hablo español._ "I speak Spanish."
* _Ellos leen el libro._ "They read the book."


**<a name="Past">`Past`</a>: past tense**

The preterite past tense denotes actions that occurred at a specific time in the past.

**Examples**

* _Yo hablé español._ "I spoke Spanish."
* _Ellos leyeron el libro._ "They read the book."


**<a name="Fut">`Fut`</a>: future tense**

The future tense denotes actions that will happen after the current moment.

**Examples**

* _Yo hablaré español._ "I will speak Spanish."
* _Ellos leerán el libro._ "They will read the book."

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 80 words</summary>

*Shortdef: tense* · [Open original page](/languages/fr/feat/Tense)

`Tense` only occurs on verbs in French, with one of the four following values: Past, Pres, Fut or Imp.

**<a name="Past">`Past`</a>: simple past tense**

**Examples**

* _j'<b>eus</b> une pomme_ "I had an apple"

**<a name="Imp">`Imp`</a>: imperfect past tense**

**Examples**

* _j'<b>avais</b> une pomme_ "I had an apple"

**<a name="Pres">`Pres`</a>: present tense**

**Examples**

* _j'<b>ai</b> une pomme_ "I have an apple"

**<a name="Fut">`Fut`</a>: future tense**

**Examples**

* _j'<b>aurai</b> une pomme_ "I will have an apple"

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 77 words</summary>

*Shortdef: tense* · [Open original page](/languages/it/feat/Tense)

Tense is a feature of [verbs](u-pos/VERB).

**<a name="Past">`Past`</a>: past tense**

**Examples**

* _Lui <b>andò</b> a casa_ "he went home"

**<a name="Pres">`Pres`</a>: present tense**

The present tense denotes actions that are happening right now or that
usually happen.

**Examples**

* _Lui <b>va</b> a casa_ "he goes home"

**<a name="Fut">`Fut`</a>: future tense**

**Examples**

* _<b>andrà</b> a casa_ "he/she will go home"

**<a name="Imp">`Imp`</a>: imperfect**

**Examples**

* _<b>andava</b> a casa_ "he/she was going home"

</details>

</details>
