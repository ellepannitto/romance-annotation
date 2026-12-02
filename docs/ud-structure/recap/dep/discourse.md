# `discourse` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/discourse.html)

## UD General Definition

**`discourse`** — *discourse element* ([UD General ↗](https://universaldependencies.org/u/dep/discourse.html))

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

**Documented in 3/14 curated varieties**: [`fr`](/languages/fr/dep/discourse), [`it`](/languages/it/dep/discourse), [`pt`](/languages/pt/dep/discourse)

No dedicated `dep/discourse.md` page in: `ca`, `es`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | discourse element | 121 | 4 | [`fr/dep/discourse`](/languages/fr/dep/discourse) |
| **Italian** | `it` | Tier 1 | discourse element | 148 | 3 | [`it/dep/discourse`](/languages/it/dep/discourse) |
| **Portuguese** | `pt` | Tier 1 | discourse element | 91 | 1 | [`pt/dep/discourse`](/languages/pt/dep/discourse) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/discourse.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/discourse.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 113 words</summary>

*Shortdef: discourse element* · [Open original page](/languages/fr/dep/discourse)

This is used for interjections and other discourse particles and elements, which are not clearly linked to the structure of the sentence except in an expressive way.

```sdparse
Waouh , c' était fun :) \n Wow , that was fun :)
discourse(fun, :)-6)
discourse(fun, Waouh)
```

```sdparse
Bref , une occasion à ne pas laisser passer \n In short, an opportunity that should not be passed on
discourse(occasion, Bref)
```

```sdparse
je traverse euh face à la euh MDE \n I cross the road uh in front of the uh MDE
discourse(traverse-2,euh-3)
discourse(la-6,euh-7)
```

```sdparse
bah ça parait normal \n well it looks ok
discourse(parait,bah)
```

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 141 words</summary>

*Shortdef: discourse element* · [Open original page](/languages/it/dep/discourse)

This is used for interjections and other discourse particles and elements (which are not clearly linked to the structure of the sentence, except in an expressive way). In Italian the use of <code>discourse</code> is attested for interjections (or nouns used as interjections) only, but is also generally recommended for emoticons or elements POS tagged as <code>SYM</code> not elsewhere classified.

```sdparse
Grazie/INTJ Italia , ti ho dato l' oro .
discourse(dato, Grazie)
```
```sdparse
Sì/INTJ , proprio l' Italia .
discourse(Italia, Sì)
```
```sdparse
Brava , brava , complimenti/INTJ .
discourse(Brava, complimenti)
```

<code>discourse:emo</code> is used in PoSTWITA for emoticons/emojis.

[discourse:filler](discourse-filler) is used in KIParla, a corpus of spoken Italian, for fillers (filled pauses and function words used as fillers).

[discourse:tag](discourse-tag) is used in KIParla for tags that ask the interlocutor for confirmation (*no*, *giusto*).

</details>

<details open>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 86 words</summary>

*Shortdef: discourse element* · [Open original page](/languages/pt/dep/discourse)

This is used for [interjections](u-pos/INTJ) and other discourse [particles](u-pos/PART) and
elements (which are not clearly linked to the structure of the
sentence, except in an expressive way). We generally follow the
guidelines of what the Penn Treebanks count as an INTJ.  They define
this to include: interjections (*claro*, *não*, *pronto*), fillers
(*hum*, *hahaha*), and discourse markers (*bem*, *na verdade*, but
not *você sabe*).

```sdparse
ROOT Não , não e não
root(ROOT, Não-2)
discourse(Não-2, não-4)
discourse(Não-2, não-6)
cc(não-6, e)
```

</details>

</details>
