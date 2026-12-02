# 1.4. Enhanced dependencies

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Basic principles · [UD General Guideline ↗](https://universaldependencies.org/u/overview/enhanced-syntax.html)

## 1. UD General Reference

> Enhanced UD (`DEPS` column) adds explicit graphs for propagated conjuncts, shared subjects in `xcomp` control/raising, case-marked oblique labels (`obl:a`, `nmod:de`), relative pronoun coreference (`ref`), and empty ellipsis nodes (`i.1`).

Official UD page: [https://universaldependencies.org/u/overview/enhanced-syntax.html](https://universaldependencies.org/u/overview/enhanced-syntax.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 1/14 curated varieties** · Silent in: `ca`, `es`, `fr`, `gl`, `it`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| - **Catalan** | `ca` | Tier 1 | — | — | — | 0 | [Docs](/languages/ca/) |
| - **Spanish** | `es` | Tier 1 | — | — | — | 0 | [Docs](/languages/es/) |
| - **French** | `fr` | Tier 1 | — | — | — | 0 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| - **Italian** | `it` | Tier 1 | — | — | — | 0 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | — | — | [3 `dep/`](/languages/pt/dep/) | 1,531 | [Docs](/languages/pt/) |
| - **Romanian** | `ro` | Tier 1 | — | — | — | 0 | [Docs](/languages/ro/) |
| - **Ligurian** | `lij` | Tier 2 | — | — | — | 0 | [Docs](/languages/lij/) |
| - **Occitan** | `oc` | Tier 2 | — | — | — | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| - **Sicilian** | `scn` | Tier 2 | — | — | — | 0 | [Docs](/languages/scn/) |
| - **Old French** | `fro` | Tier 3 | — | — | — | 0 | [Docs](/languages/fro/) |
| - **Middle French** | `frm` | Tier 3 | — | — | — | 0 | [Docs](/languages/frm/) |
| - **Old Occitan** | `pro` | Tier 3 | — | — | — | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/04-enhanced-dependencies.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/04-enhanced-dependencies.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (1 language)</summary>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 1,425 words</summary>

**Source: `dep/cop.md`** ([open full Portuguese docs](/languages/pt/))

A copula is the relation between the complement of a copular verb and
the copular verb *to be* (only). In Portuguese, `cop` covers verb 'ser' and 'estar'. We normally take a copula as a dependent of its
complement (_predicativo do sujeito_) .

```sdparse
Nigéria é campeã
nsubj(campeã, Nigéria)
cop(campeã, é)
```

```sdparse
As 15 pessoas são membros da Peta
nsubj(membros, pessoas)
cop(membros, são)
```

The copula *ser/estar* is not treated as the head of a clause, but rather the dependent of a lexical predicate, as exemplified above.

Such an analysis is motivated by the fact that many languages
often or always lack an overt copula in such constructions, as in Russian and Greek.

In informal Portuguese or specific textual genres (as news headlines and conversation), this may also arise.

```sdparse
E-mail grátis se você tem wifi
nsubj(grátis, E-mail)
```

This analysis is adopted also when the predicate is a prepositional phrase, in which case the nominal part of the prepositional phrase is the head of the clause.

```sdparse
Susan está em forma
nsubj(forma, Susan)
cop(forma, é)
case(forma, em)
```

If the copula is accompanied by other verbal auxiliaries for tense, aspect, etc., then they are also given a flat structure, and taken as dependents of the lexical predicate:

```sdparse
a nossa opção estratégica tem sido a mais correcta
nsubj(correta, opção)
cop(correta, sido)
aux(correta, tem)
```

The motivation for this choice is that this structure is parallel to the flat structure which we give to auxiliary verbs accompanying verbs.
In particular, in languages such as English and Portuguese, it is often very difficult to decide whether to regard a participle as a verb or an adjective.
Perhaps the following sentence is such a case:

```sdparse
os aparelhos estão a ser equipados com um sistema de iluminação
nsubj(equipados, aparelhos)
cop(equipados, estão)
aux(equipados, ser)
```

While a part of speech has to be decided in such cases, it would be unfortunate if the choice of part of speech also changed the dependency structure.

Finally, `ccomp` is used with copulas. Only in this case, the structure is different, and we take the form of *be* as a head:

```sdparse
O importante é manter a calma.
ccomp(é, manter)
nsubj(é, importante)
```

```sdparse
O problema é que ele nunca tentou.
ccomp(é, tentou)
nsubj(é, problema)
```

If we took the main verb as the head, it would have two subjects, which would be unworkable. Examples like the above *could* be analyzed reversed with the initial noun phrase as the predicate, but in addition to this seeming undesirable, it would fail to be a solution if there were a clause on both sides of *be*, such as in: _Não tentar resolver um problema é reconhecer a derrota_.

Note that it is possible to have `cop` constructions without subject.

```sdparse
É muito engraçado .
cop(engraçado, é)
advmod(engraçado, muito)
punct(engraçado, .)
```
**Source: `dep/orphan.md`** ([open full Portuguese docs](/languages/pt/))

The `orphan` relation is used to provide a satisfactory treatment of
ellipsis (in the case of gapping and stripping, where a predicational
or verbal head gets elided).
To develop motivation, consider first a sentence without ellipsis:

```sdparse
Maria foi para Paris e Miriam foi para Praga
nsubj(foi-2, Maria-1)
root(root-0, foi-2)
nmod(foi-2, Paris-4)
case(Paris-4, para-3)
cc(foi-7, e-5)
nsubj(foi-7, Miriam-6)
conj(foi-2, foi-7)
case(Praga-9, para-8)
nmod(foi-7, Praga-9)
```

The question is then how to treat the sentence "Maria foi para Paris e
Miriam para Praga"

```sdparse
Maria foi para Paris e Miriam para Praga
nsubj(foi-2, Maria-1)
root(root-0, foi-2)
nmod(foi-2, Paris-4)
case(Paris-4, para-3)
case(Praga-8, para-7)
```

One option would be to pretend that there is an empty verb and to have
the final elements be dependents of it: *Maria foi para Paris e Miriam
∅ para Praga*. This analysis has some appeal but also has some
problems and at any rate stops the basic dependency graph from being
simply a tree of dependencies over the words of a sentence. A second
option is to simply promote the final elements and to have them as
dependents of the main verb of the sentence (*foi-2*) or of
*root-0*. But then (in general) one loses the ability to successfully
reconstruct the correct predicate-argument structure of the sentence
from the basic dependency representation.

In UD v2, the enhanced dependency representation uses empty nodes to
represent the elided predicates. In the basic representation, one
orphaned dependent is promoted as the head and it attaches to the
parent of the elided predicate, using its relation. The other orphans
are attached to the promoted orphan via the `orphan` relation. So, for this example, we have:

```sdparse
Maria foi para Paris e Miriam para Praga
nsubj(foi-2, Maria-1)
root(root-0, foi-2)
nmod(foi-2, Paris-4)
case(Paris-4, para-3)
conj(Maria-1, Miriam-6)
cc(Miriam-6, e-5)
orphan(Miriam-6, Praga-8)
case(Praga-8, para-7)
```

In VP-ellipsis, we keep the auxiliary as the head, as shown below:

```sdparse
João vai ganhar ouro e Maria vai também
nsubj(ganhar-3, João-1)
aux(ganhar-3, vai-2)
obj(ganhar-3, ouro-4)
conj(ganhar-3, vai-7)
cc(vai-7, e-5)
nsubj(vai-7, Maria-6)
advmod(vai-7, também-8)
```
**Source: `dep/xcomp.md`** ([open full Portuguese docs](/languages/pt/))

An open clausal complement (`xcomp`) of a verb or an adjective is a
predicative or clausal complement without its own subject. The
reference of the subject is necessarily determined by an argument
external to the xcomp (normally by the object of the next higher
clause, if there is one, or else by the subject of the next higher
clause). This is often referred to as *obligatory control*.
These clauses tend to be non-finite in many languages,
but they can be finite as well. The name `xcomp` is
borrowed from Lexical-Functional Grammar.

```sdparse
Dois árbitros resolveram contar todos os podres.
xcomp(resolveram, contar)
```

```sdparse
Os três continentes mais obstinados em cortar o reinado de Havelange.
xcomp(obstinados, cortar)
```

```sdparse
Volpi foi dos mais influentes pintores do país.
xcomp(foi, pintores)
```

```sdparse
Disse que não conseguia vislumbrar artifícios fraudulentos.
xcomp(conseguia, vislumbrar)
ccomp(Disse, conseguia)
```

```sdparse
Mas me considero um piloto rápido.
xcomp(considero, piloto)
```

```sdparse
Nós esperamos que eles mudem de idéia.
xcomp(esperamos, mudem)
```

Note that the above condition “without its own subject” does not mean
that a clause is an `xcomp` just because its subject is not _overt._
The subject must be necessarily inherited from a fixed position in the
higher clause. That is, there should be no available interpretation
where the subject of the lower clause may be distinct from the
specified role of the upper clause. In cases where the missing subject
may or must be distinct from a fixed role in the higher clause,
`ccomp` should be used instead, as below.  This includes cases of
arbitrary subjects and anaphoric control.

```sdparse
O chefe disse para começar a cavar.
ccomp(disse, começar)
```

Pro-drop languages, as Portuguese, have clauses where the subject is
not present as a separate word, yet it is inherently present (and
often deducible from the form of the verb) and it does not depend on
arguments from a higher clause.

```sdparse
O tomate foi projetado para manter o sabor
advcl(projetado, manter)
```

```sdparse
Os empresários abriram mão de posições históricas , eventualmente visando sua proteção , para construir e defender idéias
nsubj(abriram, empresários)
advcl(abriram, visando)
advcl(abriram, construir)
conj(construir, defender)
```

****
Secondary Predicates

The `xcomp` relation is also used in constructions that are known as
_secondary predicates_ or _predicatives_.  Examples:

- _Ela declarou o bolo lindo._
- _Ela declarou o bolo um sucesso._

We could paraphrase the sentence using a subordinate clause: _Ela
declarou que o bolo estava lindo._ There are two predicates mixed in
one clause: 1. ela declarou algo, and 2. o bolo estava lindo (segundo
ela).  The secondary predicate will be attached to the main predicate
as an `xcomp`:

```sdparse
Ela declarou o bolo lindo .
nsubj(declarou, Ela)
obj(declarou, bolo)
xcomp(declarou, lindo)
nsubj(lindo, bolo)
```

In the enhanced representation, there is an additional subject link
showing the secondary predication (_bolo_ is the subject of _lindo_.

Remember that `xcomp` is used for core arguments of clausal predicates
so it will not be used for other instances of secondary predication.
For instance, in _Ela entrou na sala triste_ we also have a double
predication (ela entrou na sala; ela estava triste).  But _triste_ is
not a core argument of _entrar:_ leaving it out will neither affect
grammaticality nor significantly alter the meaning of the verb.  On
the other hand, leaving out _lindo_ in _ela declarou o bolo lindo_
will either render the sentence ungrammatical or lead to a different
interpretation of _declarou._

The result is that in _Ela entrou na sala triste,_ _triste_ will
depend on _Ela_ and the relation will be [`acl`](https://universaldependencies.org/languages/pt/dep/acl) instead of `xcomp`.
**Dedicated `dep/` pages (3)**: [`cop`](/languages/pt/dep/cop), [`orphan`](/languages/pt/dep/orphan), [`xcomp`](/languages/pt/dep/xcomp)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/04-enhanced-dependencies.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/04-enhanced-dependencies.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

<div class="ud-stats-wrap">
<table class="ud-stats-table ud-matrix-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Item</th>
<th class="col-notes">Notes</th>
<th class="lang-ud lang-sep">UD General</th>
<th class="lang-ca lang-sep">Catalan (<code>ca</code>)</th>
<th class="lang-es">Spanish (<code>es</code>)</th>
<th class="lang-fr">French (<code>fr</code>)</th>
<th class="lang-gl">Galician (<code>gl</code>)</th>
<th class="lang-it">Italian (<code>it</code>)</th>
<th class="lang-pt">Portuguese (<code>pt</code>)</th>
<th class="lang-ro">Romanian (<code>ro</code>)</th>
<th class="lang-lij">Ligurian (<code>lij</code>)</th>
<th class="lang-oc">Occitan (<code>oc</code>)</th>
<th class="lang-sc">Sardinian (<code>sc</code>)</th>
<th class="lang-scn">Sicilian (<code>scn</code>)</th>
<th class="lang-fro">Old French (<code>fro</code>)</th>
<th class="lang-frm">Middle French (<code>frm</code>)</th>
<th class="lang-pro">Old Occitan (<code>pro</code>)</th>
</tr>
</thead>
<tbody>
<tr>
<td class="col-feat">Enhanced UD documented in <code>romance-docs/</code></td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Full spec in <code>u/overview/enhanced-syntax.html</code></td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es">Undocumented</td>
<td class="lang-fr">Undocumented</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Undocumented</td>
<td class="lang-pt">Incidental mentions in <code>cop</code>, <code>orphan</code>, <code>xcomp</code></td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Enhanced UD actually present in v2.19 treebanks</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Optional <code>DEPS</code> column</td>
<td class="lang-ca lang-sep">100% (<code>ca-AnCora</code>)</td>
<td class="lang-es">100% in <code>es-AnCora</code> (0% in GSD/PUD/COSER)</td>
<td class="lang-fr">0% in v2.19 treebanks</td>
<td class="lang-gl">0% in v2.19 treebanks</td>
<td class="lang-it">100% in <code>it-ISDT</code> &amp; <code>it-Old</code> (0% in other 9)</td>
<td class="lang-pt">100% in <code>pt-Porttinari</code> (0% in other 9)</td>
<td class="lang-ro">0% in v2.19 treebanks</td>
<td class="lang-lij">0% in v2.19 treebanks</td>
<td class="lang-oc">0% in v2.19 treebanks</td>
<td class="lang-sc">0% in v2.19 treebanks</td>
<td class="lang-scn">0% in v2.19 treebanks</td>
<td class="lang-fro">0% in v2.19 treebanks</td>
<td class="lang-frm">0% in v2.19 treebanks</td>
<td class="lang-pro">0% in v2.19 treebanks</td>
</tr>
</tbody>
</table>
</div>
