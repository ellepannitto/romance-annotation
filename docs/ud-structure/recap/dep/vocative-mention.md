# `vocative:mention` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/vocative.html)

## UD General Definition

*Language-specific subtype of universal relation **`vocative`** (vocative) — not defined as a separate universal page in UD General ([`vocative` in UD General ↗](https://universaldependencies.org/u/dep/vocative.html)).*

> The *vocative* relation is used to mark a dialogue participant addressed in a text (common in conversations, dialogue, emails, newsgroup postings, etc.). The relation links the addressee's name to its host sentence. A vocative commonly co-occurs with a null subject, as in the first example below. If the nominal is clearly vocative in intent, the preference is to use the vocative relation.

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/vocative-mention), [`ro`](/languages/ro/dep/vocative-mention)

No dedicated `dep/vocative-mention.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | Twitter mentions | 80 | 2 | [`it/dep/vocative-mention`](/languages/it/dep/vocative-mention) |
| **Romanian** | `ro` | Tier 1 | Twitter mentions | 91 | 2 | [`ro/dep/vocative-mention`](/languages/ro/dep/vocative-mention) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/vocative-mention.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/vocative-mention.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 74 words</summary>

*Shortdef: Twitter mentions* · [Open original page](/languages/it/dep/vocative-mention)

The specialization of `vocative`, `vocative:mention` is used in PoSTWITA for Twitter @-mentions and it links the addressee (i.e. the used called out by means of the @-mention) to its host sentence;

```sdparse
@user mi sono davvero divertito 
vocative:mention(divertito, @user)
```

However, just like hashtags, whenever they are syntactically integrated into the sentence, they are annotated according to their actual syntactic role.


```sdparse
arriva @user
nsubj(arriva, @user)
```

</details>

<details open>
<summary><strong>Romanian (<code>ro</code>)</strong> — 85 words</summary>

*Shortdef: Twitter mentions* · [Open original page](/languages/ro/dep/vocative-mention)

The specialization of `vocative`, `vocative:mention` used for social media @-mentions and it links the addressee (i.e. the used called out by means of the @-mention) to its host sentence. This follows earlier examples for Italian and Irish social media treebanks.

```sdparse
@user Își bate dracu' nevasta 😂
vocative:mention(dracu', @user)
```

However, just like hashtags, whenever they are syntactically integrated into the sentence, they are annotated according to their actual syntactic role.

```sdparse
vorba lui @user
nmod(vorba, @user)
```

</details>

</details>
