# `Clitic` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/index.html)

## UD General Definition

> *Language-specific feat page — **`Clitic`** is not part of the universal UD inventory (see [UD General `feat` index ↗](https://universaldependencies.org/u/feat/index.html)).*

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q03-clitic-features">03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)</a></li></ul></div>

**Documented in 4/14 curated varieties**: [`gl`](/languages/gl/feat/Clitic), [`it`](/languages/it/feat/Clitic), [`sc`](/languages/sc/feat/Clitic), [`scn`](/languages/scn/feat/Clitic)

No dedicated `feat/Clitic.md` page in: `ca`, `es`, `fr`, `pt`, `ro`, `lij`, `oc`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Galician** | `gl` | Tier 1 | clitic pronoun | 106 | 0 | [`gl/feat/Clitic`](/languages/gl/feat/Clitic) |
| **Italian** | `it` | Tier 1 | clitic | 83 | 0 | [`it/feat/Clitic`](/languages/it/feat/Clitic) |
| **Sardinian** | `sc` | Tier 2 | clitic | 166 | 0 | [`sc/feat/Clitic`](/languages/sc/feat/Clitic) |
| **Sicilian** | `scn` | Tier 2 | clitic | 35 | 0 | [`scn/feat/Clitic`](/languages/scn/feat/Clitic) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Clitic.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Clitic.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>Galician (<code>gl</code>)</strong> — 100 words</summary>

*Shortdef: clitic pronoun* · [Open original page](/languages/gl/feat/Clitic)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Yes">Yes</a></td>
</tr>
</table>

**<a name="Yes">`Yes`</a>: clitic pronoun**

Galician has clitic pronouns, syntactic independent morphemes which depend phonologically on a verb. They may be proclitic (_Non <b>vos</b> sinto_, "I don't hear you<sub>(plural)</sub>") or enclitic (_Sínto<b>vos</b>_, "I hear you<sub>plural</sub>"), and several clitic pronouns may be attached to the same verb (_Dixéron<b>volo</b>_, dixeron+vos+o). Note that except for proclitics, pronouns are orthographically attached to the verb, in contrast to Portuguese spelling (_quéro<b>te</b>_ vs _quero-<b>te</b>_).

**Examples**

* _díxo<b>lles</b>_ "[(s)he] told them"
* _Non <b>te</b> ouviu_ "[(s)he] did not hear you"

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 76 words</summary>

*Shortdef: clitic* · [Open original page](/languages/it/feat/Clitic)

Boolean feature of [pronouns](u-pos/PRON). It tells whether the pronoun is a clitic.

**<a name="Yes">`Yes`</a>: it is clitic**

Clitic personal pronouns: _ci, gli, le, li, lo, mi, me, ne, se, si, te, ti, ve, vi_.


**Examples**

* _mi_ viene in mente "it comes to my mind"
* capace di farl _lo_ "capable to do it"
* _si_ convincono "they convince themselves"
* _ci_ sono troppi ostacoli "there are too many obstacles"

</details>

<details>
<summary><strong>Sardinian (<code>sc</code>)</strong> — 159 words</summary>

*Shortdef: clitic* · [Open original page](/languages/sc/feat/Clitic)

Boolean feature of [pronouns](u-pos/PRON). It tells whether the pronoun is a clitic.

**<a name="Yes">`Yes`</a>: it is clitic**

Clitic pronouns in Sardinian are unstressed forms that typically attach to a verb.

Clitics include:
 * Reflexive: *si*
 * 1st and 2nd person object forms (e.g. *mi*, *ti*)
 * 3rd person dative and accusative forms (e.g. *li*/*lis*, *lu*/*los*/*las*, Camp. *ddi*/*ddis*, *ddu*/*ddas*)
 * Locative clitics: *bi*, *nche*
 * Partitive clitic: *nde*
 

Clitics generally precede the finite verb or auxiliary:

**dd**'ant nau ("they have said **it**")

They also precede the infinitive:

de **lu** nàrrere ("to say **it**")

With the imperative and gerund, clitics are enclitic:

nara**ddi** ("tell **him**")

nendi**ddis** ("saying **to them**)


**Examples**
* _dd__'ant nau "They have said **it**"
* de _lu_ nàrrere ("to say **it**")
* nara_ddi_ ("tell **him**")
* nendi_ddis_ ("saying **to them**)


*Source: [Mensching, 2017: "Morfosintassi: Sincronia", in Blasco-Ferrer E., Koch P., Marzo D. (eds), Manuale di Linguistica Sarda. De Guyter, Berlin, pp. 376-396](https://www.researchgate.net/publication/318301457_54_Morfosintassi_sincronia)

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 28 words</summary>

*Shortdef: clitic* · [Open original page](/languages/scn/feat/Clitic)

Boolean feature of [pronouns](u-pos/PRON). It tells whether the pronoun is a clitic.

**<a name="Yes">`Yes`</a>: it is clitic**

Clitic personal pronouns: .


**Examples**

</details>

</details>
