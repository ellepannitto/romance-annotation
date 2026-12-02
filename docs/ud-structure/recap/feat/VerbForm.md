# `VerbForm` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/VerbForm.html)

## UD General Definition

**`VerbForm`** — *form of verb or deverbative* ([UD General ↗](https://universaldependencies.org/u/feat/VerbForm.html))

**Universal values:** `Conv`, `Fin`, `Gdv`, `Ger`, `Inf`, `Part`, `Sup`, `Vnoun`

> Even though the name of the feature seems to suggest that it is used
> exclusively with [verbs](https://universaldependencies.org/u/pos/VERB.html), it is not the case. Some verb
> forms in some languages actually form a gray zone between verbs and
> other parts of speech ([nouns](https://universaldependencies.org/u/pos/NOUN.html), [adjectives](https://universaldependencies.org/u/pos/ADJ.html)
> and [adverbs](https://universaldependencies.org/u/pos/ADV.html)). For instance, participles may be either
> classified as verbs or as adjectives, depending on language and
> context. In both cases `VerbForm=Part` may be used to separate them
> from other verb forms or other types of adjectives.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q10-participles-and-gerunds">10. Participles &amp; gerunds (VERB vs. ADJ vs. NOUN)</a></li></ul></div>

**Documented in 3/14 curated varieties**: [`es`](/languages/es/feat/VerbForm), [`fr`](/languages/fr/feat/VerbForm), [`it`](/languages/it/feat/VerbForm)

No dedicated `feat/VerbForm.md` page in: `ca`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | form of verb or deverbative | 266 | 0 | [`es/feat/VerbForm`](/languages/es/feat/VerbForm) |
| **French** | `fr` | Tier 1 | form of verb | 87 | 0 | [`fr/feat/VerbForm`](/languages/fr/feat/VerbForm) |
| **Italian** | `it` | Tier 1 | form of verb or deverbative | 118 | 0 | [`it/feat/VerbForm`](/languages/it/feat/VerbForm) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/VerbForm.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/VerbForm.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 257 words</summary>

*Shortdef: form of verb or deverbative* · [Open original page](/languages/es/feat/VerbForm)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Fin">Fin</a></td>
  <td><a href="#Inf">Inf</a></td>
  <td><a href="#Part">Part</a></td>
  <td><a href="#Ger">Ger</a></td>
</tr>
</table>

Principally, `VerbForm` is an inflectional feature of [verbs](VERB) and [auxiliaries](AUX), however, it is also used as a lexical feature of some [adjectives](ADJ) and [adverbs](ADV).


**<a name="Fin">`Fin`</a>: finite verb**

Verbs that have a non-empty [`Mood`](https://universaldependencies.org/languages/es/feat/Mood) are considered finite.Verbs t Finite verbs are those that are inflected to show agreement with the subject and indicate tense, mood, and sometimes aspect. They typically represent actions or states that are performed or experienced by the subject.

**Examples**

* _Él canta_ "He sings"
* _Ella comió_ "She ate"
* _Él irá_ "He will go"


**<a name="Inf">`Inf`</a>: infinitive**

Infinitive is the citation form of verbs. It is the base form of the verb that appears in dictionaries and serves as a non-finite verb form. Infinitives are often used as the argument of modal and other verbs.

**Examples**

* _cantar_ "to sing"
* _comer_ "to eat"
* _ir_ "to go"


**<a name="Part">`Part`</a>: participle**

Participles are verb forms that can function as adjectives or can be used in verb tense constructions. In Spanish, participles are typically formed by adding the suffixes -ado/-ada or -ido/-ida to the stem of the verb.

**Examples**

* _cantado_ "sung"
* _comido_ "eaten"
* _ido_ "gone"


**<a name="Ger">`Ger`</a>: gerund**

Gerunds are verb forms that function as adverbs or can be used in verb tense constructions. They typically end in -ando or -endo in Spanish.

**Examples**

* _cantando_ "singing"
* _comiendo_ "eating"
* _yendo_ "going"

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 78 words</summary>

*Shortdef: form of verb* · [Open original page](/languages/fr/feat/VerbForm)

In French, `VerbForm` is marked on verbs and can take one of the three following values:

- Fin: finite verb
- Inf: infinitive
- Part: participle

**<a name="Fin">`Fin`</a>: finite verb**

**Examples**

* _j'<b>ai</b> une pomme_ “I <b>have</b> an apple”

**<a name="Inf">`Inf`</a>: infinitive**

**Examples**

* _je dois <b>avoir</b> une pomme_ “I must <b>have</b> an apple”

**<a name="Part">`Part`</a>: participle, verbal adjective**

**Examples**

* _j'ai <b>eu</b> une pomme_ “I have <b>had</b> an apple”

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 107 words</summary>

*Shortdef: form of verb or deverbative* · [Open original page](/languages/it/feat/VerbForm)

**<a name="Fin">`Fin`</a>: finite verb**

**Examples**

* _loro <b>hanno</b>_ "they have"

**<a name="Inf">`Inf`</a>: infinitive**

**Examples**

* _desidero <b>andare</b> a <b>dormire</b>_ "I wish to go to sleep"
* _devo <b>andare</b>_ “I must go”

**<a name="Part">`Part`</a>: participle**

**Examples**

* _potrebbe essersi <b>preparato</b>_ "he could have been prepared";
* _è <b>arrivato</b> tardi_ "he arrived late"
* _<b>appartenenti</b> ad organizzazioni terroristiche_ "members of terroristic organizations"

**<a name="Ger">`Ger`</a>: gerund**

**Examples**

* _Sto <b>sognando</b>_ "I am dreaming"
* _<b>Arrivando</b> tardi si perde il treno_ "Arriving late you miss the train"

**<a name="Conv">`Conv`</a>: converb (traditionally *gerundio*)**

**Examples**

* _<b>tacendo</b> e <b>lagrimando</b>_ "being silent and weeping"

</details>

</details>
