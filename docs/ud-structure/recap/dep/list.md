# `list` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/list.html)

## UD General Definition

**`list`** — *list* ([UD General ↗](https://universaldependencies.org/u/dep/list.html))

> The `list` relation is used for chains of comparable items. In lists with more than two items, all
> items of the list should modify the first one. If a list is something like a list of paragraphs
> (for example, describing items in a catalogue), then each item will be one or more sentences and
> no list relations appear, as we do not have relations between sentences.
> However, informal and web text often contains passages which are meant to be interpreted as lists
> but are parsed as single sentences. For example, email signatures often contain these structures,
> in the form of contact information: the different contact information items are labeled as `list`.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/list), [`pt`](/languages/pt/dep/list)

No dedicated `dep/list.md` page in: `ca`, `es`, `fr`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | list | 110 | 1 | [`it/dep/list`](/languages/it/dep/list) |
| **Portuguese** | `pt` | Tier 1 | list | 205 | 2 | [`pt/dep/list`](/languages/pt/dep/list) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/list.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/list.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 104 words</summary>

*Shortdef: list* · [Open original page](/languages/it/dep/list)

`list` is used for list items.

The relation is mostly used in the PoSTWITA-UD treebank for examples like the following:

```sdparse
TT ITALIA 05:28 1. #cinemaInChiesa 2. #serviziopubblico 3. #Grillo 4. Trota 5. Levon Helm 6. Damon and Elena 7. Prince Of Persia 8. Lega
list(TT, #cinemaInChiesa)
list(TT, #serviziopubblico)
list(TT, #Grillo)
list(TT, Trota)
list(TT, Levon)
list(TT, Damon)
list(TT, Prince)
list(TT, Lega)
```

<code>list</code> covers bullet points, numbered lists and similar cases, as illustrated above. However it does **not** cover list items constructed with coordinating conjunctions and punctuation: those cases are covered by the dependency relations [`cc`](https://universaldependencies.org/languages/it/dep/cc) and [`conj`](https://universaldependencies.org/languages/it/dep/conj).

</details>

<details open>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 198 words</summary>

*Shortdef: list* · [Open original page](/languages/pt/dep/list)

The `list` relation is used for chains of comparable items. In lists
with more than two items, all items of the list should modify the
first one. Informal and web text often contains passages which are
meant to be interpreted as lists but are parsed as single
sentences. Email signatures often contain these structures, in the
form of contact information: the different contact information items
are labeled as `list`; the key-value pair relations are labeled
as [`appos`](https://universaldependencies.org/languages/pt/dep/appos).

```sdparse
Steve Jones Phone: 555-9814 Email: jones@abc.edf
name(Steve-1, Jones-2)
list(Steve-1, Phone:-3)
list(Steve-1, Email:-5)
appos(Phone:-3, 555-9814-4)
appos(Email:-5, jones@abc.edf-6)
```

Another place where `list` has been used is for a sequence of
attributes or descriptive terms used as the title line of a review
(such as product or restaurant reviews, etc.:

```sdparse
Long Lines , Silly Rules , Rude Staff , Ok Food
list(Lines, Rules)
list(Lines, Staff)
list(Lines, Food)
```

However, `list` should not be over-used. If a construction can be
easily analyzed using the grammatical relations of standard sentences,
such as when there is overt coordination, then it should be analyzed
with these more standard relations, even if it is laid out as a list
typographically.

</details>

</details>
