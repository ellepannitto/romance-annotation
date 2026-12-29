# `PRON` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/PRON.html)

## UD General Definition

**`PRON`** — *pronoun* ([UD General ↗](https://universaldependencies.org/u/pos/PRON.html))

> Pronouns are words that substitute for [nouns](NOUN) or noun phrases,
> whose meaning is recoverable from the linguistic or extralinguistic
> context.
>
> Pronouns under this definition function like nouns. Note that some
> languages traditionally extend the term _pronoun_ to words that
> substitute for [adjectives](ADJ). Such words are not tagged `PRON`
> under our universal scheme. They are tagged as [determiners](DET) in
> order to annotate the same thing the same way across languages.
>
> It is not always crystal clear where pronouns end and determiners start.
> Unlike in UD v1 it is no longer required that they are told apart solely on
> the base of the context. The words can be pre-classified in the dictionary
> as either `PRON` or `DET`, based on their _typical_ syntactic distribution
> (and morphology, when applicable).
> Language-specific documentation should list all pronouns (it is a closed class)
> and point out ambiguities, if any.
>
> See also [general principles on pronominal words](https://universaldependencies.org/u/../overview/morphology.html#pronominal-words)
> for more tips on how to define pronouns.
> In particular:

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/12-features?id=q03-clitic-features">03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)</a> <em>(3.2 Features)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a> <em>(2.2 Simple clauses)</em></li><li><a href="#/ud-structure/06-nominals?id=q08-possessives-det">08. Possessives (Poss=Yes, det:poss, det:predet, multiple det)</a> <em>(2.1 Nominals)</em></li></ul></div>

**Documented in 5/14 curated varieties**: [`es`](/languages/es/pos/PRON), [`fr`](/languages/fr/pos/PRON), [`it`](/languages/it/pos/PRON), [`pt`](/languages/pt/pos/PRON), [`fro`](/languages/fro/pos/PRON)

No dedicated `pos/PRON.md` page in: `ca`, `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | pronoun | 163 | 0 | [`es/pos/PRON`](/languages/es/pos/PRON) |
| **French** | `fr` | Tier 1 | pronoun | 55 | 0 | [`fr/pos/PRON`](/languages/fr/pos/PRON) |
| **Italian** | `it` | Tier 1 | pronoun | 211 | 0 | [`it/pos/PRON`](/languages/it/pos/PRON) |
| **Portuguese** | `pt` | Tier 1 | pronoun | 84 | 0 | [`pt/pos/PRON`](/languages/pt/pos/PRON) |
| **Old French** | `fro` | Tier 3 | pronoun | 61 | 0 | [`fro/pos/PRON`](/languages/fro/pos/PRON) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/PRON.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/PRON.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (5 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 157 words</summary>

*Shortdef: pronoun* · [Open original page](/languages/es/pos/PRON)

**Definition**

A pronoun is a word that functions as a substitute for a noun or noun phrase. Pronouns have reference to entities that are participants in an event or possessors of an attribute, without specifying them by name.

Spanish pronouns can be personal (e.g., _yo_, _tú_, _él_), reflexive (e.g., _me_, _te_, _se_), demonstrative
(e.g., _este_, _ese_, _aquel_), relative (e.g., _que_, _quien_, _cual_), interrogative/exclamatory (e.g., _quién_, _qué_, _cuál_),
indefinite (e.g., _alguien_, _algo_, _ninguno_), or possessive (e.g., _mío_, _tuyo_, _suyo_).

Pronouns in Spanish agree in gender, number, and sometimes case with the noun or noun phrase they replace or refer to.
Pronouns can also take on different forms based on their syntactic function, such as subject, object, or possessive.
Possessive pronouns always function as determiners and are denoted by the [`DET`](https://universaldependencies.org/es/pos/DET) tag. They agree in gender and number
with the noun they modify and receive the feature [`Poss`](https://universaldependencies.org/es/feat/Poss)`=Yes` to indicate their possessive nature.

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 48 words</summary>

*Shortdef: pronoun* · [Open original page](/languages/fr/pos/PRON)

**Definition**

Pronouns are words that substitute for nouns or noun phrases.
Their meaning is recoverable from the linguistic or extralinguistic context.

**Examples**
- personal pronouns: _je_, _tu_, _il_
- demonstrative pronouns: _ceux_
- reflexive pronouns: _me_, _se_
- interrogative/relative pronouns: _qui_, _que_

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 203 words</summary>

*Shortdef: pronoun* · [Open original page](/languages/it/pos/PRON)

**Definition**

Pronouns are words that substitute for [nouns](NOUN) or noun phrases,
whose meaning is recoverable from the linguistic or extralinguistic
context.

Specializations of pronouns correspond to different language specific PoS leading to different values for the [`PronType`](https://universaldependencies.org/it/feat/PronType) feature.

**Correspondance between language specific PoS and PronTypes**

- PC (clitic pronouns) &#8594; PronType=Clit
- PD (demonstrative pronouns) &#8594; PronType=Dem
- PE (personal pronouns) &#8594; PronType=Prs
- PI (indefinite pronouns) &#8594; PronType=Ind
- PP (possessive pronouns) &#8594; PronType=Prs|Poss=Yes
- PQ (interrogative pronouns) &#8594; PronType=Int
- PR (relative pronouns) &#8594; PronType=Rel 

Note: the PronType=Clit feature is specific for Italian.

**Examples**

- clitic pronouns: _ci, si, vi, la, lo, gli_, including reflexive pronouns
- demonstrative pronouns: _questo, codesto, coloro, medesimo, quello, ciò_ as in _<b>Questo</b> è strano_ "This is strange"
- personal pronouns: _io, tu, te, lui, lei, egli, esso, noi, loro_
- indefinite pronouns: _uno, altri, qualcuno, qualcosa, ciascuno_
- possessive pronouns: _mio, suo, loro_
- interrogative pronouns: _chi, che, cosa, quanto, quale_ as in _<b>Cosa</b> pensi?_ "What do you think?"
- relative pronouns: _che, cui, quale_ as in _Il film <b>che</b> ho visto._ "The movie that I have seen"
- totality pronouns: _tutti, tutto_
- negative pronouns: _nessuno, niente, nulla_

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 79 words</summary>

*Shortdef: pronoun* · [Open original page](/languages/pt/pos/PRON)

Pronouns are words that substitute for nouns or noun phrases, whose meaning is recoverable from the linguistic or extralinguistic context.

Lemmatization rules = ?


Examples

clitic pronouns: se, me, te, lhe (including reflexive pronouns)

demonstrative pronouns: isto, esse, aquilo

personal pronouns: eu, tu, ele, vocês

indefinite pronouns: um, outro, qualquer

possessive pronouns: meu, seu, dele

interrogative pronouns: que, quanto, qual

relative pronouns: que, cujo, qual

totality pronouns: todo, todas

negative pronouns: nenhum, ninguém

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 54 words</summary>

*Shortdef: pronoun* · [Open original page](/languages/fro/pos/PRON)

**Definition**

Pronouns are words that substitute for nouns or noun phrases. Their meaning is recoverable from the linguistic or extralinguistic context.

**Examples**
- personal pronouns: _il, aus ,vos_
- demonstrative pronouns: _ce, cist, cil, ceus_
- reflexive pronous: _me_, _se_
- interrogative/relative pronouns: _qui, ki, que, qu', laquele_

</details>

</details>
