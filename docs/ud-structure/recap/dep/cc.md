# `cc` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/cc.html)

## UD General Definition

**`cc`** — *coordinating conjunction* ([UD General ↗](https://universaldependencies.org/u/dep/cc.html))

> A `cc` is the relation between a conjunct and
> an associated [coordinating conjunction](../pos/CCONJ).

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/cc), [`fr`](/languages/fr/dep/cc), [`it`](/languages/it/dep/cc), [`pt`](/languages/pt/dep/cc), [`ro`](/languages/ro/dep/cc), [`fro`](/languages/fro/dep/cc)

No dedicated `dep/cc.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | coordinating conjunction | 95 | 1 | [`es/dep/cc`](/languages/es/dep/cc) |
| **French** | `fr` | Tier 1 | coordinating conjunction | 160 | 4 | [`fr/dep/cc`](/languages/fr/dep/cc) |
| **Italian** | `it` | Tier 1 | coordinating conjunction | 220 | 7 | [`it/dep/cc`](/languages/it/dep/cc) |
| **Portuguese** | `pt` | Tier 1 | coordinating conjunction | 171 | 5 | [`pt/dep/cc`](/languages/pt/dep/cc) |
| **Romanian** | `ro` | Tier 1 | coordinating conjunction | 133 | 2 | [`ro/dep/cc`](/languages/ro/dep/cc) |
| **Old French** | `fro` | Tier 3 | coordinating conjunction | 159 | 1 | [`fro/dep/cc`](/languages/fro/dep/cc) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/cc.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/cc.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 90 words</summary>

*Shortdef: coordinating conjunction* · [Open original page](/languages/es/dep/cc)

A coordination is the relation between an element of coordination and the coordinating conjunction
word of the conjunct. (Note: different dependency grammars have different treatments of
coordination. We take one conjunct of coordination as the head of the coordination.)
A conjunction may also appear at the beginning of a sentence. This is also called a `cc`,
and it depends on the root predicate of the sentence.

```sdparse
María es guapa y simpática . \n María is pretty and friendly .
cc(simpática, y)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 152 words</summary>

*Shortdef: coordinating conjunction* · [Open original page](/languages/fr/dep/cc)

A coordinating conjunction relation holds between the head conjunct of a coordinate structure and any of the coordinating conjunction involved in the structure.
This also includes the first element in paired conjunctions like _ni_…_ni_ (_neither_…_nor_).
Note that we never treat punctuation as coordinating conjunctions.
For more on coordination, see the French [`conj`](https://universaldependencies.org/languages/fr/dep/conj) relation as well as the universal dependency page (`u-dep/conj`).

```sdparse
1500 euros par an et par enfant \n 1500 euros per child and per year
cc(enfant, et)
conj(an, enfant)
```

```sdparse
Et ce n'est pas la peine d'insister \n And it is not worth insisting
cc(peine, Et)
```

```sdparse
et j'ai vraiment mal vécu ça \n and I really didn't live this well
cc(vécu, et)
```

```sdparse
nous avons attendu sept ou huit heures dans la gare \n we waited for seven or eight hours at the station
conj(sept, huit)
cc(huit, ou)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 209 words</summary>

*Shortdef: coordinating conjunction* · [Open original page](/languages/it/dep/cc)

A coordinating conjunction relation (<code>cc</code>) holds between the head conjunct of a coordinate structure (which is taken to be the first conjunct) and the preceding coordinating conjunction. This also includes the first element in paired conjunctions like "*sia … sia*" (both…and). 

<code>cc</code> also marks the relation between a sentence initial coordinating conjunction and the sentence root. 

```sdparse
Due bambini e quattro tecnici
cc(tecnici, e)
```
```sdparse
a il mare e su le strade
cc(strade, e)
```
```sdparse
Gli occhi luccicano e la bocca si tende .
cc(tende, e)
```
```sdparse
né auspicabile né fattibile
cc(auspicabile, né-1)
cc(fattibile, né-3)
conj(auspicabile, fattibile)
```
```sdparse
Ma già si parla di epurazioni
cc(parla, Ma)
```
```sdparse
Ma non è il caso di pensare
cc(caso, Ma)
```

Elements that can assume the role of <code>cc</code> are POS tagged as <code>CONJ</code> and <code>SCONJ</code>, but there are also some <code>ADV</code> elements that have the role of conjunctions because they are used in a multiword expressions (for more on that see [`fixed`](https://universaldependencies.org/languages/it/dep/fixed)).

```sdparse
Il nome di Sartori , così come il quello di Alma , compare .
cc(quello, così)
fixed(così, come)
```

**NB** Note that punctuation is never treated as coordinating conjunction. 

For more on coordination, see the [`conj`](https://universaldependencies.org/languages/it/dep/conj) relation.

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 162 words</summary>

*Shortdef: coordinating conjunction* · [Open original page](/languages/pt/dep/cc)

For more on coordination, see the [`conj`](https://universaldependencies.org/languages/pt/dep/conj) relation.
A `cc` is the relation between a conjunct and
the preceding [coordinating conjunction](../pos/CCONJ) delimiting another conjunct.
(Note: different dependency grammars have different treatments of coordination.
We take the first conjunct as the head of the coordination.)

```sdparse
repúblicas gregas e romanas
conj(gregas, romanas)
cc(romanas, e)
```

```sdparse
Insana, mas saudável
cc(Insana, mas)
conj(Insana, saudável)
```

```sdparse
opção de retorno ou acesso à avenida Santo Amaro
cc(retorno, ou)
```

A coordinating conjunction may also appear at the beginning of a
sentence. This is also called a `cc`, and it depends on the root
predicate of the sentence.


```sdparse
E chegou lá.
cc(chegou, E)
```

Note that when many elements are coordinated, the `conj` relation holds between the connective and the first element of the conjunction.

```sdparse
Aqui era o quarto pobre , simples , limpo e acolhedor.
amod(quarto, pobre)
conj(pobre, simples)
conj(pobre, limpo)
conj(pobre, acolhedor)
cc(acolhedor, e)
```

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 127 words</summary>

*Shortdef: coordinating conjunction* · [Open original page](/languages/ro/dep/cc)

A `cc` is the relation between the first conjunct and the coordinating conjunction delimiting another conjunct:

```sdparse
Maria și Ion tocmai au sosit . \n Mary and John just have arrived .
cc(Maria, și)
conj(Maria, Ion)
```

A coordinating conjunction may also appear at the beginning of a sentence. This is also called a `cc`, and it depends on the root predicate of the sentence. (In fact there is a coordination that spans multiple sentences. We cannot attach a word to the first conjunct because it is in another sentence. Thus we attach it to the first conjunct available in the current sentence: its main predicate.)

```sdparse
Și au salutat gazda . \n And have greeted host-the
cc(salutat, Și)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 149 words</summary>

*Shortdef: coordinating conjunction* · [Open original page](/languages/fro/dep/cc)

A `cc` is the relation between a conjunct and a preceding coordinating conjunction. 

```conllu
**visual-style 11 8 cc color:blue**
**visual-style 11	bgColor:blue**
**visual-style 11	fgColor:white**
**visual-style 8	bgColor:blue**
**visual-style 8	fgColor:white**
1	et	_	CCONJ	CONcoo	_	3	cc:nc	_	_
2	einsi	_	ADV	ADVgen	_	3	advmod	_	_
3	firent	_	VERB	VERcjg	_	0	root	_	_
4	il	_	PRON	PROper	_	3	nsubj	_	_
5	par	_	ADP	PRE	_	7	case	_	_
6	l'	_	DET	DETdef	_	7	det	_	_
7	anemi	_	NOUN	NOMcom	_	3	obl	_	_
8	et	_	CCONJ	CONcoo	_	11	cc	_	_
9	par	_	ADP	PRE	_	11	case	_	_
10	son	_	DET	DETpos	_	11	det	_	_
11	amonestement	_	NOUN	NOMcom	_	7	conj	_	_

```

</details>

</details>
