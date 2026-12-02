# `expl:pass` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/expl-pass.html)

## UD General Definition

**`expl:pass`** — *reflexive pronoun used in reflexive passive* ([UD General ↗](https://universaldependencies.org/u/dep/expl-pass.html))

> Reflexive pronouns (see the feature `Reflex`) are used in various constructions in Slavic, Romance and Germanic languages,
> including so-called _reflexive passive,_ which in UD uses the relation subtype `expl:pass`.
>
> For example, in Czech:

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a></li></ul></div>

**Documented in 4/14 curated varieties**: [`fr`](/languages/fr/dep/expl-pass), [`it`](/languages/it/dep/expl-pass), [`pt`](/languages/pt/dep/expl-pass), [`lij`](/languages/lij/dep/expl-pass)

No dedicated `dep/expl-pass.md` page in: `ca`, `es`, `gl`, `ro`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | expletive | 48 | 1 | [`fr/dep/expl-pass`](/languages/fr/dep/expl-pass) |
| **Italian** | `it` | Tier 1 | expletive passive | 111 | 2 | [`it/dep/expl-pass`](/languages/it/dep/expl-pass) |
| **Portuguese** | `pt` | Tier 1 | expletive passive | 104 | 1 | [`pt/dep/expl-pass`](/languages/pt/dep/expl-pass) |
| **Ligurian** | `lij` | Tier 2 | reflexive passive marker | 127 | 1 | [`lij/dep/expl-pass`](/languages/lij/dep/expl-pass) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/expl-pass.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/expl-pass.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 42 words</summary>

*Shortdef: expletive* · [Open original page](/languages/fr/dep/expl-pass)

The `expl:pass` relation is used in **UD_French-GSD** and **UD_French-Sequoia** for passive reflexive constructions (the lemma of the dependent of the relation is always *se*)

```sdparse
La terreur s' installe \n The terror sets in
expl:pass(installe,s')
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 105 words</summary>

*Shortdef: expletive passive* · [Open original page](/languages/it/dep/expl-pass)

The relation <code>expl:pass</code> is a sub-class of <code>expl</code>, specific for the passivizing use of the clitic *si*. We can have this construction only for transitive verbs at the 3° singular or plural person form. The verb comes with the clitic pronoun, which does not cover any syntactic or semantic role of the verb. The role of subject is played by the syntactic object, which becomes a passive subject ([`nsubj:pass`](https://universaldependencies.org/languages/it/dep/nsubj-pass)).

```sdparse
Fra quattro giorni si aprirà il Salone internazionale di l' automobile
expl:pass(aprirà, si)
nsubj:pass(aprirà, Salone)
```
```sdparse
Si puniscano i praticanti stregnoni .
expl:pass(puniscano, Si)
nsubj:pass(puniscano, praticanti)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 99 words</summary>

*Shortdef: expletive passive* · [Open original page](/languages/pt/dep/expl-pass)

This relation is used for reflexive clitics attached to transitive
verbs and acting as a voice marker (passive).

```sdparse
Deveria se dotar de medidas que permitam o perdão judicial.
expl(dotar, se)
```

Some languages, as Portuguese, do not have expletives of the English sort, including most languages
with free pro-drop (the ability to use zero anaphora rather than overt pronouns). In languages with
expletives of this sort, they can be positioned where normally a core argument appears: the subject
and direct object (and even indirect object) slots, as in the examples below.

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 123 words</summary>

*Shortdef: reflexive passive marker* · [Open original page](/languages/lij/dep/expl-pass)

The `expl:pass` relation is used for _se_ when it functions as a passivising clitic in a reflexive passive or mediopassive construction. The clause has a passive subject, annotated [`nsubj:pass`](https://universaldependencies.org/languages/lij/dep/nsubj-pass) or [`csubj:pass`](https://universaldependencies.org/languages/lij/dep/csubj-pass).

```conllu
1	i	o	DET	_	_	2	det	_	Gloss=the
2	prexi	prexo	NOUN	_	Number=Plur	6	nsubj:pass	_	Gloss=prices
3	no	no	ADV	_	_	6	advmod	_	Gloss=not
4	se	se	PRON	_	_	6	expl:pass	_	Gloss=PASS
5	peuan	poei	AUX	_	Number=Plur|Person=3	6	aux	_	Gloss=can
6	stimmâ	stimmâ	VERB	_	_	0	root	_	Gloss=estimate

```

Impersonal _se_ takes [`expl:impers`](https://universaldependencies.org/languages/lij/dep/expl-impers). An inherently reflexive clitic takes [`expl:pv`](https://universaldependencies.org/languages/lij/dep/expl-pv), while a reflexive clitic that realises an argument takes [`obj`](https://universaldependencies.org/u/dep/obj.html) or [`iobj`](https://universaldependencies.org/languages/lij/dep/iobj).

</details>

</details>
