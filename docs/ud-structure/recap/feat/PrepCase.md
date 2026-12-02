# `PrepCase` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/PrepCase.html)

## UD General Definition

**`PrepCase`** — *case form sensitive to prepositions* ([UD General ↗](https://universaldependencies.org/u/feat/PrepCase.html))

> Personal pronouns in some languages
> have different forms depending on whether they are objects of
> prepositions or not. For instance, Czech <I>on</I>
> (he) without prepositions has the forms <I>jemu</I>/DAT, <I>jeho</I>/ACC,
> <I>jím</I>/INS, while with a preposition it is <I>němu</I>/DAT,
> <I>něho</I>/ACC, <I>ním</I>/INS. Similarly, Portuguese pronouns in
> prepositional oblique case take forms different from oblique pronouns
> serving as direct objects of verbs: <I>eu</I>/NOM (I), <I>me</I>/ACC
> (give me that), <I>mim</I>/PREP-ACC (come to me).
>
> Default empty value means that the word form is neutral w.r.t.
> prepositions.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q03-clitic-features">03. Clitic pronoun feature encoding (Clitic / Strength / PrepCase)</a></li></ul></div>

**Documented in 1/14 curated varieties**: [`es`](/languages/es/feat/PrepCase)

No dedicated `feat/PrepCase.md` page in: `ca`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | prepositional case | 202 | 0 | [`es/feat/PrepCase`](/languages/es/feat/PrepCase) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/PrepCase.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/PrepCase.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 194 words</summary>

*Shortdef: prepositional case* · [Open original page](/languages/es/feat/PrepCase)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Npr">Npr</a></td>
  <td><a href="#Pre">Pre</a></td>
</tr>
</table>

Personal pronouns in Spanish have different forms depending on whether they are objects of prepositions or not. For
instance, Spanish _yo_ "I" without prepositions has the form _me_ in accusative and dative cases, while with a
preposition it is _mí_.

Default empty value means that the word form is neutral with respect to prepositions.


**<a name="Npr">`Npr`</a>: non-prepositional case**

This word form must not be used after a preposition.

**Examples:**

* _Yo voy a la escuela._ "I go to school."
* _Ellos comen pizza._ "They eat pizza."


**<a name="Pre">`Pre`</a>: prepositional case**

This word form must be used after a preposition. In Spanish, only the pronouns _mí_, _ti_, and _sí_ receive this
feature in the UD treebanks.

**Examples:**

* _A mí me gusta el chocolate._ "I like chocolate." (lit. "To me, me pleases the chocolate.")
* _Juan dio el regalo a ti._ "Juan gave the gift to you."
* _Ella compró un regalo para sí misma._ "She bought a gift for herself."

In these examples, _mí_, _ti_, and _sí_ are pronoun forms used after a preposition.

</details>

</details>
