# `ccomp:speech` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/ccomp.html)

## UD General Definition

*Language-specific subtype of universal relation **`ccomp`** (clausal complement) — not defined as a separate universal page in UD General ([`ccomp` in UD General ↗](https://universaldependencies.org/u/dep/ccomp.html)).*

> A clausal complement of a verb or adjective is a dependent clause 
> which is a core argument. That is, it functions like an object of the verb, or
> adjective.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/10-other-constructions?id=q13-clefts-and-reported-speech">13. Cleft sentences &amp; reported speech (advcl:cleft, ccomp:reported vs. ccomp:speech)</a> <em>(2.5 Other constructions)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`pt`](/languages/pt/dep/ccomp-speech)

No dedicated `dep/ccomp-speech.md` page in: `ca`, `es`, `fr`, `gl`, `it`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Portuguese** | `pt` | Tier 1 | direct quotation | 202 | 4 | [`pt/dep/ccomp-speech`](/languages/pt/dep/ccomp-speech) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/ccomp-speech.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/ccomp-speech.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 194 words</summary>

*Shortdef: direct quotation* · [Open original page](/languages/pt/dep/ccomp-speech)

The `ccomp:speech` relation is a specialization of `ccomp` used for reported speech through direct quotation, when the exact spoken words are stated in the sentence.

```sdparse
" A busca por reparos aumentou cerca de 30 % em este ano " , diz Dalva . \n " The search for repairs increased by around 30 % this year " , says Dalva .

ccomp:speech(diz,aumentou)
punct(aumentou,"-1)
punct(aumentou,"-14)
punct(aumentou,,)
```

```sdparse
A polícia informou : " Foram 40 mil vítimas de o golpe " . \n The police reported : " There were 40 thousand victims of the scam . "

ccomp:speech(informou,Foram)
punct(Foram,"-5)
punct(Foram,"-13)
punct(Foram,:)
```

Direct quotation can also be used without quotation marks:

```sdparse
Foram 40 mil vítimas de o golpe , informou a polícia . \n There were 40 thousand victims of the scam , the police reported .

ccomp:speech(informou,Foram)
punct(Foram,,)
```

When the reported speech is introduced by `SCONJ`, the clause is annotated as a regular `ccomp`:

```sdparse
A polícia informou que foram 40 mil vítimas do golpe . \n The police reported that there were 40 thousand victims of the scam .

ccomp(informou,foram)
mark(foram,que)
```

</details>

</details>
