# `nsubj:pass` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/nsubj-pass.html)

## UD General Definition

**`nsubj:pass`** — *passive nominal subject* ([UD General ↗](https://universaldependencies.org/u/dep/nsubj-pass.html))

> A passive nominal subject is a noun phrase which is the syntactic
> subject of a passive clause.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/nsubj-pass), [`fr`](/languages/fr/dep/nsubj-pass), [`it`](/languages/it/dep/nsubj-pass), [`pt`](/languages/pt/dep/nsubj-pass), [`ro`](/languages/ro/dep/nsubj-pass), [`lij`](/languages/lij/dep/nsubj-pass)

No dedicated `dep/nsubj-pass.md` page in: `ca`, `gl`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | passive nominal subject | 53 | 1 | [`es/dep/nsubj-pass`](/languages/es/dep/nsubj-pass) |
| **French** | `fr` | Tier 1 | passive nominal subject | 54 | 1 | [`fr/dep/nsubj-pass`](/languages/fr/dep/nsubj-pass) |
| **Italian** | `it` | Tier 1 | passive nominal subject | 79 | 3 | [`it/dep/nsubj-pass`](/languages/it/dep/nsubj-pass) |
| **Portuguese** | `pt` | Tier 1 | passive nominal subject | 56 | 1 | [`pt/dep/nsubj-pass`](/languages/pt/dep/nsubj-pass) |
| **Romanian** | `ro` | Tier 1 | passive nominal subject | 47 | 1 | [`ro/dep/nsubj-pass`](/languages/ro/dep/nsubj-pass) |
| **Ligurian** | `lij` | Tier 2 | nominal passive subject | 122 | 1 | [`lij/dep/nsubj-pass`](/languages/lij/dep/nsubj-pass) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/nsubj-pass.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/nsubj-pass.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 49 words</summary>

*Shortdef: passive nominal subject* · [Open original page](/languages/es/dep/nsubj-pass)

The relation `nsubj:pass` is a subtype of [`nsubj`](https://universaldependencies.org/languages/es/dep/nsubj) and it is used for nominals that function
as subjects in a passive clause.


```sdparse
Pedro ha sido invitado por Juan . \n Pedro has been invited by Juan .
nsubj:pass(invitado, Pedro)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 50 words</summary>

*Shortdef: passive nominal subject* · [Open original page](/languages/fr/dep/nsubj-pass)

A passive nominal subject is a noun phrase which is the syntactic subject of a passive clause.

```sdparse
La course a été gagnée par le plus jeune participant . \n The race got won by the youngest participant .
nsubj:pass(gagnée, course)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 73 words</summary>

*Shortdef: passive nominal subject* · [Open original page](/languages/it/dep/nsubj-pass)

A passive nominal subject is a noun phrase which is the syntactic subject of a passive clause (or more generally, any voice where the proto-agent argument does not become the subject of the clause).

```sdparse
Orejuela è stato trasferito a Bogotà.
nsubj:pass(trasferito, Orejuela)
```
```sdparse
Vengono applicate placche .
nsubj:pass(applicate, placche)
```
```sdparse
Tutte le persone sono state poi trasportate a Brindisi.
nsubj:pass(trasportate, persone)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 52 words</summary>

*Shortdef: passive nominal subject* · [Open original page](/languages/pt/dep/nsubj-pass)

A passive nominal subject is a noun phrase which is the syntactic
subject of a passive clause (or more generally, any voice where the proto-agent argument does not become the subject of the clause).

```sdparse
Peças podem ser encontradas em leilão
nsubj:pass(encontradas, Peças)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 44 words</summary>

*Shortdef: passive nominal subject* · [Open original page](/languages/ro/dep/nsubj-pass)

A passive nominal subject is a noun phrase which is the syntactic subject of a passive clause.

```sdparse
Cântecul a fost compus de interpret . \n Song-the has been composed by singer .
nsubj:pass(compus, Cântecul)
```

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 118 words</summary>

*Shortdef: nominal passive subject* · [Open original page](/languages/lij/dep/nsubj-pass)

The `nsubj:pass` relation is used for the nominal subject of a passive predicate.

```conllu
1	a	o	DET	_	_	2	det	_	Gloss=the
2	deçixon	deçixon	NOUN	_	_	7	nsubj:pass	_	Gloss=decision
3	a	o	PRON	_	_	7	expl	_	Gloss=it
4	l’	l'	PART	_	_	7	dep	_	SpaceAfter=No
5	é	ëse	AUX	_	_	7	aux	_	Gloss=has
6	stæta	ëse	AUX	_	_	7	aux:pass	_	Gloss=been
7	piggiâ	piggiâ	VERB	_	_	0	root	_	Gloss=taken

```

The same relation is used for the nominal subject of reflexive passive and mediopassive constructions whose clitic takes [`expl:pass`](https://universaldependencies.org/languages/lij/dep/expl-pass). A clausal passive subject takes [`csubj:pass`](https://universaldependencies.org/languages/lij/dep/csubj-pass).

</details>

</details>
