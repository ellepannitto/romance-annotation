# `Voice` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Voice.html)

## UD General Definition

**`Voice`** — *voice* ([UD General ↗](https://universaldependencies.org/u/feat/Voice.html))

**Universal values:** `Act`, `Antip`, `Bfoc`, `Cau`, `Dir`, `Inv`, `Lfoc`, `Mid`, `Pass`, `Rcp`

> Voice is typically a feature of [verbs](https://universaldependencies.org/u/pos/VERB.html).
> It may also occur with other parts of speech
> ([nouns](https://universaldependencies.org/u/pos/NOUN.html), [adjectives](https://universaldependencies.org/u/pos/ADJ.html), [adverbs](https://universaldependencies.org/u/pos/ADV.html)),
> depending on whether borderline word forms such as gerunds and participles
> are classified as verbs or as the other category.
>
> For Indo-European speakers, voice means mainly the active-passive
> distinction. In other languages, other shades of verb meaning are
> categorized as voice.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a> <em>(3.4 Syntactic relations)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`fr`](/languages/fr/feat/Voice)

No dedicated `feat/Voice.md` page in: `ca`, `es`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | voice | 115 | 0 | [`fr/feat/Voice`](/languages/fr/feat/Voice) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Voice.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Voice.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 106 words</summary>

*Shortdef: voice* · [Open original page](/languages/fr/feat/Voice)

Voice on French is used only on Verbs for marking the active-passive distinction.

**<a name="Pass">`Pass`</a>: passive or patient-focus voice**

The subject of the verb is affected by the action (patient). The doer
(agent) is either unexpressed or it appears as an oblique dependent
or an object of the verb.

**Examples**

* _Dans quel cas Angiox est-il <b>utilisé</b> ?_ “What is Angiox <b>used</b> for?”

**<a name="Act">`Act`</a>: active voice**

The subject of the verb is the doer of the action (agent), the object is affected by the action (patient).

**Examples**

* _Ils ont <b>réalisé</b> un excellent travail._ “They did an excellent job."

</details>

</details>
