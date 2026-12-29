# `Polarity` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Polarity.html)

## UD General Definition

**`Polarity`** — *polarity* ([UD General ↗](https://universaldependencies.org/u/feat/Polarity.html))

**Universal values:** `Neg`, `Pos`

> Polarity is typically a feature of [verbs](https://universaldependencies.org/u/pos/VERB.html),
> [adjectives](https://universaldependencies.org/u/pos/ADJ.html), sometimes also [adverbs](https://universaldependencies.org/u/pos/ADV.html) and
> [nouns](https://universaldependencies.org/u/pos/NOUN.html) in languages that negate using bound
> morphemes.
> In languages that negate using a function word, `Polarity` is used to mark
> that function word, unless it is a pro-form already marked with
> `PronType=Neg` (see below).
>
> Positive polarity (affirmativeness) is rarely, if at all, encoded using overt
> morphology. The feature value `Polarity=Pos` is usually used to signal that a lemma
> has negative forms but this particular form is not negative. Using the feature
> in such cases is somewhat optional for words that can be negated but rarely are.
> Language-specific documentation should define under which
> circumstances the positive polarity is annotated.
>
> In Czech, for instance, all verbs and adjectives can be negated using the prefix
> _ne-_.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/07-simple-clauses?id=q06-negation-polarity">06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)</a> <em>(2.2 Simple clauses)</em></li></ul></div>

**Documented in 2/14 curated varieties**: [`es`](/languages/es/feat/Polarity), [`fr`](/languages/fr/feat/Polarity)

No dedicated `feat/Polarity.md` page in: `ca`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | polarity | 103 | 0 | [`es/feat/Polarity`](/languages/es/feat/Polarity) |
| **French** | `fr` | Tier 1 | whether the word can be or is negated | 67 | 0 | [`fr/feat/Polarity`](/languages/fr/feat/Polarity) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Polarity.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Polarity.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 96 words</summary>

*Shortdef: polarity* · [Open original page](/languages/es/feat/Polarity)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Neg">Neg</a></td>
</tr>
</table>


**<a name="Neg">`Neg`</a>: negative**

In the UD Spanish treebanks, "no" is tagged as ADV with the feature Polarity=Neg when it is used to negate a verb, an adjective, an adverb, or a sentence- When it is used to respond negatively to a question or request, it is tagged as ADV or PART without the Polarity=Neg feature depending the treebank.

**Examples**

* _Ella no es alta._ "She is not tall."
* _No siempre llueve aquí._ "It does not always rain here."

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 65 words</summary>

*Shortdef: whether the word can be or is negated* · [Open original page](/languages/fr/feat/Polarity)

In the four corpora **UD_French-ParTUT**, **UD_French-Sequoia**, **UD_French-PUD** and **UD_French-GSD**, the feature `Polarity=Neg` is used on adverbs (_ne_, _pas_), on determiners (_aucun_) or pronouns (_rien_).

**<a name="Neg">`Neg`</a>: negative**

**Examples**

* _<b>ne</b>, <b>pas</b>_

**<a name="Pos">`Pos`</a>: positive**

In the *UD_French-GSD**, there are a few case of *jamais* used as a positive adverb.

**Examples**

* _<b>jamais</b>

</details>

</details>
