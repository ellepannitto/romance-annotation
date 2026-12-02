# `dep` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/dep.html)

## UD General Definition

**`dep`** — *unspecified dependency* ([UD General ↗](https://universaldependencies.org/u/dep/dep.html))

> A dependency can be labeled as `dep` when it is impossible to determine a more precise relation.
> This may be because of a weird grammatical construction, or a limitation in conversion or parsing software.
> The use of `dep` should be avoided as much as possible.

**Documented in 4/14 curated varieties**: [`fr`](/languages/fr/dep/dep), [`it`](/languages/it/dep/dep), [`pt`](/languages/pt/dep/dep), [`lij`](/languages/lij/dep/dep)

No dedicated `dep/dep.md` page in: `ca`, `es`, `gl`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | unspecified dependency | 80 | 1 | [`fr/dep/dep`](/languages/fr/dep/dep) |
| **Italian** | `it` | Tier 1 | unspecified dependency | 83 | 1 | [`it/dep/dep`](/languages/it/dep/dep) |
| **Portuguese** | `pt` | Tier 1 | unspecified dependency | 88 | 1 | [`pt/dep/dep`](/languages/pt/dep/dep) |
| **Ligurian** | `lij` | Tier 2 | unspecified dependency | 87 | 1 | [`lij/dep/dep`](/languages/lij/dep/dep) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/dep.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/dep.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 75 words</summary>

*Shortdef: unspecified dependency* · [Open original page](/languages/fr/dep/dep)

A dependency is labeled as `dep` when a more precise dependency relation between two words cannot be determined.
This may be because of a weird grammatical construction, a limitation in software, a parser error, or because of an unresolved long distance dependency.

In French corpora, it is used for instance for euphonic element like *t* in:

```sdparse
Que se passe -t -il ? \n What happens?
dep(-il,-t)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 78 words</summary>

*Shortdef: unspecified dependency* · [Open original page](/languages/it/dep/dep)

A dependency is labeled as <code>dep</code> when a system is unable to determine a more precise dependency relation between two words. This may be because of a weird grammatical construction, a limitation in software, a parser error, or because of an unresolved long distance dependency. This is also the case of "broken" sentences like the one below.

```sdparse
è opportuno estendere tale programma vista la necessità di :
dep(necessità, di)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 83 words</summary>

*Shortdef: unspecified dependency* · [Open original page](/languages/pt/dep/dep)

A dependency is labeled as `dep` when a system is unable to
determine a more precise dependency relation between two words.  This
may be because of a weird grammatical construction, a limitation in
software (e.g. the Stanford Dependency conversion), a parser error, or
because of an unresolved long distance dependency.

```sdparse
Fica assim totalmente sinalizado o percurso
dep(Fica, sinalizado)
```

In this example `dep` is used due the ambiguity of _sinalizado_  between adjective and verb participle.

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 82 words</summary>

*Shortdef: unspecified dependency* · [Open original page](/languages/lij/dep/dep)

Euphonic _l’_ is a separate [`PART`](https://universaldependencies.org/languages/lij/pos/PART) token attached to the head of its clause with `dep`. It occurs before vowel-initial finite verb forms.

```conllu
1	a	o	DET	_	_	2	det	_	Gloss=the
2	figgiña	figgiña	NOUN	_	_	5	nsubj	_	Gloss=little-girl
3	a	o	PRON	_	_	5	expl	_	Gloss=she
4	l’	l'	PART	_	_	5	dep	_	SpaceAfter=No
5	arriva	arrivâ	VERB	_	_	0	root	_	Gloss=arrives

```

</details>

</details>
