# `parataxis:restart` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)

## UD General Definition

*Language-specific subtype of universal relation **`parataxis`** (parataxis) — not defined as a separate universal page in UD General ([`parataxis` in UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)).*

> The parataxis relation (from Greek for "place side by side") is a
> relation between a word (often the main predicate of a sentence) and other
> elements, such as a sentential parenthetical or a clause after a “:” or
> a “;”, placed side by side without any explicit
> coordination, subordination, or argument relation with the head word. Parataxis is a discourse-like equivalent of coordination, and so usually obeys an iconic ordering. Hence it is normal for the first part of a sentence to be the head and the second part to be the parataxis dependent, regardless of the headedness properties of the language.  But things do get more complicated, such as cases of parentheticals, which appear medially.

**Documented in 1/14 curated varieties**: [`it`](/languages/it/dep/parataxis-restart)

No dedicated `dep/parataxis-restart.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | restart | 159 | 1 | [`it/dep/parataxis-restart`](/languages/it/dep/parataxis-restart) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/parataxis-restart.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/parataxis-restart.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 152 words</summary>

*Shortdef: restart* · [Open original page](/languages/it/dep/parataxis-restart)

The specialization is used in KIParla, a corpus of spoken Italian, when the speaker abandons a construction and restarts it. The head of the restarted material is attached to the head of the abandoned construction. The abandoned part is kept in the tree and the restart is not syntactically integrated into it. It differs from [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), which marks a single repaired word or phrase, and from [parataxis:parenth](parataxis-parenth), where the main clause continues after the inserted material.

```conllu
**text = io ho da verb~ dovrei riuscire**
1	io	io	PRON	_	_	2	nsubj	_	_
2	ho	avere	VERB	_	_	0	root	_	_
3	da	da	ADP	_	_	4	mark	_	_
4	verb~	verb~	X	_	_	2	xcomp	_	Interrupted=Yes
5	dovrei	dovere	AUX	_	_	6	aux	_	_
6	riuscire	riuscire	VERB	_	_	2	parataxis:restart	_	_
```

</details>

</details>
