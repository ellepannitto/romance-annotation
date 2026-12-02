# `compound` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/compound.html)

## UD General Definition

**`compound`** — *compound* ([UD General ↗](https://universaldependencies.org/u/dep/compound.html))

> The `compound` relation is used to analyze compounds, that is, combinations of lexemes that morphosyntactically behave as single words. Commonly occurring cases are:
>
> - Nominal compounds written as separate words, for example English _<b>apple juice</b>_.
> - Particle verbs where the particle is realized as a separate word (which may alternate with affixed particles), for example Swedish _<b>byta ut</b>_ ('exchange'; cf. _<b>utbytt</b>_, 'exchanged'). The subtype `compound:prt` is commonly used in this case.
> - Serial verbs, for which the subtype `compound:svc` is commonly used, as in this Nupe example [(Tallerman 2014)](https://doi.org/10.4324/9780429243592):

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a></li></ul></div>

**Documented in 4/14 curated varieties**: [`fr`](/languages/fr/dep/compound), [`it`](/languages/it/dep/compound), [`pt`](/languages/pt/dep/compound), [`ro`](/languages/ro/dep/compound)

No dedicated `dep/compound.md` page in: `ca`, `es`, `gl`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | compound | 137 | 5 | [`fr/dep/compound`](/languages/fr/dep/compound) |
| **Italian** | `it` | Tier 1 | compound | 129 | 9 | [`it/dep/compound`](/languages/it/dep/compound) |
| **Portuguese** | `pt` | Tier 1 | compound | 107 | 3 | [`pt/dep/compound`](/languages/pt/dep/compound) |
| **Romanian** | `ro` | Tier 1 | compound | 41 | 1 | [`ro/dep/compound`](/languages/ro/dep/compound) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/compound.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/compound.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 127 words</summary>

*Shortdef: compound* · [Open original page](/languages/fr/dep/compound)

The `compound` relation is one of three relations for multiword expressions (MWEs) (the other two being [`fixed`](https://universaldependencies.org/languages/fr/dep/fixed) and [`flat`](https://universaldependencies.org/languages/fr/dep/flat)).
It is rarely used in French corpora and not used at all in **UD_French-FTB** and in **UD_French-Sequoia**.

```sdparse
ambiance chalet \n
compound(ambiance, chalet)
```

```sdparse
début décembre  \n beginning (of) December
compound(début, décembre)
```

Here are some examples from **UD_French-Spoken**:

```sdparse
alors vote sanction ou pas \n so sanction vote or not
compound(vote,sanction)
```

```sdparse
ce serveur américain est une sorte de club VIP réservé à la jet set \n this american server is a kind of VIP club only for the jet set
compound(jet,set)
```

```sdparse
elle voit le garçon pâtissier \n she can see the young pastry chef
compound(garçon,pâtissier)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 115 words</summary>

*Shortdef: compound* · [Open original page](/languages/it/dep/compound)

`compound` in Italian is used for noun compounds and numbers (e.g. numbers expressed alphabetically). <code>compound</code> is not used to mark only traditional compounds, but also terms that frequently appear together, words juxtaposed or separated by graphical signs (like "-"). 

```sdparse
gli uffici leva
compound(uffici, leva)
```
```sdparse
il campo profughi
compound(profughi, campo)
```
```sdparse
la data limite
compound(data, limite)
```
```sdparse
tra donne deputate
compound(donne, deputate)
```
```sdparse
la parola chiave
compound(parola, chiave)
```
```sdparse
l' indirizzo e-mail
compound(indirizzo, e-mail)
```
```sdparse
Oggi la 10 km donne
compound(km, donne)
det(km, la)
nummod(km, 10)
```
```sdparse
200 mila
compound(mila, 200)
```
```sdparse
Centro - destra
compound(Centro, destra)
punct(Centro, -)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 99 words</summary>

*Shortdef: compound* · [Open original page](/languages/pt/dep/compound)

`compound` is one of the three relations in UD for compounding.

It is used for

- any kind of X<sup>0</sup> compounding: noun compounds (e.g., *linha vermelha*), but also verb and
adjective compounds that are more common in other languages (_guarda-chuva, nova era_).
```sdparse
nova era
compound(era, nova)
```


- for numbers

```sdparse
a décima primeira rodada
compound(décima, primeira)
```

```sdparse
vendas de US$ 150 milhões
compound(milhões, 150)
```


The two other compounding relations are:

- [`fixed`](https://universaldependencies.org/languages/pt/dep/fixed) for fixed grammaticized expressions with function words
- [`flat`](https://universaldependencies.org/languages/pt/dep/flat) for proper nouns constituted of multiple nominal elements

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 35 words</summary>

*Shortdef: compound* · [Open original page](/languages/ro/dep/compound)

`compound` is used for linking compound words of any part of speech:

```sdparse
Am patru mii de lei . \n Have-I four thousand of lei .
compound(mii, patru)
```

</details>

</details>
