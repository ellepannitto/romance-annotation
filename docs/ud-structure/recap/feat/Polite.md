# `Polite` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/Polite.html)

## UD General Definition

**`Polite`** — *politeness* ([UD General ↗](https://universaldependencies.org/u/feat/Polite.html))

**Universal values:** `Elev`, `Form`, `Humb`, `Infm`

> Various languages have various means to express politeness or respect; some
> of the means are morphological. Three to four dimensions of politeness are
> distinguished in linguistic literature. The `Polite` feature currently covers
> (and mixes) two of them; a more elaborate system of feature values may be
> devised in future versions of UD if needed. The two axes covered are:
>
> * speaker-referent axis (meant to include the addressee when he happens to be the referent)
> * speaker-addressee axis (word forms depend on who is the addressee, although the addressee is not referred to)
>
> Changing pronouns and/or person and/or number of the verb forms when respectable
> persons are addressed in Indo-European languages belongs to the speaker-referent
> axis because the honorific pronouns are used to refer to the addressee.
>
> In Czech, formal second person has the same form for singular and plural, and
> is identical to informal second person plural. This involves both the pronoun
> and the finite verb but not a participle, which has no special formal form
> (that is, formal singular is identical to informal singular, not to informal plural).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a> <em>(3.4 Syntactic relations)</em></li></ul></div>

**Documented in 1/14 curated varieties**: [`es`](/languages/es/feat/Polite)

No dedicated `feat/Polite.md` page in: `ca`, `fr`, `gl`, `it`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | politeness | 224 | 0 | [`es/feat/Polite`](/languages/es/feat/Polite) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/Polite.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/Polite.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (1 language)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 217 words</summary>

*Shortdef: politeness* · [Open original page](/languages/es/feat/Polite)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Form">Form</a></td></tr>
</table>


**<a name="Form">`Form`</a>: formal register**

In Spanish, the pronouns _usted_ and _ustedes_ are used when addressing someone in a formal or respectful manner. This
is usually done when communicating with people of higher social status, older age, or in situations that require
a certain degree of formality (e.g., a business meeting, a formal event, or when speaking to a stranger).

**Examples**

* _¿Usted desea algo más?_ "Do you [formal] want anything else?"
* _Ustedes deben completar el trabajo._ "You [plural, formal] must complete the work."
* _¿Cómo está usted?_ "How are you [formal]?"

However, it's worth noting that the use of _usted_ and _ustedes_ can vary greatly across different Spanish-speaking
regions. In some dialects, _ustedes_ is used as the standard second person plural pronoun, replacing the more informal
_vosotros_. Also, while _usted_ and _ustedes_ are traditionally associated with formality and respect, their usage can
also be common in everyday conversation in certain regions, without necessarily implying a higher level of formality.

Therefore, in the UD Spanish treebanks, _usted_ and _ustedes_ are tagged with the feature `Polite=Form` to indicate
their typical association with formal register, but the interpretation of this feature in a specific context may depend
on regional usage and sociolinguistic factors.

</details>

</details>
