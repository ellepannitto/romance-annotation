# `aux:pass` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/aux-pass.html)

## UD General Definition

**`aux:pass`** — *passive auxiliary* ([UD General ↗](https://universaldependencies.org/u/dep/aux-pass.html))

> A passive auxiliary of a clause is a form of the [auxiliary verb](cs-pos/AUX) _být_ “to be”
> used to construct the periphrastic passive voice (in any tense or in the infinitive).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q04-aux-and-modals">04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) &amp; stale auxpass</a></li></ul></div>

**Documented in 9/14 curated varieties**: [`es`](/languages/es/dep/aux-pass), [`fr`](/languages/fr/dep/aux-pass), [`it`](/languages/it/dep/aux-pass), [`pt`](/languages/pt/dep/aux-pass), [`ro`](/languages/ro/dep/aux-pass), [`lij`](/languages/lij/dep/aux-pass), [`oc`](/languages/oc/dep/aux-pass), [`scn`](/languages/scn/dep/aux-pass), [`pro`](/languages/pro/dep/aux-pass)

No dedicated `dep/aux-pass.md` page in: `ca`, `gl`, `sc`, `fro`, `frm`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | passive auxiliary | 42 | 1 | [`es/dep/aux-pass`](/languages/es/dep/aux-pass) |
| **French** | `fr` | Tier 1 | passive auxiliary | 92 | 2 | [`fr/dep/aux-pass`](/languages/fr/dep/aux-pass) |
| **Italian** | `it` | Tier 1 | passive auxiliary | 313 | 9 | [`it/dep/aux-pass`](/languages/it/dep/aux-pass) |
| **Portuguese** | `pt` | Tier 1 | passive auxiliary | 58 | 3 | [`pt/dep/aux-pass`](/languages/pt/dep/aux-pass) |
| **Romanian** | `ro` | Tier 1 | passive auxiliary | 43 | 1 | [`ro/dep/aux-pass`](/languages/ro/dep/aux-pass) |
| **Ligurian** | `lij` | Tier 2 | passive auxiliary | 139 | 1 | [`lij/dep/aux-pass`](/languages/lij/dep/aux-pass) |
| **Occitan** | `oc` | Tier 2 | passive auxiliary | 129 | 3 | [`oc/dep/aux-pass`](/languages/oc/dep/aux-pass) |
| **Sicilian** | `scn` | Tier 2 | passive auxiliary | 41 | 1 | [`scn/dep/aux-pass`](/languages/scn/dep/aux-pass) |
| **Old Occitan** | `pro` | Tier 3 | passive auxiliary | 99 | 2 | [`pro/dep/aux-pass`](/languages/pro/dep/aux-pass) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/aux-pass.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/aux-pass.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (9 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 37 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/es/dep/aux-pass)

The relation `aux:pass` is used to attach a passive auxiliary to the participle of the lexical verb.

```sdparse
Kennedy fue asesinado . \n Kennedy was murdered .
aux:pass(asesinado, fue)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 86 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/fr/dep/aux-pass)

A passive auxiliary of a clause is a non-main verb of the clause which contains the passive information.
In French, only the verb _être_ can be a passive auxiliary.

```sdparse
Kennedy fut assassiné \n Kennedy was murdered
aux:pass(assassiné, fut)
```

Other auxiliaries associated with the same main verb are not labeled `aux:pass` but `aux` or `aux:tense` since they do not themselves indicate passive voice.

```sdparse
Kennedy a été assassiné \n Kennedy has been murdered
aux:pass(assassiné, été)
aux(assassiné, a)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 300 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/it/dep/aux-pass)

A passive auxiliary (*essere*/*venire*) of a clause is a non-main verb of the clause which conveys information about the passive voice. 

```sdparse
L' escursione era guidata da Castiglioni
aux:pass(guidata, era)
```
```sdparse
Le norme sono determinate da leggi speciali
aux:pass(determinate, sono)
```

Sometimes the verb *essere* to be can be substituted by other verbs that assume the same function, like *andare* (to go) and *venire* (to come). 

*Andare* is used both to express a very strong need (see the first example below), or for passive progressive forms with an impersonal value.

```sdparse
I programmi vanno coordinati .
aux:pass(vanno, coordinati)
```
```sdparse
Il documento è andato perduto .
aux:pass(perduto, andato)
aux(perduto, è)
```

*Venire* is used as <code>aux:pass</code> to clearly express the passive information when the main verb is ambiguous: some verbs, like *lavare* to wash, with *essere* as auxiliary might seem a description of a property rather than passice forms, while with *venire* the passive construction is evident (*la finestra è lavata* vs *la finestra viene lavata [da qualcuno]*). Note in fact that *venire* is only used for simple tenses, because in past tenses the passive action is expressed by the participle (see the next section for how to annotate it).

```sdparse
Quando venne costruito il Titanic ?
aux:pass(costruito, venne)
```
```sdparse
Cosa viene prodotto da la Oracle ?
aux:pass(prodotto, viene)
```
```sdparse
La sua immagine viene liquidata
aux:pass(liquidata, viene)
```

Note that periphrastic tenses in passive constructions are marked as follows, by distinguishing between the passive auxiliary (i.e. that immediately preceding the verbal head) which is marked as <code>aux:pass</code> and the tense auxiliaries (the preceding ones) which are marked as [`aux`](https://universaldependencies.org/languages/it/dep/aux_).

```sdparse
è stato trovato
aux:pass(trovato, stato)
aux(trovato, è)
```
```sdparse
potrebbe essere stato trovato
aux:pass(trovato, stato)
aux(trovato, essere)
aux(trovato, potrebbe)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 51 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/pt/dep/aux-pass)

A passive auxiliary of a clause is a non-main verb of the clause which
contains the passive information.

```sdparse
algo precisa ser feito
aux:pass(feito, ser)
```

```sdparse
o Exército é chamado para ajudar
aux:pass(chamado, é)
```

```sdparse
é chegado o momento
aux:pass(chegado, é)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 38 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/ro/dep/aux-pass)

A passive auxiliary of a clause is a non-main verb of the clause which contains the passive information.

```sdparse
A fost spânzurat . \n Has been hanged .
aux:pass(spânzurat, fost)
```

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 134 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/lij/dep/aux-pass)

The `aux:pass` relation links an auxiliary marking the passive voice to the main participle. The participle is the head of the clause.

```conllu
1	a	o	DET	_	_	2	det	_	Gloss=the
2	deçixon	deçixon	NOUN	_	_	7	nsubj:pass	_	Gloss=decision
3	a	o	PRON	_	_	7	expl	_	Gloss=it
4	l’	l'	PART	_	_	7	dep	_	SpaceAfter=No
5	é	ëse	AUX	_	_	7	aux	_	Gloss=has
6	stæta	ëse	AUX	_	_	7	aux:pass	_	Gloss=been
7	piggiâ	piggiâ	VERB	_	_	0	root	_	Gloss=taken

```

In an auxiliary chain, only the auxiliary marking the passive voice takes [`aux:pass`](https://universaldependencies.org/languages/lij/dep/aux-pass); preceding tense, aspect or modal auxiliaries take plain [`aux`](https://universaldependencies.org/u/dep/aux.html). When the participle is an adjectival predicate, _ëse_ takes [`cop`](https://universaldependencies.org/languages/lij/dep/cop) instead.

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 122 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/oc/dep/aux-pass)

A passive auxiliary of a clause is a non-main verb of the clause which contains the passive information.
In the Old Gascon corpus **UD_Occitan-CorAG**, only the verb _eser_ (modern Occitan _èsser_) can have this function.


Some examples from **UD_Occitan-CorAG**:

```sdparse
quar lo pay es thiencut de pagar son delicte \n because the father is obliged to pay for his crime
aux:pass(thiencut, es)
```

```sdparse
Item, ni a ost sino ayssicum dessus es escruit \n nor (to give) army as it is described above
aux:pass(escruit, es)
```

```sdparse
et era deyt que ed sabia melhs las costumas de la terra \and it was said that he knew better the customs of the land
aux:pass(deyt, era)
```

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 36 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/scn/dep/aux-pass)

A passive auxiliary (*essiri*) of a clause is a non-main verb of the clause which conveys information about the passive voice. 

```sdparse
A màchina fu arrivutata
aux:pass(arrivutata, fu)
```

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 94 words</summary>

*Shortdef: passive auxiliary* · [Open original page](/languages/pro/dep/aux-pass)

A passive auxiliary of a clause is a non-main verb of the clause which contains the passive information.

```sdparse
et lo fen et la palha de la terra son prees\n and the hay and the straw of the land are taken

aux:pass(prees, son)
```

Other auxiliaries associated with the same main verb are not labeled `aux:pass` but `aux`since they do not themselves indicate passive voice.

```sdparse
Asso es estat judyat per Bernat de Tholose\n This has been judged by Bernard of Toulouse
aux:pass(judyat, estat)
aux(judyat, es)
```

</details>

</details>
