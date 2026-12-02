# `amod` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/amod.html)

## UD General Definition

**`amod`** — *adjectival modifier* ([UD General ↗](https://universaldependencies.org/u/dep/amod.html))

> An adjectival modifier of a noun (or pronoun) is any adjectival phrase that serves
> to modify the noun (or pronoun). The relation applies whether the meaning of the noun 
> is modified in a compositional way (e.g., _large house_) or an idiomatic way (_hot dogs_).
>
> An `amod` dependent may have its own modifiers (e.g., _very large house_) but the dependent should not be a clause. If it is a clause, then `acl` should be used.

**Documented in 6/14 curated varieties**: [`es`](/languages/es/dep/amod), [`fr`](/languages/fr/dep/amod), [`it`](/languages/it/dep/amod), [`pt`](/languages/pt/dep/amod), [`ro`](/languages/ro/dep/amod), [`fro`](/languages/fro/dep/amod)

No dedicated `dep/amod.md` page in: `ca`, `gl`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | adjectival modifier | 39 | 1 | [`es/dep/amod`](/languages/es/dep/amod) |
| **French** | `fr` | Tier 1 | adjectival modifier | 93 | 3 | [`fr/dep/amod`](/languages/fr/dep/amod) |
| **Italian** | `it` | Tier 1 | adjectival modifier | 167 | 7 | [`it/dep/amod`](/languages/it/dep/amod) |
| **Portuguese** | `pt` | Tier 1 | adjectival modifier | 149 | 3 | [`pt/dep/amod`](/languages/pt/dep/amod) |
| **Romanian** | `ro` | Tier 1 | adjectival modifier | 52 | 1 | [`ro/dep/amod`](/languages/ro/dep/amod) |
| **Old French** | `fro` | Tier 3 | adjectival modifier | 201 | 2 | [`fro/dep/amod`](/languages/fro/dep/amod) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/amod.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/amod.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 34 words</summary>

*Shortdef: adjectival modifier* · [Open original page](/languages/es/dep/amod)

An adjectival modifier of an NP is any adjectival phrase that serves to modify the meaning of the NP.

```sdparse
Encuentran materiales peligrosos .
amod(materiales, peligrosos)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 86 words</summary>

*Shortdef: adjectival modifier* · [Open original page](/languages/fr/dep/amod)

An adjectival modifier of a nominal is any adjectival phrase that serves to modify the meaning of the nominal head.

```sdparse
Marc boit du vin rouge \n Marc drinks red wine
amod(vin, rouge)
```

Here are a few examples from **UD_French-Spoken**:

```sdparse
ah moi je suis une fille extrêmement pudique \n well I'm an extremely modest girl
amod(fille, pudique)
```

```sdparse
on vit vraiment dans un petit microcosme \n we truly live in a small microcosm
amod(microcosme, petit)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 156 words</summary>

*Shortdef: adjectival modifier* · [Open original page](/languages/it/dep/amod)

An adjectival modifier is any adjective that serves to modify the meaning of a nominal head. In Italian, adjectival modifiers can occur both in pre- and post-nominal position. Note that in Italian the class of adjectives also includes ordinal numerals which thus can be adjectival modifiers (always depending on the context). Adjectives can be found as modifiers of nouns, verbs, pronouns, adverbs and other adjectives. 

```sdparse
la magistratura/NOUN militare
amod(magistratura, militare)
```
```sdparse
i prossimi giorni/NOUN
amod(giorni, prossimi)
```
```sdparse
la prima segnalazione/NOUN
amod(segnalazione, prima)
```
```sdparse
Qualcun/PRON altro/ADJ 
amod(Qualcun, altro)
```
```sdparse
Lasciato/VERB solo/ADJ 
amod(Lasciato, solo)
```
```sdparse
adottare principi/NOUN il più/ADV possibile/ADJ semplici/ADJ 
amod(semplici, possibile)
amod(principi, semplici)
advmod(possibile, più)
```

There are no instances of adjectives as sentence root in Italian, unless they are part of a verbal predicate with the verb *essere* as copula. 

```sdparse
ROOT I magistrati sono inamovibili/ADJ .
root(ROOT, inamovibili)
cop(inamovibili, sono)
```

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 142 words</summary>

*Shortdef: adjectival modifier* · [Open original page](/languages/pt/dep/amod)

An adjectival modifier of a noun is any adjectival phrase that serves
to modify the meaning of the noun. This relation is universal.

```sdparse
Desde o último dia 13, «Confissões de Adolescente» pode ser vista pelos teens portugueses.
amod(dia, último)
```

```sdparse
"Câmera Manchete" é o nome do novo programa jornalístico.
amod(programa, jornalístico)
amod(programa, novo)
```

```sdparse
Na época, o então ministro da Fazenda, Fernando Henrique Cardoso, fez um pronunciamento em cadeia nacional.
amod(ministro, então)
amod (cadeia, nacional)
```

Note that in the last example, "então" behaves as an adjective
(denotes "o atual ministro").

Note that "Confissões de Adolescente" and "ministro da Fazenda" are
multi word expressions and therefore "de Adolescente" and "da Fazenda"
are part of the mwe token in the current version of Portuguese corpus,
so they do not hold the `amod` relation.

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 47 words</summary>

*Shortdef: adjectival modifier* · [Open original page](/languages/ro/dep/amod)

An adjectival modifier of a noun is any adjectival phrase that serves to modify the meaning of the noun.

```sdparse
Sunt o persoană timidă . \n Am a person shy . (I am a shy person .)
amod(persoană, timidă)
```

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 185 words</summary>

*Shortdef: adjectival modifier* · [Open original page](/languages/fro/dep/amod)

An adjectival modifier of a noun, `amod`, is any adjectival phrase that serves to modify the meaning of the noun.

```conllu
**visual-style 6 7 amod	color:blue**
**visual-style 6	bgColor:blue**
**visual-style 6	fgColor:white**
**visual-style 7	bgColor:blue**
**visual-style 7	fgColor:white**
1	Tenez	_	VERB	VERcjg	_	0	root	_	_
2	les	_	DET	DETdef	_	3	det	_	_
3	clefs	_	NOUN	NOMcom	_	1	obj	_	_
4	de	_	ADP	PRE	_	6	case	_	_
5	ceste	_	DET	DETdem	_	6	det	_	_
6	citet	_	NOUN	NOMcom	_	3	nmod	_	_
7	large	_	ADJ	ADJqua	_	6	amod	_	_

```


```conllu
**visual-style 5 4 amod	color:blue**
**visual-style 5	bgColor:blue**
**visual-style 5	fgColor:white**
**visual-style 4	bgColor:blue**
**visual-style 4	fgColor:white**
1	Si	_	ADV	ADVgen	_	2	advmod	_	_
2	remeindreient	_	VERB	VERcjg	_	0	root	_	_
3	les	_	DET	DETdef	_	5	det	_	_
4	merveilluses	_	ADJ	ADJqua	_	5	amod	_	_
5	oz	_	NOUN	NOMcom	_	2	nsubj	_	_

```

</details>

</details>
