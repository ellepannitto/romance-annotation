# `Mood` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Mood.html)

## UD General Definition

**`Mood`** — *mood* ([UD General ↗](https://universaldependencies.org/u/feat/Mood.html))

**Universal values:** `Adm`, `Cnd`, `Des`, `Imp`, `Ind`, `Int`, `Irr`, `Jus`, `Nec`, `Opt`, `Pot`, `Prp`, `Qot`, `Sub`

> Mood is a feature that expresses modality and subclassifies finite
> verb forms.

**Documented in 3/14 curated varieties**: [`es`](/languages/es/feat/Mood), [`fr`](/languages/fr/feat/Mood), [`it`](/languages/it/feat/Mood)

No dedicated `feat/Mood.md` page in: `ca`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | mood | 339 | 0 | [`es/feat/Mood`](/languages/es/feat/Mood) |
| **French** | `fr` | Tier 1 | mood | 179 | 0 | [`fr/feat/Mood`](/languages/fr/feat/Mood) |
| **Italian** | `it` | Tier 1 | mood | 178 | 0 | [`it/feat/Mood`](/languages/it/feat/Mood) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Mood.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Mood.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 326 words</summary>

*Shortdef: mood* · [Open original page](/languages/es/feat/Mood)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Ind">Ind</a></td>
  <td><a href="#Imp">Imp</a></td>
  <td><a href="#Sub">Sub</a></td>
  <td><a href="#Cnd">Cnd</a></td>
</tr>
</table>

Mood is a feature that expresses modality and subclassifies finite verb forms. It is an inflectional feature of [auxiliaries](AUX) and [verbs](VERB).


**<a name="Ind">`Ind`</a>: indicative**

The indicative can be considered the default mood. A verb in indicative merely states that something happens, has
happened or will happen, without adding any attitude of the speaker.

**Examples**

* _Yo hablo español._ "I speak Spanish."
* _Ellos comieron pizza._ "They ate pizza."
* _Nosotros iremos al cine._ "We will go to the movies."


**<a name="Imp">`Imp`</a>: imperative**

The speaker uses imperative to order or ask the addressee to do the action of the verb.
Note that the form labeled as imperative is used in positive polarity, while in negative commands the subjunctive
form is used instead.

**Examples**

* _Habla más despacio._ "Speak more slowly."
* _Come tu cena._ "Eat your dinner."
* _Vayan a casa._ "Go home."


**<a name="Sub">`Sub`</a>: subjunctive**

The subjunctive mood is used to express various states of unreality such as doubt, possibility, necessity, or action that has not yet occurred.
Furthermore, it is used in negative commands.

**Examples**

* _Espero que tú hables español._ "I hope that you speak Spanish."
* _Dudo que ellos coman pizza._ "I doubt that they eat pizza."
* _Es necesario que nosotros vayamos al cine._ "It is necessary that we go to the movies."
* _No hables tan rápido._ "Do not speak so fast."


**<a name="Cnd">`Cnd`</a>: conditional**

Generally, the conditional mood is used to express actions that would have taken place under some circumstances but they actually did not / do not happen.

**Examples**

* _Yo hablaría español si pudiera._ "I would speak Spanish if I could."
* _Ellos comerían pizza si tuvieran hambre._ "They would eat pizza if they were hungry."
* _Nosotros iríamos al cine si tuviéramos tiempo._ "We would go to the movies if we had time."

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 166 words</summary>

*Shortdef: mood* · [Open original page](/languages/fr/feat/Mood)

`Mood` has the four following possible values for French, on finite verb forms:

**<a name="Ind">`Ind`</a>: indicative**

The indicative can be considered the default mood. A verb in
indicative merely states that something happens, has happened or will
happen, without adding any attitude of the speaker.

**Examples**

* _Tu le <b>fais</b>._ "You <b>do</b> it."

**<a name="Imp">`Imp`</a>: imperative**

The speaker uses imperative to order or ask the addressee to do the
action of the verb.

**Examples**

* _<b>Fais</b> le!_ "<b>Do</b> it!"

**<a name="Cnd">`Cnd`</a>: conditional**

The conditional mood is used to express actions that would have taken
place under some circumstances but they actually did not / do not
happen.

**Examples**

* _Je le <b>ferais</b>._ "I <b>would do</b> it."

**<a name="Sub">`Sub`</a>: subjunctive**

The subjunctive mood is used under certain circumstances in
subordinate clauses, typically for actions that are subjective or
otherwise uncertain.

**Examples**

* _Je veux que tu le <b>fasses</b>._ "I want you to do it." lit. _I want that you it do._

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 165 words</summary>

*Shortdef: mood* · [Open original page](/languages/it/feat/Mood)

Mood is a feature that expresses modality and subclassifies finite
verb forms.

**<a name="Ind">`Ind`</a>: indicative**

The indicative can be considered the default mood. A verb in
indicative merely states that something happens, has happened or will
happen, without adding any attitude of the speaker.

**Examples**

* _Io scrivo una lettera_ "I write a letter"

**<a name="Imp">`Imp`</a>: imperative**

The speaker uses imperative to order or ask the addressee to do the
action of the verb.

**Examples**

* _Mangia la tua insalata!_ "Eat your salad!"

**<a name="Cnd">`Cnd`</a>: conditional**

The conditional mood is used to express actions that would have taken
place under some circumstances but they actually did not / do not
happen.

**Examples**

* _Mi sarei divertito_ "I would have enjoyed myself"

**<a name="Sub">`Sub`</a>: subjunctive / conjunctive**

The subjunctive mood is used under certain circumstances in
subordinate clauses, typically for actions that are subjective or
otherwise uncertain.

**Examples**

* _Voglio che tu te ne <b>vada</b>_ "I want you to leave"

</details>

</details>
