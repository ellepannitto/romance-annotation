# `discourse:emo` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/discourse.html)

## UD General Definition

*Language-specific subtype of universal relation **`discourse`** (discourse element) — not defined as a separate universal page in UD General ([`discourse` in UD General ↗](https://universaldependencies.org/u/dep/discourse.html)).*

> The `discourse` relation is used for discourse expressions and markers with grammatical properties
> that distinguish them from expressions appearing in typical syntagmatic relations
> (like `advmod`, `obl`, `advcl`, `parataxis`, `vocative`, etc.).
> Most centrally this includes:
>
> * [interjections](https://universaldependencies.org/u/pos/INTJ.html): expressive words (_oh_, _Welcome_), feedback markers (_yes_, _uh-huh_), fillers (_um_)
>   * [particles](https://universaldependencies.org/u/pos/PART.html) that cannot be classified as adverbs, adpositions, etc. in the language.
>     Such particles may carry a range of pragmatic meanings, including:
>       - question particles (Kʼicheʼ _la_, Mandarin _ne_)
>       - vocative particles (Arabic _ya_, Coptic/Greek _ō_)
>   * list enumerators (e.g. _1._, _(a)_ marking an item in a sequence)
>   * emojis/emoticons with an extra-syntactic expressive function
>
> [^1]: Bullets, by contrast, are considered [punctuation](https://universaldependencies.org/u/pos/PUNCT.html) and attach as `punct`.
>
> These discourse elements are attached to the head of the most relevant nearby unit, often a clause.

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/discourse-emo), [`ro`](/languages/ro/dep/discourse-emo)

No dedicated `dep/discourse-emo.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | emoticons, emojis | 34 | 1 | [`it/dep/discourse-emo`](/languages/it/dep/discourse-emo) |
| **Romanian** | `ro` | Tier 1 | emoticons, emojis | 47 | 1 | [`ro/dep/discourse-emo`](/languages/ro/dep/discourse-emo) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/discourse-emo.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/discourse-emo.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 29 words</summary>

*Shortdef: emoticons, emojis* · [Open original page](/languages/it/dep/discourse-emo)

The specialization `discourse:emo` is used in PoSTWITA for emoticons/emojis and other pictographic elements.

```sdparse
mi sono davvero divertito :D
discourse:emo(divertito, :D) 
```

</details>

<details open>
<summary><strong>Romanian (<code>ro</code>)</strong> — 42 words</summary>

*Shortdef: emoticons, emojis* · [Open original page](/languages/ro/dep/discourse-emo)

The subtype `discourse:emo` is used in social media corpora for emoticons/emojis and other pictographic elements. This documentation follows earlier usage in Italian, Irish and Polish.

```sdparse
@user Își bate dracu' nevasta 😂
discourse:emo(bate, 😂) 
```

</details>

</details>
