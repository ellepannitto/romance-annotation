# `Person` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Person.html)

## UD General Definition

**`Person`** — *person* ([UD General ↗](https://universaldependencies.org/u/feat/Person.html))

**Universal values:** `0`, `1`, `2`, `3`, `4`

> Person is typically feature of personal and possessive
> [pronouns](https://universaldependencies.org/u/pos/PRON.html) / [determiners](https://universaldependencies.org/u/pos/DET.html), and of [verbs](https://universaldependencies.org/u/pos/VERB.html). On verbs it is in
> fact an agreement feature that marks the person of the verb's subject
> (some languages, e.g. Basque, can also mark person of objects). Person
> marked on verbs makes it unnecessary to always add a personal pronoun
> as subject and thus subjects are sometimes dropped (pro-drop
> languages).

**Documented in 4/14 curated varieties**: [`es`](/languages/es/feat/Person), [`fr`](/languages/fr/feat/Person), [`it`](/languages/it/feat/Person), [`pt`](/languages/pt/feat/Person)

No dedicated `feat/Person.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | person | 223 | 0 | [`es/feat/Person`](/languages/es/feat/Person) |
| **French** | `fr` | Tier 1 | person | 190 | 0 | [`fr/feat/Person`](/languages/fr/feat/Person) |
| **Italian** | `it` | Tier 1 | person | 231 | 0 | [`it/feat/Person`](/languages/it/feat/Person) |
| **Portuguese** | `pt` | Tier 1 | person | 175 | 0 | [`pt/feat/Person`](/languages/pt/feat/Person) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Person.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Person.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 212 words</summary>

*Shortdef: person* · [Open original page](/languages/es/feat/Person)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#1">1</a></td>
  <td><a href="#2">2</a></td>
  <td><a href="#3">3</a></td>
</tr>
</table>

Person is a lexical feature of personal and possessive [pronouns](PRON) and [determiners](DET), and an inflectional feature of [auxiliaries](AUX) and [verbs](VERB).


**<a name="1">`1`</a>: first person**

In Spanish, the first person singular (yo, "I") and first person plural (nosotros/nosotras, "we") represent the speaker. It denotes the person or group that is speaking or writing. This is reflected in the verb forms, which are inflected to show the first person.

**Examples**

* _Yo hablo_ "I speak"
* _Nosotros comemos_ "We eat"


**<a name="2">`2`</a>: second person**

The second person singular (tú, "you") and second person plural (vosotros/vosotras, "you all") in Spanish represent the person or people that the speaker is talking to. This is reflected in the verb forms, which are inflected to show the second person.

**Examples**

* _Tú comes_ "You eat"
* _Vosotros habláis_ "You all speak"


**<a name="3">`3`</a>: third person**

In Spanish, the third person singular (él/ella/ello, "he/she/it") and third person plural (ellos/ellas, "they") represent someone or something that is neither the speaker nor the addressee. This is reflected in the verb forms, which are inflected to show the third person.

**Examples**

* _Él habla_ "He speaks"
* _Ellas comen_ "They eat"

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 179 words</summary>

*Shortdef: person* · [Open original page](/languages/fr/feat/Person)

`Person` is marked for verbs and pronouns in French, as first (`1`), second (`2`), or third (`3`) person.

**<a name="1">`1`</a>: first person**

In singular, the first person refers just to the speaker / author. In
plural, it must include the speaker and one or more additional
persons. Some languages (e.g. Taiwanese) distinguish inclusive and
exclusive 1<SUP>st</SUP> person plural pronouns: the former include
the addressee of the utterance (i.e. _I + you_), the latter exclude
them (i.e. _I + they_).

**Examples**

* _<b>je</b>_, _<b>nous</b>_
* _<b>je fais</b>_ "<b>I</b> do"
* _<b>nous faisons</b>_ "<b>we</b> do"

**<a name="2">`2`</a>: second person**

In singular, the second person refers to the addressee of the
utterance / text. In plural, it may mean several addressees and
optionally some third persons too.

**Examples**

* _<b>tu</b>, <b>vous</b>_
* _<b>tu fais</b>_ "<b>you</b> do"
* _<b>vous faites</b>_ "<b>you</b> do"

**<a name="3">`3`</a>: third person**

The third person refers to one or more persons that are neither
speakers nor addressees.

**Examples**

* _<b>il</b>_, _<b>elle</b>_, _<b>ils</b>_, _<b>elles</b>_
* _<b>il fait</b>_ "<b>he does</b>"
* _<b>elles font</b>_ "<b>they</b> do"

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 220 words</summary>

*Shortdef: person* · [Open original page](/languages/it/feat/Person)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#1">1</a></td>
  <td><a href="#2">2</a></td>
  <td><a href="#3">3</a></td>
  </tr>
</table>

Person is typically feature of personal and possessive
[pronouns](u-pos/PRON) / [determiners](u-pos/DET), and of [verbs](u-pos/VERB). On verbs it is in
fact an agreement feature that marks the person of the verb's subject. Person
marked on verbs makes it unnecessary to always add a personal pronoun
as subject and thus subjects may be dropped, as is the case in Italian.

**<a name="1">`1`</a>: first person**

In singular, the first person refers just to the speaker / author. In
plural, it must include the speaker and one or more additional
persons. 

**Examples**

* _io_ "I", _noi_ "we"
* _mio_ "my", _miei_ "my", _nostra_ "our"
* _andavo_ "I was going", _corremmo_ "we ran"

**<a name="2">`2`</a>: second person**

In singular, the second person refers to the addressee of the
utterance / text. In plural, it may mean several addressees and
optionally some third persons too.

**Examples**

* _tu_ "you", _voi_ "you"
* _tuo_ "your", _vostra_ "your"
* _canti_ "you sing", _dicevate_ "you were saying"

**<a name="3">`3`</a>: third person**

The third person refers to one or more persons that are neither
speakers nor addressees.

**Examples**

* _lui_ "he", _lei_ "she", _egli_ "he", _loro_ "they"
* _loro_ "their", _sua_ "her"
* _legge_ "she reads", _abbracciano_ "they hug"

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 164 words</summary>

*Shortdef: person* · [Open original page](/languages/pt/feat/Person)

Person is typically feature of personal and possessive
[pronouns](u-pos/PRON) / [determiners](u-pos/DET), and of [verbs](u-pos/VERB). On verbs it is in
fact an agreement feature that marks the person of the verb's subject. Person
marked on verbs makes it unnecessary to always add a personal pronoun
as subject and thus subjects are sometimes dropped (pro-drop
languages).

**<a name="1">`1`</a>: first person**

In singular, the first person refers just to the speaker / author. In
plural, it must include the speaker and one or more additional
persons.

**Examples**

* _<b>eu</b>_, _<b>nós</b>_
* <b>quero</b>, <b>queremos</b>

**<a name="2">`2`</a>: second person**

In singular, the second person refers to the addressee of the
utterance / text. In plural, it may mean several addressees and
optionally some third persons too.

**Examples**

* _<b>tu, você, vós, vocês</b>_
* _<b>queres, quereis</b>_

**<a name="3">`3`</a>: third person**

The third person refers to one or more persons that are neither
speakers nor addressees.

**Examples**

* _<b>ele, ela, eles, elas</b>_
* _<b>quer, querem</b>_

</details>

</details>
