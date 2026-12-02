# `expl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/expl.html)

## UD General Definition

**`expl`** — *expletive* ([UD General ↗](https://universaldependencies.org/u/dep/expl.html))

> This relation captures expletive or pleonastic nominals. These are nominals that appear in an argument position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate. The main predicate of the clause (the verb or predicate adjective or noun) is the governor. In English, this is the case for some uses of *it* and *there*: the existential *there*, and *it* when used in extraposition constructions.  (Note that both *it* and *there* also have non-expletive uses.)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a></li></ul></div>

**Documented in 2/14 curated varieties**: [`it`](/languages/it/dep/expl-poss), [`ro`](/languages/ro/dep/expl-poss)

No dedicated `dep/expl-poss.md` page in: `ca`, `es`, `fr`, `gl`, `pt`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Italian** | `it` | Tier 1 | expletive | 457 | 11 | [`it/dep/expl-poss`](/languages/it/dep/expl-poss) |
| **Romanian** | `ro` | Tier 1 | possessively used reflexive clitic | 106 | 1 | [`ro/dep/expl-poss`](/languages/ro/dep/expl-poss) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/expl-poss.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/expl-poss.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (2 languages)</summary>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 441 words</summary>

*Shortdef: expletive* · [Open original page](/languages/it/dep/expl-poss)

This relation captures expletive or pleonastic nominals. These are nominals that appear in an argument position of a predicate but which do not themselves satisfy any of the semantic roles of the predicate. The main predicate of the clause (the verb or predicate adjective) is the governor. 
In Italian, this relation is used only with clitic pronouns in the following cases:

*	Pronouns in pronominal verbs which do not have a semantic role, such as *si* in *vergognarsi*.

```sdparse
Allora mi sono innervosita .
expl(innervosita, mi)
```
```sdparse
Dove si trova Hebron ?
expl(trova, si)
```

* For verbs which are true reflexives.

```sdparse
E si massacrano ancora .
expl(massacrano, si)
```
```sdparse
Si erano slegati tra loro .
expl(slegati, Si)
```

*	Existential construction with verb to be (*c'è*, *ci sono*).

```sdparse
In armeria ci sono 300 armature .
expl(sono, ci)
```
```sdparse
C'è gente nuova da ieri in pista .
expl(è, C')
```

**NB** Whenever possible, clitic pronouns are assigned a label that reflect their grammatical function. For this reason, if the pronoun appears in a reflexive construction of a transitive or intransitive active verb, than it's treated as <code>dobj</code> or <code>iobj</code>. 
In Italian clitics also appears in passive and impersonal constructions. For that, see the subclasses [`expl:pass`](https://universaldependencies.org/languages/it/dep/expl-pass) and [`expl:impers`](https://universaldependencies.org/languages/it/dep/expl-impers).


The relation <code>expl:impers</code> is a sub-class of <code>expl</code>, specific for the impersonal use of the clitic pronoun *si*. We can have an impersonal construction for every verb (transitive or intransitive) when the role of subject is played by the clitic itself, as an undefined subject.

```sdparse
Si prevede che viaggerà .
expl:impers(prevede, Si)
```

If there's a clitic in a construction with a modal or an auxiliary verb, than generally it is an impersonal construction. 

```sdparse
Si può procedere a sequestro .
expl:impers(procedere, Si)
```

In the construction with both *ci* and *si* (construction of the impersonal *ci*), the first clitic is marked as <code>expl</code>, while *si* as <code>expl:impers</code>, as follows.  

```sdparse
E' stata quello che ci si attendeva .
expl:impers(attendeva, si)
expl(attendeva, ci)
```

The relation <code>expl:pass</code> is a sub-class of <code>expl</code>, specific for the passivizing use of the clitic *si*. We can have this construction only for transitive verbs at the 3° singular or plural person form. The verb comes with the clitic pronoun, which does not cover any syntactic or semantic role of the verb. The role of subject is played by the syntactic object, which becomes a passive subject (<code>nsubjpass</code>).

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

<details open>
<summary><strong>Romanian (<code>ro</code>)</strong> — 103 words</summary>

*Shortdef: possessively used reflexive clitic* · [Open original page](/languages/ro/dep/expl-poss)

A dative reflexive clitic can in certain contexts mean possession of the direct object by the
subject of the clause. The construction is comparable to the middle voice of old Indo-European
languages such as Ancient Greek. We attach the dative clitic to the main verb using the
relation `expl:poss`.

```sdparse
Clientă cu artrită gravă și- a rupt șoldul . \n A-client with an-arthritis severe herself has broken hip .
nsubj(rupt, Clientă)
nmod(Clientă, artrită)
case(artrită, cu)
amod(artrită, gravă)
expl:poss(rupt, și-)
aux(rupt, a)
obj(rupt, șoldul)
punct(rupt, .)
```

“A client with severe arthritis broke her hip.”

</details>

</details>
