# `ExtPos` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/ExtPos.html)

## UD General Definition

**`ExtPos`** — *external part of speech* ([UD General ↗](https://universaldependencies.org/u/feat/ExtPos.html))

**Universal values:** `ADJ`, `ADP`, `ADV`, `AUX`, `CCONJ`, `DET`, `INTJ`, `NOUN`, `NUM`, `PRON`, `PROPN`, `SCONJ`, `VERB`

> This feature differs significantly from all other features: It describes neither the lexical category,
> nor the inflectional paradigm slot of the token it appears on. Rather than to the individual token,
> it pertains to a multiword expression and indicates the part of speech that the expression would get
> if it were analyzed as a single word. `ExtPos` is annotated at the head node of the multiword
> expression. The possible values are taken from the defined [UPOS tags](/u/pos/index.html) and no other
> values are allowed (not even at the language-specific level). The main motivation for `ExtPos` is that
> the multiword expression may behave like a part of speech different from the UPOS of the head node;
> however, `ExtPos` is sometimes used even if it is identical to the UPOS of the head node. Also, it is
> not strictly necessary that the expression is multiword – if one of the words of the expression is
> omitted by mistake, or if a single word has been coerced into a part of speech different from its
> lexical one, `ExtPos` may be used to signal it.

**Documented in 3/14 curated varieties**: [`fr`](/languages/fr/feat/ExtPos), [`it`](/languages/it/feat/ExtPos), [`pt`](/languages/pt/feat/ExtPos)

No dedicated `feat/ExtPos.md` page in: `ca`, `es`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | external POS | 272 | 0 | [`fr/feat/ExtPos`](/languages/fr/feat/ExtPos) |
| **Italian** | `it` | Tier 1 | external POS | 300 | 0 | [`it/feat/ExtPos`](/languages/it/feat/ExtPos) |
| **Portuguese** | `pt` | Tier 1 | external POS | 224 | 0 | [`pt/feat/ExtPos`](/languages/pt/feat/ExtPos) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/ExtPos.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/ExtPos.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 244 words</summary>

*Shortdef: external POS* · [Open original page](/languages/fr/feat/ExtPos)

This feature indicates, for the head of a [fixed expression](https://universaldependencies.org/u/dep/fixed.html), 
the effective UPOS of the full expression when it differs from the UPOS of the word itself.
Occasionally, `ExtPos` is used even if `ExtPos` = `upos`.

`ExtPos` is used in the [SUD](https://surfacesyntacticud.org/) framework.
It is kept in FEATS in the UD conversion.

**<a name="ADJ">`ADJ`</a>: adjective-like expression**

**Examples**

* _<b>hors pair</b>_ (_hors_ = `ADP`) "unequalled"

**<a name="ADP">`ADP`</a>: adposition-like expression**

**Examples**

* _<b>Il y a</b> un an_ (_Il_ = `PRON`) "One year <b>ago</b>"

**<a name="ADV">`ADV`</a>: adverb-like expression**

**Examples**

* _Que demander <b>de plus</b>_ (_de_ = `ADP`) "what more could you ask for"

**<a name="CCONJ">`CCONJ`</a>: coordinating conjunction-like expression**

**Examples**

* _<b>ainsi que</b>_ (_ainsi_ = `ADV`) "as well as"

**<a name="DET">`DET`</a>: determiner-like expression**

**Examples**

* _le volcan émet <b>de la</b> vapeur_ (_de_ = `ADP`) "volcano emits steam"

**<a name="INTJ">`INTJ`</a>: interjection-like expression**

**Examples**

* _<b>Eh bien</b>_ (Eh = `INTJ`) "Well"

**<a name="NOUN">`NOUN`</a>: noun-like expression**

**Examples**

* _<b>ras le bol</b>_ (_ras_ = `ADJ`) "fed up"

**<a name="NUM">`NUM`</a>: numeral-like expression**

**Examples**

* _<b>k</b>_ (k = `SYM`) "_k_" (mathematical symbol)

**<a name="PRON">`PRON`</a>: pronoun-like expression**

**Examples**

* _<b>peu</b> de temps après_ (_peu_ = `ADV`) "shortly after"

**<a name="PROPN">`PROPN`</a>: proper noun-like expression**

**Examples**

* _C'est le créateur de <b>The Tenth</b>_ (_The_ = `X`) "He is the creator of The Tenth"

**<a name="SCONJ">`SCONJ`</a>: subordinator-like expression**

**Examples**

* _<b>bien que</b>_ (bien = `ADV`) "although"

**<a name="VERB">`VERB`</a>: subordinator-like expression**

**Examples**

* _(<b>cf.</b> Carte Zeno)_ (cf. = `X`) "(see Zeno card)"

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 262 words</summary>

*Shortdef: external POS* · [Open original page](/languages/it/feat/ExtPos)

This feature indicates the effective UPOS of an expression when it differs from the UPOS of the head word.

In Italian, only heads of a [`fixed`](https://universaldependencies.org/it/dep/fixed.html) relation employ the feature, though in the future it may be broadened.

`ExtPos` is also used in the [SUD](https://surfacesyntacticud.org/) framework.

**<a name="ADP">`ADP`</a>: adposition-like expression**

**Examples**

* _voglio un gatto <b>invece di</b> un cane_ (_invece_ = `ADV`)
* _<b>prima delle</b> 6 di ieri mattina_ (_prima_ = `ADV`)
* _<b>grazie a</b> un amico_ (_grazie_ = `NOUN`)
* _<b>riguardo a</b> questo_ (_riguardo_ = `NOUN`)
* _<b>prima di</b> dedicarsi alla terza età_ (_prima_ = `ADV`)
**<a name="ADV">`ADV`</a>: adverb-like expression**

**Examples**

* _il "collegato", <b>vale a dire</b> il cuore della Finanziaria_ (_vale_ = `VERB`)
* _<b>man mano</b> che avanzo verso la mèta_ (_man_ = `NOUN`)
* _<b>per di più</b> non era interessato_ (_per_ = `ADP`)

**<a name="CCONJ">`CCONJ`</a>: coordinating conjunction-like expression**

**Examples**

* _Pere <b>oltre che</b> mele_ (_oltre_ = `ADV`)


**<a name="NOUN">`NOUN`</a>: noun-like expression**

**Examples**

* _in un <b>faccia a faccia</b> tra i due_ (_faccia_ = `NOUN`)
* _si interrogarono sul <b>da farsi</b>_ (_da_ = `ADP`)


**<a name="PRON">`PRON`</a>: pronoun-like expression**

**Examples**

* _ci vuole <b>di più</b>_ (_di_ = `ADP`)
* _<b>noi altri</b> non siamo d'accordo_ (_noi_ = `PRON`)


**<a name="SCONJ">`SCONJ`</a>: subordinating conjunction-like expression**

**Examples**

* _<b>anche se</b> è dura_ (_anche_ = `ADV`)
* _<b>a meno che</b> non me lo chieda_ (_a_ = `ADP`)
* _<b>salvo che</b> non si arrenda_ (_salvo_ = `ADP`)
* _<b>da quando</b> lo ha scoperto non ne fa più a meno_ (_da_ = `ADP`)


**<a name="INTJ">`INTJ`</a>: interjection-like expression**

**Examples**

* _<b>mamma mia</b>_

</details>

<details open>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 198 words</summary>

*Shortdef: external POS* · [Open original page](/languages/pt/feat/ExtPos)

This feature indicates, for the head of a [fixed expression](https://universaldependencies.org/en/dep/fixed.html), the
effective UPOS of the full expression when it differs from the UPOS of
the word itself. 

`ExtPos` is used in the [SUD](https://surfacesyntacticud.org/)
framework and appears in the MISC column of some UD treebanks. Its
inclusion in FEATS is currently specific to some treebanks, and only
heads of the `fixed` relation, though in the future it may be
broadened.

Uses in the Bosque treebank need to be double-checked, many cases of
non-fixed relations should not use this feature.

**<a name="PROPN">`PROPN`</a>: proper noun**

**Examples**

* _<b>Fulano de Tal</b>_


**<a name="AUX">`AUX`</a>: verbal phrase expression**

**Examples**

* _<b>vir a ter</b>_


**<a name="NOUN">`NOUN`</a>: noun-noun expression**

**Examples**

* _<b>ponto fraco</b>_


**<a name="SCONJ">`SCONJ`</a>: subordinator-like expression**

**Examples**

* _<b>sem que</b>_


**<a name="ADV">`ADV`</a>: adverbial expression**

**Examples**

* _<b>cerca de</b>_


**<a name="ADP">`ADP`</a>: adposition-like expression**

**Examples**

* _<b>apesar de</b>_


**<a name="CCONJ">`CCONJ`</a>: coordinating conjunction-like expression**

**Examples**

* _<b>no entanto</b>_


**<a name="INTJ">`INTJ`</a>: interjection expression**

**Examples**

* _como <b>é que</b>_


**<a name="ADJ">`ADJ`</a>: adjectival expression**

**Examples**

* _<b>além</b>-Pirinéus_


**<a name="NUM">`NUM`</a>: numbers**

**Examples**

* _<b>meia duzia</b>_

**<a name="PRON">`PRON`</a>: compound pronoun**

**Examples**

* _<b>O que</b> você quer?_

* _Esse é o número para <b>o qual</b> eu telefonei._

</details>

</details>
