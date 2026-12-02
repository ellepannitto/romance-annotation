# `parataxis` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/parataxis.html)

## UD General Definition

**`parataxis`** — *parataxis* ([UD General ↗](https://universaldependencies.org/u/dep/parataxis.html))

> The parataxis relation (from Greek for "place side by side") is a
> relation between a word (often the main predicate of a sentence) and other
> elements, such as a sentential parenthetical or a clause after a “:” or
> a “;”, placed side by side without any explicit
> coordination, subordination, or argument relation with the head word. Parataxis is a discourse-like equivalent of coordination, and so usually obeys an iconic ordering. Hence it is normal for the first part of a sentence to be the head and the second part to be the parataxis dependent, regardless of the headedness properties of the language.  But things do get more complicated, such as cases of parentheticals, which appear medially.

**Documented in 4/14 curated varieties**: [`es`](/languages/es/dep/parataxis), [`fr`](/languages/fr/dep/parataxis), [`it`](/languages/it/dep/parataxis), [`pt`](/languages/pt/dep/parataxis)

No dedicated `dep/parataxis.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | parataxis | 77 | 2 | [`es/dep/parataxis`](/languages/es/dep/parataxis) |
| **French** | `fr` | Tier 1 | parataxis | 152 | 3 | [`fr/dep/parataxis`](/languages/fr/dep/parataxis) |
| **Italian** | `it` | Tier 1 | parataxis | 338 | 3 | [`it/dep/parataxis`](/languages/it/dep/parataxis) |
| **Portuguese** | `pt` | Tier 1 | parataxis | 817 | 12 | [`pt/dep/parataxis`](/languages/pt/dep/parataxis) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/parataxis.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/parataxis.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (4 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 70 words</summary>

*Shortdef: parataxis* · [Open original page](/languages/es/dep/parataxis)

This document is a stub for the language-specific documentation
for `parataxis`.

```sdparse
Ya sé lo que llevaré a la fiesta: fruta y vino . \n I already know what I will bring to the party : fruit and wine .
parataxis(llevaré, fruta)
```

```sdparse
Se le echa ... vinagre ¿ sabes ? \n You add ... vinegar , you know ?
parataxis(echa, sabes)
```

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 144 words</summary>

*Shortdef: parataxis* · [Open original page](/languages/fr/dep/parataxis)

The parataxis relation (from Greek for "place side by side") is a relation between the main verb of a clause and other sentential elements, such as a sentential parenthetical, a clause after a ":" or a ";", or two sentences placed side by side without any explicit coordination or subordination.
More information can be found on the universal dependency page (`u-dep/parataxis`)

```sdparse
Les enfants jouent tout le temps, jouer est leur travail \n Children play all the time , play is their work  
parataxis(jouent, travail)
```

```sdparse
Les enfants ont le droit d'avoir du temps libre ( voir ci-dessous ) \n Children have a right to free time ( see below )
parataxis(ont, voir)
```

```sdparse
C'est l' idée : les enfants sont le futur \n That is the thought : children are the future
parataxis(idée, futur)
```

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 327 words</summary>

*Shortdef: parataxis* · [Open original page](/languages/it/dep/parataxis)

The parataxis relation (from Greek for “place side by side”) is a relation between a word (often the main predicate of a sentence) and other elements, such as a sentential parenthetical or a clause after a “:” or a “;”, placed side by side without any explicit coordination, subordination, or argument relation with the head word. 
In Italian it is typically used with direct dialogs, introduced by declarative verbs. For other uses see the universal page of the same tag.

**Treatment of reported speech**
```sdparse
" Ma no , non è così - replica Ante - .
cop(così, è)
parataxis(così, replica)
```

**Interjected clauses**
```sdparse
come hanno fatto sempre per tre anni ( mi dicono )
parataxis(fatto, dicono)
```

**Side-by-side sentences ("run-on sentences")**
```sdparse
e adesso non si può fermare , questi sono contratti vecchi.
parataxis(fermare, contratti)
```

The following specializations are used in the PoSTWITA, a tweet corpus, since for that text genre it was deeemed necessary 
to resort to an extensive use of parataxis, and of different flavours for different uses, in order to preserve the unit of tweets:

* [parataxis:appos](parataxis-appos) is used for appositive sentences 
* [parataxis:discourse](parataxis-discourse) is used for semantically-void sentences used as discourse markers 
* [parataxis:hashtag](parataxis-hashtag) is used for hashtags that are not syntactically integrated into the sentence 
* [parataxis:insert](parataxis-insert) is used for parenthetical clauses that cannot be considered independent from the governing predicate (in PoSTWITA), and for inserted reporting or comment clauses such as *dicono* or *sai* (in KIParla)
* [parataxis:nsubj](parataxis-nsubj) is used for paratactic sentences with an implicit nsubj role with respect to the governing predicate 
* [parataxis:obj](parataxis-obj) is used for paratactic sentences with an implicit obj role with respect to the governing predicate

The following specializations are used in KIParla, a corpus of spoken Italian (see also parataxis:insert above):

* [parataxis:parenth](parataxis-parenth) is used for parenthetical clauses inserted in another clause
* [parataxis:restart](parataxis-restart) is used when the speaker abandons a construction and restarts it

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 794 words</summary>

*Shortdef: parataxis* · [Open original page](/languages/pt/dep/parataxis)

The parataxis relation (from Greek for "place side by side") is a
relation between a word (often the main predicate of a sentence) and
other elements, such as a sentential parenthetical or a clause after a
“:” or a “;”, placed side by side without any explicit coordination,
subordination, or argument relation with the head word. Parataxis is a
discourse-like equivalent of coordination, and so usually obeys an
iconic ordering. Hence it is normal for the first part of a sentence
to be the head and the second part to be the parataxis dependent,
regardless of the headedness properties of the language.  But things
do get more complicated, such as cases of parentheticals, which appear
medially.

```sdparse
A cama não era um leito de enferma, era um trono de rainha.
parataxis(trono, leito)
```

```sdparse
Folha -- O sr. acredita ter influenciado estes filmes ?
parataxis(Folha, acredita)
```

**An inventory of constructions to which parataxis has been applied**

**Side-by-side sentences ("run-on sentences")**

The relation parataxis is used for a pair of what could have been standalone sentences,
but which are being treated together as a single sentence. This may happen because sentence
segmentation of the sentence was done primarily following the presence of sentence-final punctuation,
and these clauses are joined by punctuation such as a colon or comma, or not delimited by punctuation
at all. In a spoken corpus, it may happen because what is labeled as a sentence is more
commonly an utterance turn. Even if the treebanker is doing the sentence division, it may
happen because there seems to be a clear discourse relation linking two clauses.
Sometimes there are more than two sentences joined in this way. In this case we make all the later sentences
dependents of the first one, to maximize similarity to the analysis used for conjunction.

```sdparse
Fácil subir nos palanques , defendendo que é necessário « mudar tudo o que está aí .
parataxis(Fácil, defendendo)
```

This relation may happen with units that are smaller than sentences:

```sdparse
Mundo dividido a CIA
amod(Mundo, dividido)
parataxis(mundo, CIA)
det(CIA, a)
```

**Treatment of reported speech**

For this reported speech example:

```sdparse
Encontramos um homem-gol de que sentíamos falta há muitos anos , disse Van Himst.
parataxis(Encontramos, disse)
```

There are paraphrases that convey essentially the same meaning but
with a different syntactic structure. When the reported speech is
embedded in a subordinate clause (with or without an overt
complementizer _que_, a not frequent construction in Portuguese, but
frequent in many languages, as English), the subordinate clause is
a [`ccomp`](https://universaldependencies.org/languages/pt/dep/ccomp) of the speech verb.

```sdparse
Van Himst disse que eles encontraram um homem-gol .
ccomp(disse, encontraram)
```

When the reported speech follows the speech verb and is separated by a
colon(:), the reported speech forms a main clause that attaches to the
preceding main clause with a [`parataxis`](https://universaldependencies.org/languages/pt/dep/parataxis) relation, hence with the
speech verb as its head.

```sdparse
Van Himst disse :  Eles encontraram um homem - gol .
parataxis(disse, encontraram)
```

However, when the speech verb occurs as a medial or final
parenthetical, the relation is reversed and the speech verb is treated
as a [`parataxis`](https://universaldependencies.org/languages/pt/dep/parataxis) of the reported speech.

```sdparse
Eles encontraram um homem - gol, disse Van Himst.
parataxis(encontraram, disse)
```

This analysis is not uncontroversial but follows many authorities,
such as Huddleston and Pullum (2002), _The Cambridge Grammar of the
English Language_ (see chapter 11, section 9).

An argument for this analysis is that in the cases analyzed as
embedding, the entire clause can be further embedded (_Eu estava
triste quando o Van Himst disse que eles encontraram um homem-gol._),
while this is not possible with medial or final placement of the
speech verb (_*Eu estava triste quando encontraram um homem-gol, disse
Van Hismt._ (note that this sentnece is not ungrammatical but has a
different meaning).

**News article bylines**

We have used the parataxis relation to connect the parts of a news
article byline.  There does not seem to be a better relation to use.

```sdparse
Lisboa ( Público ) :
parataxis(Lisboa, Público)
```

**Interjected clauses**

Single word or phrase interjections are analyzed as [`discourse`](https://universaldependencies.org/languages/pt/dep/discourse), but
when a whole clause is interjected, we use the relation parataxis.

```sdparse
Calafia tem ótimas batatas ( a gente morre por isto ! )
parataxis(tem, morre)
```

```sdparse
Só para confimar João conclui a reversa do dia três.
parataxis(confirmar, conclui)
```

In the second example, we treat the second half as the head of the
dependency because the first half feels like a whole clause
interjection, not like the main clause of the utterance.

**Tag questions**

We also use the parataxis relation for tag questions such as _isn't
it?_ or _haven't you?_.

```sdparse
Isso é para mim , não é ?
parataxis(mim, é)
```

</details>

</details>
