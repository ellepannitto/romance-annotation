# `root` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/root.html)

## UD General Definition

**`root`** — *root* ([UD General ↗](https://universaldependencies.org/u/dep/root.html))

> The `root` grammatical relation points to the root of the sentence. A fake node `ROOT` is used as the governor. The `ROOT` node is indexed with 0, since the indexing of real words in the sentence starts at 1. (The `ROOT` node is not represented
> explicitly in CoNLL-U.)

**Documented in 5/14 curated varieties**: [`es`](/languages/es/dep/root), [`fr`](/languages/fr/dep/root), [`it`](/languages/it/dep/root), [`pt`](/languages/pt/dep/root), [`ro`](/languages/ro/dep/root)

No dedicated `dep/root.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | root | 82 | 2 | [`es/dep/root`](/languages/es/dep/root) |
| **French** | `fr` | Tier 1 | root | 127 | 4 | [`fr/dep/root`](/languages/fr/dep/root) |
| **Italian** | `it` | Tier 1 | root | 143 | 4 | [`it/dep/root`](/languages/it/dep/root) |
| **Portuguese** | `pt` | Tier 1 | root | 127 | 2 | [`pt/dep/root`](/languages/pt/dep/root) |
| **Romanian** | `ro` | Tier 1 | root | 115 | 4 | [`ro/dep/root`](/languages/ro/dep/root) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/root.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/root.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 75 words</summary>

*Shortdef: root* · [Open original page](/languages/es/dep/root)

The root grammatical relation points to the root of the sentence. A fake node "ROOT" is used as the governor. The ROOT node is indexed with "0", since the indexation of real words in the sentence starts at 1.

```sdparse
ROOT Me gusta el cine . \n I like the cinema .
root(ROOT, gusta)
```

```sdparse
ROOT María es simpática . \n María is friendly .
root(ROOT, es)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 118 words</summary>

*Shortdef: root* · [Open original page](/languages/fr/dep/root)

The `root` grammatical relation points to the root of the sentence.
A fake node `ROOT` is used as the governor.
The `ROOT` node is indexed with 0, since the indexing of real words in the sentence starts at 1.
There should only be one node with the `root` dependency relation in every tree.

```sdparse
ROOT J' aime les frites . \n I love French fries .
root(ROOT, aime)
```

```sdparse
ROOT Il est grand . \n He is tall .
root(ROOT, grand)
```

Some examples from **UD_French-Spoken**:

```sdparse
ROOT ils ont discuté \n they chatted
root(ROOT,discuté)
```

```sdparse
ROOT tu prends la grande rue \n you take the big street
root(ROOT,prends)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 134 words</summary>

*Shortdef: root* · [Open original page](/languages/it/dep/root)

The root grammatical relation points to the root of the sentence, so there's only one root for each sentence. In Italian the root is usually a verbal predicate, unless we are analysing a nominal phrase, where the root is a noun. 

```sdparse
ROOT Alcune chiamate partirono/VERB da il Quirinale .
root(ROOT, partirono)
```
```sdparse
ROOT Questa ricchezza è tutta apparenza/NOUN .
root(ROOT, apparenza)
cop(apparenza, è)
```
```sdparse
ROOT Ecco l' arringa/NOUN di Tiziana Maiolo .
root(ROOT, arringa)
```

If the main predicate is not present due to ellipsis and there are multiple orphaned dependents, the leftmost dependent should be promoted to the head (<code>root</code>) position and the other orphans should be attached to it.

```sdparse
ROOT Sorpresa/NOUN in la sorpresa .
root(ROOT, Sorpresa)
nmod(Sorpresa, sorpresa)
punct(Sorpresa, .)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 120 words</summary>

*Shortdef: root* · [Open original page](/languages/pt/dep/root)

The `root` grammatical relation points to the root of the sentence. A
fake node `ROOT` is used as the governor. The `ROOT` node is indexed
with 0, since the indexing of real words in the sentence starts at 1.
This relation is universal.

```sdparse
Eu quero viver !
root(ROOT, quero)
```

There should be just one node with the `root` dependency relation in every
tree. If the main predicate is not present (due to ellipsis) and there are
multiple orphaned dependents, the leftmost dependent should be promoted to
the head (root) position and the other orphans should be attached to it.

```sdparse
ROOT PT no governo .
root(ROOT, PT)
case(governo, em)
nmod(PT, governo)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 106 words</summary>

*Shortdef: root* · [Open original page](/languages/ro/dep/root)

The `root` grammatical relation points to the root of the sentence. A fake node "ROOT" is used as the governor. The ROOT node is indexed with "0", since the indexation of real words in the sentence starts at 1.

```sdparse
ROOT Copilul aleargă . \n ROOT Child-the runs .
root(ROOT, aleargă)
```

```sdparse
ROOT Vin imediat . \n ROOT Come-I immediately .
root(ROOT, Vin)
```

```sdparse
ROOT Fata este frumoasă . \n ROOT Girl-the is beautiful .
root(ROOT, frumoasă)
```

```sdparse
ROOT Este bine să mănânci de dimineață . \n ROOT Is well SA eat in morning.
root(ROOT, bine)
```

</details>

</details>
