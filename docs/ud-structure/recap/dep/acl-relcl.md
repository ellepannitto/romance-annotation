# `acl:relcl` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/acl-relcl.html)

## UD General Definition

**`acl:relcl`** — *relative clause modifier* ([UD General ↗](https://universaldependencies.org/u/dep/acl-relcl.html))

> A relative clause modifier of a nominal is a clause that modifies the nominal,
> whereas the nominal is coreferential with a constituent inside the relative
> clause (here the constituent may be realized as a relative pronoun, another
> relative word, or it may not be overtly realized at all). The `acl:relcl`
> relation points from the head of the modified nominal to the head of the
> relative clause.
>
> Depending on language, it may be required that relative clauses are finite.
> For example, English non-finite clauses are traditionally not termed relative;
> therefore, _the girl <b>that was born today</b>_ is a relative clause because
> it is finite, while _the girl <b>born today</b>_ is non-finite (the participle
> is not accompanied by a finite auxiliary) and it uses the plain `acl`
> relation. In other languages however, the distinction between finite and
> non-finite clauses may not exist or may not be used as a criterion for relative
> clauses.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q11-relative-clauses">11. Relative clauses (acl:relcl &amp; *:relcl extensions)</a></li></ul></div>

**Documented in 7/14 curated varieties**: [`fr`](/languages/fr/dep/acl-relcl), [`it`](/languages/it/dep/acl-relcl), [`pt`](/languages/pt/dep/acl-relcl), [`lij`](/languages/lij/dep/acl-relcl), [`oc`](/languages/oc/dep/acl-relcl), [`scn`](/languages/scn/dep/acl-relcl), [`pro`](/languages/pro/dep/acl-relcl)

No dedicated `dep/acl-relcl.md` page in: `ca`, `es`, `gl`, `ro`, `sc`, `fro`, `frm`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **French** | `fr` | Tier 1 | relative clause modifier | 140 | 3 | [`fr/dep/acl-relcl`](/languages/fr/dep/acl-relcl) |
| **Italian** | `it` | Tier 1 | relative clauses | 157 | 5 | [`it/dep/acl-relcl`](/languages/it/dep/acl-relcl) |
| **Portuguese** | `pt` | Tier 1 | acl:relcl | 64 | 1 | [`pt/dep/acl-relcl`](/languages/pt/dep/acl-relcl) |
| **Ligurian** | `lij` | Tier 2 | relative clause | 117 | 1 | [`lij/dep/acl-relcl`](/languages/lij/dep/acl-relcl) |
| **Occitan** | `oc` | Tier 2 | relative clause modifier | 115 | 2 | [`oc/dep/acl-relcl`](/languages/oc/dep/acl-relcl) |
| **Sicilian** | `scn` | Tier 2 | relative clauses | 64 | 1 | [`scn/dep/acl-relcl`](/languages/scn/dep/acl-relcl) |
| **Old Occitan** | `pro` | Tier 3 | relative clause modifier | 115 | 2 | [`pro/dep/acl-relcl`](/languages/pro/dep/acl-relcl) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/acl-relcl.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/acl-relcl.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (7 languages)</summary>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 134 words</summary>

*Shortdef: relative clause modifier* · [Open original page](/languages/fr/dep/acl-relcl)

The `acl:relcl` relation is used in all French corpora for relative clauses modifying
a nominal. The relation points from the head of the nominal to the
head of the relative clause.

```sdparse
J'ai vu l' homme qui t' aime \n I saw the man who loves you
acl:relcl(homme, aime)
nsubj(aime, qui)
obj(aime, t')
```

Some examples from **UD_French-Spoken**:

```sdparse
j'ai eu envie d' être un intellectuel qui marque son temps \n I wanted to be an intellectual who marks his time
acl:relcl(intellectuel, marque)
nsubj(marque, qui)
```

```sdparse
est-ce que vous avez des enseignants dont vous vous souvenez particulièrement \n do you have teachers of whom you have a strong memory
acl:relcl(enseignants,souvenez)
obl:comp(souvenez,dont)
```

N.B.: For cleft sentences, the [`advcl:cleft`](https://universaldependencies.org/languages/fr/dep/advcl-cleft) subrelation is used in most French corpora.

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 148 words</summary>

*Shortdef: relative clauses* · [Open original page](/languages/it/dep/acl-relcl)

A relative clause is an instance of <code>acl</code>, characterized by finiteness and usually omission of the modified noun in the embedded clause. The noun can be omitted or, more frequently, substituted by a relative pronoun (*il quale*, *cui*), relative conjunction (*che*), or an adverb (*dove*). 

```sdparse
L' inchiesta che coinvolge Bernard Tapie
acl:relcl(inchiesta, coinvolge)
```
```sdparse
La vita , in cui il mutamento avviene
acl:relcl(vita, avviene)
```
```sdparse
In un bar di piazza San Giovanni dove hanno fatto irruzione gli agenti
acl:relcl(bar, fatto)
```
```sdparse
Tutti gli esseri umani sanno di poter essere più di ciò che sono .
acl:relcl(ciò, sono)
```

<code>acl:relcl</code> is also used for case of partitive relative clauses, i.e. propositional phrases introduced by *tra cui*, *fra cui* where the verb of the subordinate clause can be elided.

```sdparse
Persone tra cui molti bambini .
acl:relcl(Persone, bambini)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 58 words</summary>

*Shortdef: acl:relcl* · [Open original page](/languages/pt/dep/acl-relcl)

A relative clause modifier of an noun is a relative clause modifying
the noun.  The relation points from the noun that is modified to the
head of the relative clause. Relative clauses are finite.

```sdparse
A seca que atingiu as áreas produtoras de grãos não deve causar grandes estragos.
acl:relcl(seca, atingiu)
```

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 112 words</summary>

*Shortdef: relative clause* · [Open original page](/languages/lij/dep/acl-relcl)

The `acl:relcl` relation is used for a relative clause that modifies a noun. The modified noun has a role within the relative clause, usually represented by a relative word.

```conllu
1	o	o	DET	_	_	2	det	_	Gloss=the
2	libbro	libbro	NOUN	_	_	0	root	_	Gloss=book
3	ch’	che	PRON	_	_	5	obj	_	Gloss=that|SpaceAfter=No
4	ò	avei	AUX	_	_	5	aux	_	Gloss=I-have
5	accattou	accattâ	VERB	_	_	2	acl:relcl	_	Gloss=bought

```

Infinitival noun modifiers introduced by _da_ or _pe_ without an overt relative expression, and verbal participial modifiers, take plain [`acl`](https://universaldependencies.org/u/dep/acl.html). Adjectival modifiers take [`amod`](https://universaldependencies.org/u/dep/amod.html).

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 110 words</summary>

*Shortdef: relative clause modifier* · [Open original page](/languages/oc/dep/acl-relcl)

The `acl:relcl` relation is used in the Old Gascon corpus **UD_Occitan-CorAG** for relative clauses modifying
a noun or a pronoun. The relation points from the head of the nominal to the head of the relative clause.


Some examples from **UD_Occitan-CorAG**:

```sdparse
car la pene qui l'escrivan passare lo deffenedor deu passar et prener \n because the sentence that the copyist will suffer the defender must suffer and take
acl:relcl(pene, passare)
obj(passare, qui)
```

```sdparse
car, si no, lo qui coelher ac deu sere decebut \n because, if not, the one who must gather it will be disappointed
acl:relcl(lo, deu)
nsubj(deu, qui)

```

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 59 words</summary>

*Shortdef: relative clauses* · [Open original page](/languages/scn/dep/acl-relcl)

A relative clause is an instance of <code>acl</code>, characterized by finiteness and usually omission of the modified noun in the embedded clause. The noun can be omitted or, more frequently, substituted by a relative pronoun, relative conjunction, or an adverb. 

```sdparse
Chisti èranu cosi ca iḍḍu avìa a risòrbiri
acl:relcl(cosi, risòrbiri)
```

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 110 words</summary>

*Shortdef: relative clause modifier* · [Open original page](/languages/pro/dep/acl-relcl)

The `acl:relcl` relation is used in the Old Gascon corpus **Old_Occitan-CorAG** for relative clauses modifying
a noun or a pronoun. The relation points from the head of the nominal to the head of the relative clause.

Some examples from **UD_Occitan-CorAG**:

```sdparse
car la pene qui l'escrivan passare lo deffenedor deu passar et prener \n because the sentence that the copyist will suffer the defender must suffer and take
acl:relcl(pene, passare)
obj(passare, qui)
```

```sdparse
car, si no, lo qui coelher ac deu sere decebut \n because, if not, the one who must gather it will be disappointed
acl:relcl(lo, deu)
nsubj(deu, qui)

```

</details>

</details>
