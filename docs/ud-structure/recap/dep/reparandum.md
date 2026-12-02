# `reparandum` — Syntactic Relation Comparison

[← Back to Syntactic Relations Recap](/ud-structure/recap/dep) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/dep/reparandum.html)

## UD General Definition

**`reparandum`** — *overridden disfluency* ([UD General ↗](https://universaldependencies.org/u/dep/reparandum.html))

> We use `reparandum` to indicate disfluencies overridden in a speech
> repair. The disfluency is the dependent of the repair.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q16-foreign-and-typos">16. Foreign expressions, typos &amp; spoken disfluencies</a></li></ul></div>

**Documented in 3/14 curated varieties**: [`es`](/languages/es/dep/reparandum), [`fr`](/languages/fr/dep/reparandum), [`pt`](/languages/pt/dep/reparandum)

No dedicated `dep/reparandum.md` page in: `ca`, `gl`, `it`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | overridden disfluency | 208 | 5 | [`es/dep/reparandum`](/languages/es/dep/reparandum) |
| **French** | `fr` | Tier 1 | overridden disfluency | 73 | 1 | [`fr/dep/reparandum`](/languages/fr/dep/reparandum) |
| **Portuguese** | `pt` | Tier 1 | overridden disfluency | 53 | 1 | [`pt/dep/reparandum`](/languages/pt/dep/reparandum) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/dep/texts/reparandum.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/dep/texts/reparandum.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 199 words</summary>

*Shortdef: overridden disfluency* · [Open original page](/languages/es/dep/reparandum)

We use `reparandum` to indicate disfluencies overridden in a speech repair. The disfluency is the dependent of the
repair. Such cases, though, do not appear in the AnCora, GSD or PUD treebanks of written Spanish.

Incomplete words that are later corrected and pronounced in their entirety.

```sdparse
Tengo dos pe , perros en casa \n I have two d , dogs at home
reparandum(perros, pe)
```

```sdparse
¿ Y qué anim , qué más animales tenían ? \n And what anim , what more animals did they have ?
reparandum(animales, anim-4)
```

Word replacements or self-corrections during speech.

```sdparse
Pero de ternera no , con , de cerdo . \n But not veal , with , but pork .
reparandum(con, no)
```

```sdparse
Hay una fuente muy buena y él va , él iba a lavar allí . \n There is a very good fountain and he goes , he was going to wash there .
reparandum(iba, va)
```

Repetition of words or entire clauses.

```sdparse
Yo tenía , yo tenía una casa en la montaña . \n I had , I had a house in the mountains .
reparandum(tenía-5, tenía-2)
```

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 68 words</summary>

*Shortdef: overridden disfluency* · [Open original page](/languages/fr/dep/reparandum)

The `reparandum` relation is used to indicate disfluencies overridden in a speech repair.
The disfluency is the dependent of the repair.

Currently this construction is not annotated in the French treebank (but there are probably no attested uses).

```sdparse
Va à droi- à gauche . \n Go to the righ- to the left .
nmod(Va, gauche)
reparandum(gauche, droi-)
case(droi-, à-2)
```

</details>

<details open>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 48 words</summary>

*Shortdef: overridden disfluency* · [Open original page](/languages/pt/dep/reparandum)

We use `reparandum` to indicate disfluencies overridden in a speech
repair. The disfluency is the dependent of the repair.

```sdparse
Vá para a direi- para a esquerda .
nmod(Vá, esquerda)
reparandum(esquerda, direi-)
case(direi-, para-2)
det(direi-, a-3)
case(esquerda, para-5)
det(esquerda, a-6)
```

</details>

</details>
