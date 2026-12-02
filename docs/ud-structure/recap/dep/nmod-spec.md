# `nmod:spec` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/nmod.html)

## UD General Definition

*Language-specific subtype of universal relation **`nmod`** (nominal modifier) — not defined as a separate universal page in UD General ([`nmod` in UD General ↗](https://universaldependencies.org/u/dep/nmod.html)).*

> The `nmod` relation is used for a nominal dependent of another nominal, except in cases where the dependent modifies a predication. (A nominal is any expression headed by a word tagged `NOUN`, `PRON` or `PROPN`, or some elliptical version of such an expression.)

**Documented in 1/14 curated varieties**: [`pt`](/languages/pt/dep/nmod-spec)

No dedicated `dep/nmod-spec.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Portuguese** | `pt` | Tier 1 | container content | 259 | 4 | [`pt/dep/nmod-spec`](/languages/pt/dep/nmod-spec) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nmod-spec.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nmod-spec.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 251 words</summary>

*Shortdef: container content* · [Open original page](/languages/pt/dep/nmod-spec)

The `nmod:spec` relation is a specialization of `nmod` used for NOUN modifiers that specify which part of a NOUN is being addressed. In other words, in the nmod:spec relation the head is the container and the dependent is the content (a container/content relation). 

```sdparse
Volume III, Chapter 9, Paragraph 3
nmod:spec(Volume, Chapter)
nmod:spec(Chapter, Paragraph)
```

The same meaning may be conveyed by the inverse order of nouns, using traditional prepositioned nmod (a content/container relation).

```sdparse
Paragraph 3 of the Chapter 9 of the Volume III
nmod(Paragraph, Chapter)
nmod(Chapter, Volume)
```

This relation is very useful to annotate law texts, which make references to other laws. 

```sdparse
A Presidência de o Tribunal de Justiça publica , para conhecimento , as Súmulas aprovadas por o Colendo Órgão Especial , em os termos de o artigo 188 , §§ 3º e 4º , de o Regimento Interno . \n The Presidency of the Court of Justice publishes , for information purposes , the Summaries approved by the Honourable Special Court , pursuant to Article 188 , paragraphs 3 and 4 , of the Internal Regulations .
nmod:spec(188, §§)
```

```sdparse
A solidariedade em essa hipótese decorre de a dicção dos arts. 3º , inc. IV , e 14 , § 1º , da Lei 6.398/1981 .  \n Solidarity in this case stems from the wording of Articles 3 , item IV , and 14 , § 1 , of Law 6398/1981 . 
nmod:spec(3º, inc.)
nmod:spec(14, §)
```

</details>

</details>
