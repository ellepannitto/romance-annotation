# 3.4. Syntactic relations

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Documentation of tags, features and relations · [UD General Guideline ↗](https://universaldependencies.org/u/dep/index.html)
> **Specific pages comparison:** [Page-by-Page Relations & Subtypes Recap (108 pages) →](/ud-structure/recap/dep)


<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section:<ul><li><a href="#/ud-structure/14-syntactic-relations?id=q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a> <em>(embedded below in §5)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q02-iobj-vs-obl-arg">02. Indirect objects: iobj vs. obl:arg &amp; nominal iobj</a> <em>(in 2.2 Simple clauses)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q04-aux-and-modals">04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) &amp; stale auxpass</a> <em>(in 2.2 Simple clauses)</em></li><li><a href="#/ud-structure/07-simple-clauses?id=q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a> <em>(in 2.2 Simple clauses)</em></li><li><a href="#/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a> <em>(embedded below in §5)</em></li></ul></div>


## 1. UD General Reference

> UD defines **37 universal dependency relations** (`u/dep/index.html`) plus colon-delimited language-specific subtypes (`rel:subtype`), which should be documented in `dep/*.md` and tabulated in `dep-index.md` / `Relations Overview`.

Official UD page: [https://universaldependencies.org/u/dep/index.html](https://universaldependencies.org/u/dep/index.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 13/14 curated varieties** · Silent in: `gl`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| ✓ **Catalan** | `ca` | Tier 1 | `Syntax › Relations Overview` | — | — | 50 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | `Syntax › Relations Overview` | — | [27 `dep/`](/languages/es/dep/) | 88 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | `Syntax › Relations Overview` | — | [65 `dep/`](/languages/fr/dep/) | 407 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | — | — | [72 `dep/`](/languages/it/dep/) | 0 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | — | — | [44 `dep/`](/languages/pt/dep/) | 0 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | `Relations Overview` | — | [33 `dep/`](/languages/ro/dep/) | 128 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | `Syntax › Relations Overview` | — | [17 `dep/`](/languages/lij/dep/) | 18 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | — | — | [3 `dep/`](/languages/oc/dep/) | 0 | [Docs](/languages/oc/) |
| ✓ **Sardinian** | `sc` | Tier 2 | `Syntax › Relation Subtypes` | — | — | 37 | [Docs](/languages/sc/) |
| ✓ **Sicilian** | `scn` | Tier 2 | — | — | [5 `dep/`](/languages/scn/dep/) | 0 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | — | — | [34 `dep/`](/languages/fro/dep/) | 0 | [Docs](/languages/fro/) |
| ✓ **Middle French** | `frm` | Tier 3 | — | — | [4 `dep/`](/languages/frm/dep/) | 0 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | — | — | [3 `dep/`](/languages/pro/dep/) | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/14-syntactic-relations.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/14-syntactic-relations.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (13 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 59 words</summary>

**Source: `index.md` — Relations Overview** ([open full Catalan docs](/languages/ca/))

* The following relation subtypes are used in Catalan:
  * [`acl:relcl`](https://universaldependencies.org/u/dep/acl.html) for relative clauses
  * [`nsubj:pass`](https://universaldependencies.org/u/dep/nsubj.html) for nominal subjects of passive verbs
  * [`csubj:pass`](https://universaldependencies.org/u/dep/csubj.html) for clausal subjects of passive verbs
  * [`aux:pass`](https://universaldependencies.org/u/dep/aux.html) for passive auxiliaries
* The following relation types are not used in Catalan at all:
  [`clf`](https://universaldependencies.org/u/dep/clf.html), [`dislocated`](https://universaldependencies.org/u/dep/dislocated.html), [`iobj`](https://universaldependencies.org/u/dep/iobj.html)

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 128 words</summary>

**Source: `index.md` — Relations Overview** ([open full Spanish docs](/languages/es/))

* The following relation subtypes are used in Spanish:
  * [`acl:relcl`](https://universaldependencies.org/es/dep/acl) for relative clauses
  * [`nsubj:pass`](https://universaldependencies.org/es/dep/nsubj-pass) for nominal subjects of passive verbs
  * [`csubj:pass`](https://universaldependencies.org/es/dep/csubj-pass) for clausal subjects of passive verbs
  * [`aux:pass`](https://universaldependencies.org/es/dep/aux-pass) for passive auxiliaries
  * [`expl:pv`](https://universaldependencies.org/u/dep/expl.html) for obligatory reflexive pronouns attached to pronominal (inherently reflexive) verbs
  * [`expl:pass`](https://universaldependencies.org/u/dep/expl.html) for reflexive pronouns in reflexive passive constructions
  * [`obl:arg`](https://universaldependencies.org/u/dep/obl.html) for oblique arguments, in particular recipients/beneficiaries coded as dative pronouns or phrases with the preposition _a_
* The following relation types are not used in Spanish at all:
  [`clf`](https://universaldependencies.org/u/dep/clf.html), [`iobj`](https://universaldependencies.org/es/dep/iobj)

**Dedicated `dep/` pages (27)**: [`acl`](/languages/es/dep/acl), [`advcl`](/languages/es/dep/advcl), [`advmod`](/languages/es/dep/advmod), [`amod`](/languages/es/dep/amod), [`aux:pass`](/languages/es/dep/aux-pass), [`aux`](/languages/es/dep/aux_), [`cc`](/languages/es/dep/cc), [`ccomp`](/languages/es/dep/ccomp), [`conj`](/languages/es/dep/conj), [`cop`](/languages/es/dep/cop), [`csubj:pass`](/languages/es/dep/csubj-pass), [`csubj`](/languages/es/dep/csubj), [`det`](/languages/es/dep/det), [`discourse:filler`](/languages/es/dep/discourse-filler), [`dislocated`](/languages/es/dep/dislocated), [`iobj`](/languages/es/dep/iobj), [`mark`](/languages/es/dep/mark), [`nsubj:pass`](/languages/es/dep/nsubj-pass), [`nsubj`](/languages/es/dep/nsubj), [`nummod`](/languages/es/dep/nummod), [`obj`](/languages/es/dep/obj), [`parataxis`](/languages/es/dep/parataxis), [`punct`](/languages/es/dep/punct), [`reparandum`](/languages/es/dep/reparandum), [`root`](/languages/es/dep/root), [`vocative`](/languages/es/dep/vocative), [`xcomp`](/languages/es/dep/xcomp)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 485 words</summary>

**Source: `index.md` — Relations Overview** ([open full French docs](/languages/fr/))

The following relation subtypes are used in French:

| Corpus | FQB | GSD | ParisStories | ParTUT | PUD | Rhapsodie | Sequoia |
|---|---|---|---|---|---|---|---|
| acl:relcl | 77 | 3240 | 310 | 301 | 227 | 507 | 520 |
| advcl:cleft | 17 | 212 | 40 |  |  | 78 | 20 |
| aux:caus | 3 | 250 | 16 | 13 | 9 | 27 | 34 |
| aux:pass | 247 | 3401 | 105 | 241 | 226 | 134 | 759 |
| aux:tense | 503 | 3837 | 1012 |  | 568 | 492 | 948 |
| csubj:pass |  | 26 |  | 1 | 2 | 1 | 4 |
| dep:comp |  | 15 | 27 |  |  | 40 | 5 |
| expl:comp | 176 | 211 | 298 |  | 28 | 293 | 44 |
| expl:pass |  | 687 | 23 |  |  | 33 | 57 |
| expl:pv |  | 1017 | 49 |  | 2 |  | 242 |
| expl:subj | 333 | 931 | 314 |  | 83 | 425 | 237 |
| flat:foreign | 131 | 1075 |  | 3 | 113 | 6 | 136 |
| flat:name | 581 | 7005 | 31 | 61 | 252 | 161 | 807 |
| iobj:agent |  | 24 | 1 | 1 |  |  | 1 |
| nmod:appos |  |  | 4 |  |  | 121 |  |
| nsubj:caus | 1 | 132 | 4 | 4 | 4 | 14 | 16 |
| nsubj:outer |  | 23 | 23 |  |  | 14 | 3 |
| nsubj:pass | 240 | 3666 | 41 | 224 | 200 | 123 | 620 |
| obj:agent |  | 111 | 3 | 9 | 4 |  | 12 |
| obj:lvc |  | 554 | 84 |  |  | 68 | 2 |
| obl:agent | 30 | 1554 | 2 | 69 | 1 | 3 | 281 |
| obl:arg | 570 | 8670 | 508 |  | 80 | 812 | 1608 |
| obl:mod | 611 | 15927 | 1057 |  | 81 | 1118 | 2392 |
| parataxis:insert |  | 183 |  |  |  | 15 | 126 |
| parataxis:parenth |  |  | 27 |  |  | 39 |  |

**Dedicated `dep/` pages (65)**: [`acl:relcl`](/languages/fr/dep/acl-relcl), [`acl`](/languages/fr/dep/acl), [`advcl:cleft`](/languages/fr/dep/advcl-cleft), [`advcl`](/languages/fr/dep/advcl), [`advmod`](/languages/fr/dep/advmod), [`amod`](/languages/fr/dep/amod), [`appos`](/languages/fr/dep/appos), [`aux:caus`](/languages/fr/dep/aux-caus), [`aux:pass`](/languages/fr/dep/aux-pass), [`aux:tense`](/languages/fr/dep/aux-tense), [`aux`](/languages/fr/dep/aux_), [`case`](/languages/fr/dep/case), [`cc`](/languages/fr/dep/cc), [`ccomp`](/languages/fr/dep/ccomp), [`compound`](/languages/fr/dep/compound), [`conj:reform`](/languages/fr/dep/conj-reform), [`conj`](/languages/fr/dep/conj), [`cop`](/languages/fr/dep/cop), [`csubj:pass`](/languages/fr/dep/csubj-pass), [`csubj`](/languages/fr/dep/csubj), [`dep:comp`](/languages/fr/dep/dep-comp), [`dep`](/languages/fr/dep/dep), [`det`](/languages/fr/dep/det), [`discourse:filler`](/languages/fr/dep/discourse-filler), [`discourse:tag`](/languages/fr/dep/discourse-tag), [`discourse`](/languages/fr/dep/discourse), [`dislocated:mod`](/languages/fr/dep/dislocated-mod), [`dislocated:obj`](/languages/fr/dep/dislocated-obj), [`dislocated:obl`](/languages/fr/dep/dislocated-obl), [`dislocated:subj`](/languages/fr/dep/dislocated-subj), [`dislocated`](/languages/fr/dep/dislocated), [`expl:comp`](/languages/fr/dep/expl-comp), [`expl:pass`](/languages/fr/dep/expl-pass), [`expl:subj`](/languages/fr/dep/expl-subj), [`expl`](/languages/fr/dep/expl), [`fixed`](/languages/fr/dep/fixed), [`flat:foreign`](/languages/fr/dep/flat-foreign), [`flat:name`](/languages/fr/dep/flat-name), [`flat`](/languages/fr/dep/flat), [`goeswith`](/languages/fr/dep/goeswith), [`iobj:agent`](/languages/fr/dep/iobj-agent), [`iobj`](/languages/fr/dep/iobj), [`mark`](/languages/fr/dep/mark), [`nmod:appos`](/languages/fr/dep/nmod-appos), [`nmod`](/languages/fr/dep/nmod), [`nsubj:caus`](/languages/fr/dep/nsubj-caus), [`nsubj:pass`](/languages/fr/dep/nsubj-pass), [`nsubj`](/languages/fr/dep/nsubj), [`nummod`](/languages/fr/dep/nummod), [`obj:agent`](/languages/fr/dep/obj-agent), [`obj:lvc`](/languages/fr/dep/obj-lvc), [`obj`](/languages/fr/dep/obj), [`obl:agent`](/languages/fr/dep/obl-agent), [`obl:arg`](/languages/fr/dep/obl-arg), [`obl:mod`](/languages/fr/dep/obl-mod), [`obl`](/languages/fr/dep/obl), [`orphan`](/languages/fr/dep/orphan), [`parataxis:insert`](/languages/fr/dep/parataxis-insert), [`parataxis:parenth`](/languages/fr/dep/parataxis-parenth), [`parataxis`](/languages/fr/dep/parataxis), [`punct`](/languages/fr/dep/punct), [`reparandum`](/languages/fr/dep/reparandum), [`root`](/languages/fr/dep/root), [`vocative`](/languages/fr/dep/vocative), [`xcomp`](/languages/fr/dep/xcomp)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 76 words</summary>

**Dedicated `dep/` pages (72)**: [`acl:relcl`](/languages/it/dep/acl-relcl), [`acl`](/languages/it/dep/acl), [`advcl:cmp`](/languages/it/dep/advcl-cmp), [`advcl:pred`](/languages/it/dep/advcl-pred), [`advcl:relcl`](/languages/it/dep/advcl-relcl), [`advcl`](/languages/it/dep/advcl), [`advmod:neg`](/languages/it/dep/advmod-neg), [`advmod:tmod`](/languages/it/dep/advmod-tmod), [`advmod`](/languages/it/dep/advmod), [`amod`](/languages/it/dep/amod), [`appos`](/languages/it/dep/appos), [`aux:pass`](/languages/it/dep/aux-pass), [`aux`](/languages/it/dep/aux_), [`case`](/languages/it/dep/case), [`cc`](/languages/it/dep/cc), [`ccomp:relcl`](/languages/it/dep/ccomp-relcl), [`ccomp:reported`](/languages/it/dep/ccomp-reported), [`ccomp`](/languages/it/dep/ccomp), [`compound`](/languages/it/dep/compound), [`conj:reform`](/languages/it/dep/conj-reform), [`conj`](/languages/it/dep/conj), [`cop`](/languages/it/dep/cop), [`csubj:pass`](/languages/it/dep/csubj-pass), [`csubj:relcl`](/languages/it/dep/csubj-relcl), [`csubj`](/languages/it/dep/csubj), [`dep`](/languages/it/dep/dep), [`det:poss`](/languages/it/dep/det-poss), [`det:predet`](/languages/it/dep/det-predet), [`det`](/languages/it/dep/det), [`discourse:emo`](/languages/it/dep/discourse-emo), [`discourse:filler`](/languages/it/dep/discourse-filler), [`discourse:tag`](/languages/it/dep/discourse-tag), [`discourse`](/languages/it/dep/discourse), [`dislocated`](/languages/it/dep/dislocated), [`expl:impers`](/languages/it/dep/expl-impers), [`expl:pass`](/languages/it/dep/expl-pass), [`expl:poss`](/languages/it/dep/expl-poss), [`expl`](/languages/it/dep/expl), [`fixed`](/languages/it/dep/fixed), [`flat:foreign`](/languages/it/dep/flat-foreign), [`flat:name`](/languages/it/dep/flat-name), [`flat:redup`](/languages/it/dep/flat-redup), [`flat`](/languages/it/dep/flat), [`goeswith`](/languages/it/dep/goeswith), [`iobj`](/languages/it/dep/iobj), [`list`](/languages/it/dep/list), [`mark`](/languages/it/dep/mark), [`nmod:lmod`](/languages/it/dep/nmod-lmod), [`nmod`](/languages/it/dep/nmod), [`nsubj:outer`](/languages/it/dep/nsubj-outer), [`nsubj:pass`](/languages/it/dep/nsubj-pass), [`nsubj`](/languages/it/dep/nsubj), [`nummod`](/languages/it/dep/nummod), [`obj`](/languages/it/dep/obj), [`obl:agent`](/languages/it/dep/obl-agent), [`obl:tmod`](/languages/it/dep/obl-tmod), [`obl`](/languages/it/dep/obl), [`orphan`](/languages/it/dep/orphan), [`parataxis:appos`](/languages/it/dep/parataxis-appos), [`parataxis:discourse`](/languages/it/dep/parataxis-discourse), [`parataxis:hashtag`](/languages/it/dep/parataxis-hashtag), [`parataxis:insert`](/languages/it/dep/parataxis-insert), [`parataxis:nsubj`](/languages/it/dep/parataxis-nsubj), [`parataxis:obj`](/languages/it/dep/parataxis-obj), [`parataxis:parenth`](/languages/it/dep/parataxis-parenth), [`parataxis:restart`](/languages/it/dep/parataxis-restart), [`parataxis`](/languages/it/dep/parataxis), [`punct`](/languages/it/dep/punct), [`root`](/languages/it/dep/root), [`vocative:mention`](/languages/it/dep/vocative-mention), [`vocative`](/languages/it/dep/vocative), [`xcomp`](/languages/it/dep/xcomp)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 48 words</summary>

**Dedicated `dep/` pages (44)**: [`acl:inf`](/languages/pt/dep/acl-inf), [`acl:relcl`](/languages/pt/dep/acl-relcl), [`acl`](/languages/pt/dep/acl), [`advcl`](/languages/pt/dep/advcl), [`advmod`](/languages/pt/dep/advmod), [`amod`](/languages/pt/dep/amod), [`appos`](/languages/pt/dep/appos), [`aux:pass`](/languages/pt/dep/aux-pass), [`aux`](/languages/pt/dep/aux_), [`case`](/languages/pt/dep/case), [`cc`](/languages/pt/dep/cc), [`ccomp:speech`](/languages/pt/dep/ccomp-speech), [`ccomp`](/languages/pt/dep/ccomp), [`compound`](/languages/pt/dep/compound), [`conj`](/languages/pt/dep/conj), [`cop`](/languages/pt/dep/cop), [`csubj:pass`](/languages/pt/dep/csubj-pass), [`csubj`](/languages/pt/dep/csubj), [`dep`](/languages/pt/dep/dep), [`det`](/languages/pt/dep/det), [`discourse`](/languages/pt/dep/discourse), [`dislocated`](/languages/pt/dep/dislocated), [`expl:pass`](/languages/pt/dep/expl-pass), [`expl`](/languages/pt/dep/expl), [`fixed`](/languages/pt/dep/fixed), [`flat`](/languages/pt/dep/flat), [`goeswith`](/languages/pt/dep/goeswith), [`iobj`](/languages/pt/dep/iobj), [`list`](/languages/pt/dep/list), [`mark`](/languages/pt/dep/mark), [`nmod:spec`](/languages/pt/dep/nmod-spec), [`nmod`](/languages/pt/dep/nmod), [`nsubj:pass`](/languages/pt/dep/nsubj-pass), [`nsubj`](/languages/pt/dep/nsubj), [`nummod`](/languages/pt/dep/nummod), [`obj`](/languages/pt/dep/obj), [`obl`](/languages/pt/dep/obl), [`orphan`](/languages/pt/dep/orphan), [`parataxis`](/languages/pt/dep/parataxis), [`punct`](/languages/pt/dep/punct), [`reparandum`](/languages/pt/dep/reparandum), [`root`](/languages/pt/dep/root), [`vocative`](/languages/pt/dep/vocative), [`xcomp`](/languages/pt/dep/xcomp)

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 174 words</summary>

**Source: `index.md` — Relations Overview** ([open full Romanian docs](/languages/ro/))

* The following relation subtypes are used in Romanian:
  * [`nsubj:pass`](https://universaldependencies.org/ro/dep/nsubj-pass) for nominal subjects of passive verbs
  * [`csubj:pass`](https://universaldependencies.org/ro/dep/csubj-pass) for clausal subjects of passive verbs
  * [`nmod:agent`](https://universaldependencies.org/ro/dep/nmod) for agents of passive verbs
  * [`nmod:pmod`](https://universaldependencies.org/ro/dep/nmod) for prepositional objects which cannot be omitted as determiners of some verbs.
  * [`expl:impers`](https://universaldependencies.org/ro/dep/expl) for impersonal value of the reflexive
  * [`expl:pv`](https://universaldependencies.org/ro/dep/expl) for reflexive clitics of inherently reflexive verbs
  * [`expl:pass`](https://universaldependencies.org/ro/dep/expl) for reflexive clitics with passive value
  * [`expl:poss`](https://universaldependencies.org/ro/dep/expl-poss) for reflexive clitics with possessive value
  * [`aux:pass`](https://universaldependencies.org/ro/dep/aux-pass) for passive auxiliaries
  * [`nmod:tmod`](https://universaldependencies.org/ro/dep/nmod) for prepositional nouns with temporal value
  * [`advcl:tcl`](https://universaldependencies.org/ro/dep/advcl-tcl)  for adverbial clauses with temporal value
  * [`advmod:tmod`](https://universaldependencies.org/ro/dep/advmod-tmod) for adverbs with temporal value
* The following main types are also used alone: [`expl`](https://universaldependencies.org/ro/dep/expl) if a [`nsubj`](https://universaldependencies.org/ro/dep/nsubj), [`obj`](https://universaldependencies.org/ro/dep/obj) or [`iobj`](https://universaldependencies.org/ro/dep/iobj) is repeated by a pronoun.

**Dedicated `dep/` pages (33)**: [`acl`](/languages/ro/dep/acl), [`advcl:tcl`](/languages/ro/dep/advcl-tcl), [`advcl`](/languages/ro/dep/advcl), [`advmod:tmod`](/languages/ro/dep/advmod-tmod), [`advmod`](/languages/ro/dep/advmod), [`amod`](/languages/ro/dep/amod), [`appos`](/languages/ro/dep/appos), [`aux:pass`](/languages/ro/dep/aux-pass), [`aux`](/languages/ro/dep/aux_), [`case`](/languages/ro/dep/case), [`cc`](/languages/ro/dep/cc), [`ccomp:pmod`](/languages/ro/dep/ccomp-pmod), [`ccomp`](/languages/ro/dep/ccomp), [`compound`](/languages/ro/dep/compound), [`conj`](/languages/ro/dep/conj), [`cop`](/languages/ro/dep/cop), [`csubj:pass`](/languages/ro/dep/csubj-pass), [`csubj`](/languages/ro/dep/csubj), [`det`](/languages/ro/dep/det), [`discourse:emo`](/languages/ro/dep/discourse-emo), [`expl:poss`](/languages/ro/dep/expl-poss), [`expl`](/languages/ro/dep/expl), [`iobj`](/languages/ro/dep/iobj), [`mark`](/languages/ro/dep/mark), [`nmod`](/languages/ro/dep/nmod), [`nsubj:pass`](/languages/ro/dep/nsubj-pass), [`nsubj`](/languages/ro/dep/nsubj), [`nummod`](/languages/ro/dep/nummod), [`obj`](/languages/ro/dep/obj), [`obl:pmod`](/languages/ro/dep/obl-pmod), [`orphan`](/languages/ro/dep/orphan), [`root`](/languages/ro/dep/root), [`vocative:mention`](/languages/ro/dep/vocative-mention)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 48 words</summary>

**Source: `index.md` — Relations Overview** ([open full Ligurian docs](/languages/lij/))

The following relation subtypes are used: [`acl:relcl`](https://universaldependencies.org/lij/dep/acl-relcl), [`advcl:relcl`](https://universaldependencies.org/lij/dep/advcl-relcl), [`aux:pass`](https://universaldependencies.org/lij/dep/aux-pass), [`csubj:pass`](https://universaldependencies.org/lij/dep/csubj-pass), [`expl:impers`](https://universaldependencies.org/lij/dep/expl-impers), [`expl:pass`](https://universaldependencies.org/lij/dep/expl-pass), [`expl:pv`](https://universaldependencies.org/lij/dep/expl-pv), [`nsubj:outer`](https://universaldependencies.org/lij/dep/nsubj-outer), [`nsubj:pass`](https://universaldependencies.org/lij/dep/nsubj-pass), [`obl:agent`](https://universaldependencies.org/lij/dep/obl-agent), and [`obl:arg`](https://universaldependencies.org/lij/dep/obl-arg).

**Dedicated `dep/` pages (17)**: [`acl:relcl`](/languages/lij/dep/acl-relcl), [`advcl:relcl`](/languages/lij/dep/advcl-relcl), [`aux:pass`](/languages/lij/dep/aux-pass), [`cop`](/languages/lij/dep/cop), [`csubj:pass`](/languages/lij/dep/csubj-pass), [`dep`](/languages/lij/dep/dep), [`expl:impers`](/languages/lij/dep/expl-impers), [`expl:pass`](/languages/lij/dep/expl-pass), [`expl:pv`](/languages/lij/dep/expl-pv), [`expl`](/languages/lij/dep/expl), [`fixed`](/languages/lij/dep/fixed), [`flat`](/languages/lij/dep/flat), [`iobj`](/languages/lij/dep/iobj), [`nsubj:outer`](/languages/lij/dep/nsubj-outer), [`nsubj:pass`](/languages/lij/dep/nsubj-pass), [`obl:agent`](/languages/lij/dep/obl-agent), [`obl:arg`](/languages/lij/dep/obl-arg)

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 7 words</summary>

**Dedicated `dep/` pages (3)**: [`acl:relcl`](/languages/oc/dep/acl-relcl), [`aux:pass`](/languages/oc/dep/aux-pass), [`discourse:enunc`](/languages/oc/dep/discourse-enunc)

</details>

<details>
<summary><strong>Sardinian (<code>sc</code>)</strong> — 46 words</summary>

**Source: `index.md` — Relation Subtypes** ([open full Sardinian docs](/languages/sc/))

* Sardinian UD includes the following relation subtyes:
  * [`acl:relcl`](https://universaldependencies.org/u/dep/acl.html) for relative clauses
  * [`aux:pass`](https://universaldependencies.org/u/dep/aux.html) for passive auxiliaries
  * `compund:redup` for reduplications
  * [`nsubj:pass`](https://universaldependencies.org/u/dep/nsubj.html) for nominal subjects of passive verbs
  * [`obl:agent`](https://universaldependencies.org/u/dep/obl.html) for agents of passive verbs

</details>

<details>
<summary><strong>Sicilian (<code>scn</code>)</strong> — 9 words</summary>

**Dedicated `dep/` pages (5)**: [`acl:relcl`](/languages/scn/dep/acl-relcl), [`aux:pass`](/languages/scn/dep/aux-pass), [`ccomp:reported`](/languages/scn/dep/ccomp-reported), [`det:poss`](/languages/scn/dep/det-poss), [`det:predet`](/languages/scn/dep/det-predet)

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 38 words</summary>

**Dedicated `dep/` pages (34)**: [`acl`](/languages/fro/dep/acl), [`advcl`](/languages/fro/dep/advcl), [`advmod:obl`](/languages/fro/dep/advmod-obl), [`advmod`](/languages/fro/dep/advmod), [`amod`](/languages/fro/dep/amod), [`appos`](/languages/fro/dep/appos), [`aux`](/languages/fro/dep/aux_), [`case:det`](/languages/fro/dep/case-det), [`cc:nc`](/languages/fro/dep/cc-nc), [`cc`](/languages/fro/dep/cc), [`ccomp`](/languages/fro/dep/ccomp), [`conj`](/languages/fro/dep/conj), [`cop`](/languages/fro/dep/cop), [`csubj`](/languages/fro/dep/csubj), [`det`](/languages/fro/dep/det), [`dislocated`](/languages/fro/dep/dislocated), [`expl`](/languages/fro/dep/expl), [`iobj`](/languages/fro/dep/iobj), [`mark:advmod`](/languages/fro/dep/mark-advmod), [`mark`](/languages/fro/dep/mark), [`nmod`](/languages/fro/dep/nmod), [`nsubj:advmod`](/languages/fro/dep/nsubj-advmod), [`nsubj:obj`](/languages/fro/dep/nsubj-obj), [`nsubj`](/languages/fro/dep/nsubj), [`nummod`](/languages/fro/dep/nummod), [`obj:advmod`](/languages/fro/dep/obj-advmod), [`obj:advneg`](/languages/fro/dep/obj-advneg), [`obj:obl`](/languages/fro/dep/obj-obl), [`obj`](/languages/fro/dep/obj), [`obl:mod`](/languages/fro/dep/obl-mod), [`obl`](/languages/fro/dep/obl), [`orphan`](/languages/fro/dep/orphan), [`vocative`](/languages/fro/dep/vocative), [`xcomp`](/languages/fro/dep/xcomp)

</details>

<details>
<summary><strong>Middle French (<code>frm</code>)</strong> — 8 words</summary>

**Dedicated `dep/` pages (4)**: [`case:det`](/languages/frm/dep/case-det), [`cc:nc`](/languages/frm/dep/cc-nc), [`obl:advmod`](/languages/frm/dep/obl-advmod), [`obl:mod`](/languages/frm/dep/obl-mod)

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 7 words</summary>

**Dedicated `dep/` pages (3)**: [`acl:relcl`](/languages/pro/dep/acl-relcl), [`aux:pass`](/languages/pro/dep/aux-pass), [`discourse:enunc`](/languages/pro/dep/discourse-enunc)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/14-syntactic-relations.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/14-syntactic-relations.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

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
<td class="col-feat">Total <code>dep/*.md</code> pages (of which subtypes)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">37 universal relations</td>
<td class="lang-ca lang-sep">0 (0)</td>
<td class="lang-es">27 (4)</td>
<td class="lang-fr">65 (28)</td>
<td class="lang-gl">0 (0)</td>
<td class="lang-it">71 (29)</td>
<td class="lang-pt">44 (6)</td>
<td class="lang-ro">33 (8)</td>
<td class="lang-lij">17 (12)</td>
<td class="lang-oc">3 (3)</td>
<td class="lang-sc">0 (0)</td>
<td class="lang-scn">5 (5)</td>
<td class="lang-fro">34 (11)</td>
<td class="lang-frm">4 (4)</td>
<td class="lang-pro">3 (3)</td>
</tr>
<tr>
<td class="col-feat">Explicitly unused universal relations</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Document unused universal labels</td>
<td class="lang-ca lang-sep"><code>clf</code>, <code>dislocated</code>, <code>iobj</code></td>
<td class="lang-es"><code>clf</code>, <code>dislocated</code>, <code>iobj</code></td>
<td class="lang-fr"><code>clf</code>, <code>list</code></td>
<td class="lang-gl">Not listed</td>
<td class="lang-it">Not listed</td>
<td class="lang-pt">Not listed</td>
<td class="lang-ro">Not listed</td>
<td class="lang-lij">Not listed</td>
<td class="lang-oc">Not listed</td>
<td class="lang-sc">Not listed</td>
<td class="lang-scn">Not listed</td>
<td class="lang-fro">Not listed</td>
<td class="lang-frm">Not listed</td>
<td class="lang-pro">Not listed</td>
</tr>
<tr>
<td class="col-feat">Synonymous subtype collisions</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Harmonized subtype naming encouraged</td>
<td class="lang-ca lang-sep"><code>obl:arg</code></td>
<td class="lang-es"><code>obl:arg</code></td>
<td class="lang-fr"><code>obl:arg</code></td>
<td class="lang-gl">-</td>
<td class="lang-it"><code>ccomp:reported</code></td>
<td class="lang-pt"><code>ccomp:speech</code></td>
<td class="lang-ro"><code>obl:pmod</code>, <code>nmod:pmod</code>, <code>ccomp:pmod</code></td>
<td class="lang-lij"><code>obl:arg</code></td>
<td class="lang-oc">-</td>
<td class="lang-sc">-</td>
<td class="lang-scn"><code>ccomp:reported</code></td>
<td class="lang-fro">-</td>
<td class="lang-frm">-</td>
<td class="lang-pro">-</td>
</tr>
<tr>
<td class="col-feat">Stale UD v1 relation labels in docs</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Deprecated in UD v2</td>
<td class="lang-ca lang-sep">Clean</td>
<td class="lang-es">Clean</td>
<td class="lang-fr">Clean</td>
<td class="lang-gl">Clean</td>
<td class="lang-it"><code>dobj</code>, <code>nsubjpass</code> in prose</td>
<td class="lang-pt"><code>auxpass</code>, <code>dobj</code>, <code>nsubjpass</code>, <code>csubjpass</code> in prose</td>
<td class="lang-ro"><code>auxpass</code> (called &#x27;exception&#x27;), <code>dobj</code> in prose</td>
<td class="lang-lij">Clean</td>
<td class="lang-oc">Clean</td>
<td class="lang-sc">Clean</td>
<td class="lang-scn">Clean</td>
<td class="lang-fro">Clean</td>
<td class="lang-frm">Clean</td>
<td class="lang-pro">Clean</td>
</tr>
</tbody>
</table>
</div>


## 5. Grew Query Results (51 Curated Treebanks, UD v2.19)

Expand any query suite below to inspect copyable Grew patterns, `universal.grew.fr` links, 14-language summaries, editable 51-treebank tables, and matched example sentences.

<details id="q15-mwe-and-divergent-relations" class="ud-texts-box grew-query-box">
<summary><strong>15. MWEs &amp; inconsistently used relations (<code>fixed</code>, <code>flat</code>, <code>compound</code>, <code>appos</code>, <code>list</code>, <code>dislocated</code>)</strong> — 7 patterns · 54,581 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q15-mwe-and-divergent-relations.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q15-mwe-and-divergent-relations.csv)

Audits relations flagged as inconsistently used across Romance treebanks (`fixed`, `flat` vs. `flat:name`, `compound`, `appos`, `list`, `dislocated`).

### Grew Queries

#### 1. `fixed`

```text
pattern { X -[fixed]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bfixed%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. Bare `flat`

```text
pattern { X -[flat]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bflat%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `flat:name`

```text
pattern { X -[flat:name]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bflat%3Aname%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `compound`

```text
pattern { X -[compound]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bcompound%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `appos`

```text
pattern { X -[appos]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bappos%5D-%3E%20Y%20%7D&clust1_key=Y.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 6. `list`

```text
pattern { X -[list]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Blist%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 7. `dislocated`

```text
pattern { X -[dislocated]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bdislocated%5D-%3E%20Y%20%7D&clust1_key=Y.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `fixed` | Bare `flat` | `flat:name` | `compound` | `appos` | `list` | `dislocated` | Top `X.upos` (`fixed`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **6,987** | **18,013** | 0 | **2,620** | **7,687** | 0 | **24** | `ADP` (3,220), `ADV` (1,249), `SCONJ` (854), `NOUN` (764), `PRON` (391) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **7,789** | **21,765** | **200** | **1,849** | **16,624** | **21** | **158** | `ADP` (3,327), `ADV` (2,279), `NOUN` (709), `SCONJ` (438), `ADJ` (322) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **6,335** | **2,666** | **8,901** | **137** | **7,957** | 0 | **289** | `ADP` (3,359), `ADV` (1,605), `DET` (454), `PRON` (411), `CCONJ` (191) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **656** | **185** | **587** | **194** | **377** | **11** | 0 | `ADP` (395), `ADV` (123), `VERB` (67), `NOUN` (25), `SCONJ` (14) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **3,023** | **2,820** | **10,264** | **2,087** | **4,016** | **273** | **588** | `ADV` (1,765), `ADP` (803), `NOUN` (346), `SCONJ` (33), `CCONJ` (14) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **14,498** | **29,817** | **19,329** | **408** | **14,430** | **592** | **123** | `ADP` (7,377), `ADV` (3,171), `NUM` (1,312), `DET` (806), `PRON` (487) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **11,843** | **2,439** | 0 | **406** | **6,175** | **11** | 0 | `ADP` (9,648), `ADV` (1,245), `NOUN` (207), `SCONJ` (194), `VERB` (183) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **152** | **9** | 0 | 0 | **23** | 0 | **15** | `ADP` (93), `ADV` (51), `PRON` (4), `NOUN` (2), `VERB` (1) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **253** | **196** | 0 | **5** | **99** | 0 | **87** | `ADP` (133), `ADV` (78), `DET` (10), `CCONJ` (7), `SCONJ` (7) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **73** | **27** | **40** | **4** | **35** | 0 | **16** | `ADP` (49), `PRON` (8), `ADV` (6), `SCONJ` (4), `VERB` (4) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **66** | 0 | **27** | **9** | **19** | 0 | **11** | `ADV` (57), `ADP` (8), `INTJ` (1) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **1,105** | **1,080** | **76** | **2** | **650** | 0 | **278** | `ADV` (826), `ADP` (234), `SCONJ` (33), `PRON` (8), `DET` (3) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **656** | **587** | **322** | 0 | **606** | 0 | **113** | `ADV` (413), `ADP` (180), `SCONJ` (21), `PRON` (15), `VERB` (14) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **1,145** | **1,135** | 0 | 0 | **366** | 0 | **53** | `ADV` (453), `ADP` (422), `SCONJ` (142), `PRON` (97), `VERB` (11) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **54,581** | **80,739** | **39,746** | **7,721** | **59,064** | **908** | **1,755** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q15-mwe-and-divergent-relations.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q15-mwe-and-divergent-relations.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>fixed</code></th>
<th class="lang-ud">Bare <code>flat</code></th>
<th class="lang-ud"><code>flat:name</code></th>
<th class="lang-ud"><code>compound</code></th>
<th class="lang-ud"><code>appos</code></th>
<th class="lang-ud"><code>list</code></th>
<th class="lang-ud"><code>dislocated</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>fixed</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>6,987</strong></td>
<td class="lang-ca"><strong>18,013</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>2,620</strong></td>
<td class="lang-ca"><strong>7,687</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>24</strong></td>
<td class="lang-ca" style="text-align:left;"><code>ADP</code> (3,220), <code>ADV</code> (1,249), <code>SCONJ</code> (854), <code>NOUN</code> (764)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>3,077</strong></td>
<td class="lang-fr"><strong>16</strong></td>
<td class="lang-fr"><strong>7,004</strong></td>
<td class="lang-fr"><strong>6</strong></td>
<td class="lang-fr"><strong>6,323</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>50</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (1,963), <code>ADV</code> (723), <code>DET</code> (185), <code>PRON</code> (83)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>793</strong></td>
<td class="lang-fr"><strong>2,377</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>349</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>53</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (313), <code>ADV</code> (228), <code>PRON</code> (176), <code>DET</code> (33)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>531</strong></td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr"><strong>808</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>521</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>11</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (329), <code>ADV</code> (114), <code>PRON</code> (58), <code>DET</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>756</strong></td>
<td class="lang-fr"><strong>22</strong></td>
<td class="lang-fr"><strong>31</strong></td>
<td class="lang-fr"><strong>14</strong></td>
<td class="lang-fr"><strong>87</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (269), <code>ADV</code> (225), <code>DET</code> (99), <code>CCONJ</code> (81)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>672</strong></td>
<td class="lang-fr"><strong>95</strong></td>
<td class="lang-fr"><strong>164</strong></td>
<td class="lang-fr"><strong>44</strong></td>
<td class="lang-fr"><strong>257</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>4</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (220), <code>ADV</code> (181), <code>DET</code> (92), <code>CCONJ</code> (80)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>178</strong></td>
<td class="lang-fr"><strong>138</strong></td>
<td class="lang-fr"><strong>61</strong></td>
<td class="lang-fr"><strong>66</strong></td>
<td class="lang-fr"><strong>67</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>11</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (70), <code>ADV</code> (66), <code>PRON</code> (24), <code>NOUN</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>242</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>252</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>278</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>3</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (160), <code>ADV</code> (46), <code>NOUN</code> (13), <code>PRON</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>46</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>581</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>55</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>139</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (19), <code>DET</code> (16), <code>ADV</code> (7), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>40</strong></td>
<td class="lang-fr"><strong>16</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>7</strong></td>
<td class="lang-fr"><strong>20</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>17</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (16), <code>ADV</code> (15), <code>DET</code> (4), <code>VERB</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>75</strong></td>
<td class="lang-frm"><strong>10</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>9</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>4</strong></td>
<td class="lang-frm" style="text-align:left;"><code>ADP</code> (31), <code>ADV</code> (28), <code>PRON</code> (9), <code>DET</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>581</strong></td>
<td class="lang-frm"><strong>577</strong></td>
<td class="lang-frm"><strong>322</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>597</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>109</strong></td>
<td class="lang-frm" style="text-align:left;"><code>ADV</code> (385), <code>ADP</code> (149), <code>SCONJ</code> (21), <code>VERB</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>154</strong></td>
<td class="lang-fro"><strong>1</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>3</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>9</strong></td>
<td class="lang-fro" style="text-align:left;"><code>ADP</code> (76), <code>ADV</code> (70), <code>PRON</code> (6), <code>DET</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>951</strong></td>
<td class="lang-fro"><strong>1,079</strong></td>
<td class="lang-fro"><strong>76</strong></td>
<td class="lang-fro"><strong>2</strong></td>
<td class="lang-fro"><strong>647</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>269</strong></td>
<td class="lang-fro" style="text-align:left;"><code>ADV</code> (756), <code>ADP</code> (158), <code>SCONJ</code> (33), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>261</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>325</strong></td>
<td class="lang-gl"><strong>25</strong></td>
<td class="lang-gl"><strong>103</strong></td>
<td class="lang-gl"><strong>8</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADP</code> (143), <code>ADV</code> (53), <code>VERB</code> (29), <code>NOUN</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>395</strong></td>
<td class="lang-gl"><strong>1</strong></td>
<td class="lang-gl"><strong>262</strong></td>
<td class="lang-gl"><strong>23</strong></td>
<td class="lang-gl"><strong>256</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADP</code> (252), <code>ADV</code> (70), <code>VERB</code> (38), <code>NOUN</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>184</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>146</strong></td>
<td class="lang-gl"><strong>18</strong></td>
<td class="lang-gl"><strong>3</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>1,023</strong></td>
<td class="lang-it"><strong>592</strong></td>
<td class="lang-it"><strong>3,484</strong></td>
<td class="lang-it"><strong>757</strong></td>
<td class="lang-it"><strong>916</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>32</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (724), <code>ADP</code> (184), <code>NOUN</code> (99), <code>SCONJ</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>941</strong></td>
<td class="lang-it"><strong>863</strong></td>
<td class="lang-it"><strong>2,934</strong></td>
<td class="lang-it"><strong>688</strong></td>
<td class="lang-it"><strong>2,019</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it"><strong>51</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (584), <code>ADP</code> (172), <code>NOUN</code> (165), <code>ADJ</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>16</strong></td>
<td class="lang-it"><strong>37</strong></td>
<td class="lang-it"><strong>112</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>68</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it" style="text-align:left;"><code>CCONJ</code> (8), <code>ADP</code> (5), <code>ADV</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>99</strong></td>
<td class="lang-it"><strong>24</strong></td>
<td class="lang-it"><strong>50</strong></td>
<td class="lang-it"><strong>14</strong></td>
<td class="lang-it"><strong>29</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>98</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (56), <code>ADP</code> (34), <code>SCONJ</code> (4), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>28</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>14</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it" style="text-align:left;"><code>SCONJ</code> (12), <code>ADP</code> (9), <code>ADV</code> (6), <code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>87</strong></td>
<td class="lang-it"><strong>54</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>89</strong></td>
<td class="lang-it"><strong>37</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (51), <code>ADP</code> (27), <code>NOUN</code> (5), <code>VERB</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>174</strong></td>
<td class="lang-it"><strong>230</strong></td>
<td class="lang-it"><strong>366</strong></td>
<td class="lang-it"><strong>185</strong></td>
<td class="lang-it"><strong>78</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ADP</code> (131), <code>ADV</code> (25), <code>NOUN</code> (10), <code>NUM</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>86</strong></td>
<td class="lang-it"><strong>61</strong></td>
<td class="lang-it"><strong>433</strong></td>
<td class="lang-it"><strong>63</strong></td>
<td class="lang-it"><strong>91</strong></td>
<td class="lang-it"><strong>5</strong></td>
<td class="lang-it"><strong>43</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (56), <code>ADP</code> (19), <code>NOUN</code> (10), <code>NUM</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>230</strong></td>
<td class="lang-it"><strong>453</strong></td>
<td class="lang-it"><strong>2,686</strong></td>
<td class="lang-it"><strong>210</strong></td>
<td class="lang-it"><strong>535</strong></td>
<td class="lang-it"><strong>262</strong></td>
<td class="lang-it"><strong>141</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (103), <code>ADP</code> (97), <code>NOUN</code> (10), <code>INTJ</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>147</strong></td>
<td class="lang-it"><strong>481</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>48</strong></td>
<td class="lang-it"><strong>97</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ADP</code> (76), <code>ADV</code> (62), <code>DET</code> (4), <code>NOUN</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>192</strong></td>
<td class="lang-it"><strong>25</strong></td>
<td class="lang-it"><strong>196</strong></td>
<td class="lang-it"><strong>33</strong></td>
<td class="lang-it"><strong>132</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>207</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (95), <code>ADP</code> (49), <code>NOUN</code> (42), <code>VERB</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>152</strong></td>
<td class="lang-lij"><strong>9</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>23</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>15</strong></td>
<td class="lang-lij" style="text-align:left;"><code>ADP</code> (93), <code>ADV</code> (51), <code>PRON</code> (4), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>253</strong></td>
<td class="lang-oc"><strong>196</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>5</strong></td>
<td class="lang-oc"><strong>99</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>87</strong></td>
<td class="lang-oc" style="text-align:left;"><code>ADP</code> (133), <code>ADV</code> (78), <code>DET</code> (10), <code>CCONJ</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>402</strong></td>
<td class="lang-pro"><strong>675</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>110</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>24</strong></td>
<td class="lang-pro" style="text-align:left;"><code>ADP</code> (145), <code>ADV</code> (142), <code>SCONJ</code> (67), <code>PRON</code> (32)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>743</strong></td>
<td class="lang-pro"><strong>460</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>256</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>29</strong></td>
<td class="lang-pro" style="text-align:left;"><code>ADV</code> (311), <code>ADP</code> (277), <code>SCONJ</code> (75), <code>PRON</code> (65)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1,657</strong></td>
<td class="lang-pt"><strong>471</strong></td>
<td class="lang-pt"><strong>5,652</strong></td>
<td class="lang-pt"><strong>367</strong></td>
<td class="lang-pt"><strong>3,072</strong></td>
<td class="lang-pt"><strong>19</strong></td>
<td class="lang-pt"><strong>9</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (729), <code>ADV</code> (497), <code>DET</code> (178), <code>SCONJ</code> (117)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>1,162</strong></td>
<td class="lang-pt"><strong>5,353</strong></td>
<td class="lang-pt"><strong>2,032</strong></td>
<td class="lang-pt"><strong>21</strong></td>
<td class="lang-pt"><strong>6,009</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (482), <code>ADV</code> (480), <code>DET</code> (85), <code>CCONJ</code> (38)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>313</strong></td>
<td class="lang-pt"><strong>162</strong></td>
<td class="lang-pt"><strong>153</strong></td>
<td class="lang-pt"><strong>20</strong></td>
<td class="lang-pt"><strong>285</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (179), <code>ADV</code> (69), <code>AUX</code> (20), <code>SCONJ</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>4,974</strong></td>
<td class="lang-pt"><strong>23,547</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>54</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (2,034), <code>NUM</code> (1,293), <code>ADV</code> (953), <code>NOUN</code> (420)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>3,793</strong></td>
<td class="lang-pt"><strong>83</strong></td>
<td class="lang-pt"><strong>5,701</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>2,406</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (2,669), <code>ADV</code> (526), <code>VERB</code> (207), <code>DET</code> (188)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>1,346</strong></td>
<td class="lang-pt"><strong>90</strong></td>
<td class="lang-pt"><strong>3,356</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,039</strong></td>
<td class="lang-pt"><strong>27</strong></td>
<td class="lang-pt"><strong>76</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (730), <code>ADV</code> (288), <code>PRON</code> (158), <code>DET</code> (94)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>664</strong></td>
<td class="lang-pt"><strong>58</strong></td>
<td class="lang-pt"><strong>1,469</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>446</strong></td>
<td class="lang-pt"><strong>9</strong></td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (281), <code>ADV</code> (221), <code>PRON</code> (126), <code>DET</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>172</strong></td>
<td class="lang-pt"><strong>17</strong></td>
<td class="lang-pt"><strong>262</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>86</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>15</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (94), <code>ADV</code> (34), <code>PRON</code> (24), <code>DET</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>136</strong></td>
<td class="lang-pt"><strong>22</strong></td>
<td class="lang-pt"><strong>13</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>11</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>16</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (73), <code>DET</code> (22), <code>ADV</code> (17), <code>PRON</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>281</strong></td>
<td class="lang-pt"><strong>14</strong></td>
<td class="lang-pt"><strong>691</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,022</strong></td>
<td class="lang-pt"><strong>537</strong></td>
<td class="lang-pt"><strong>5</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (106), <code>ADV</code> (86), <code>PRON</code> (60), <code>DET</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>5,017</strong></td>
<td class="lang-ro"><strong>1,500</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>69</strong></td>
<td class="lang-ro"><strong>1,139</strong></td>
<td class="lang-ro"><strong>10</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>ADP</code> (4,010), <code>ADV</code> (599), <code>SCONJ</code> (114), <code>NOUN</code> (90)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>3,233</strong></td>
<td class="lang-ro"><strong>393</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>9</strong></td>
<td class="lang-ro"><strong>1,539</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>ADP</code> (2,178), <code>ADV</code> (583), <code>VERB</code> (181), <code>NOUN</code> (116)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>3,593</strong></td>
<td class="lang-ro"><strong>546</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>328</strong></td>
<td class="lang-ro"><strong>3,497</strong></td>
<td class="lang-ro"><strong>1</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>ADP</code> (3,460), <code>ADV</code> (63), <code>SCONJ</code> (49), <code>CCONJ</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>73</strong></td>
<td class="lang-sc"><strong>27</strong></td>
<td class="lang-sc"><strong>40</strong></td>
<td class="lang-sc"><strong>4</strong></td>
<td class="lang-sc"><strong>35</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>16</strong></td>
<td class="lang-sc" style="text-align:left;"><code>ADP</code> (49), <code>PRON</code> (8), <code>ADV</code> (6), <code>SCONJ</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>66</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>27</strong></td>
<td class="lang-scn"><strong>9</strong></td>
<td class="lang-scn"><strong>19</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>11</strong></td>
<td class="lang-scn" style="text-align:left;"><code>ADV</code> (57), <code>ADP</code> (8), <code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>4,893</strong></td>
<td class="lang-es"><strong>14,328</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1,424</strong></td>
<td class="lang-es"><strong>7,524</strong></td>
<td class="lang-es"><strong>21</strong></td>
<td class="lang-es"><strong>103</strong></td>
<td class="lang-es" style="text-align:left;"><code>ADP</code> (2,575), <code>ADV</code> (871), <code>NOUN</code> (537), <code>SCONJ</code> (258)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>2,618</strong></td>
<td class="lang-es"><strong>7,427</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>393</strong></td>
<td class="lang-es"><strong>8,760</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>54</strong></td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (1,346), <code>ADP</code> (621), <code>NOUN</code> (168), <code>SCONJ</code> (157)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>200</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es"><strong>200</strong></td>
<td class="lang-es"><strong>15</strong></td>
<td class="lang-es"><strong>320</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es" style="text-align:left;"><code>ADP</code> (105), <code>ADV</code> (45), <code>SCONJ</code> (22), <code>VERB</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>78</strong></td>
<td class="lang-es"><strong>9</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>17</strong></td>
<td class="lang-es"><strong>20</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADP</code> (26), <code>ADV</code> (17), <code>PRON</code> (12), <code>DET</code> (10)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s6`): En aquests primers cinc mesos d' any , el Palau Firal ha acollit 13 activitats , **a** **més** de els certàmens firals .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s1`): … que llegó hace 16 meses a el poder de explotar **a** **el** máximo su oratoria y acusado por sus detractores de incontinencia verbal , enmudeció desde …
- **`fr-GSD`** (`fr-ud-dev_00010`): … a fait encore une fois l' objet de sévères reproches **quant** **à** son soutien inconditionnel à le Maroc dans le dossier de le Sahara occidental qui …
- **`gl-TreeGal`** (`47`): … a publicación de algúns de os seus títulos e , **xunto** **con** a súa morte , deploramos que en vida Cabrera Infante , de xeito expreso …
- **`it-ISDT`** (`isst_tanl-1073`): Subito dopo l' arresto Orejuela è stato trasferito a Bogotà , dove **prima** **ancora** di sottopor lo a l' interrogatorio da parte di i magistrati è stato esibito a i giornalisti .
- **`pt-Bosque`** (`CF876-6`): **Pelo** **menos** três acontecimentos podem ser destacados por o seu papel indutor de transformações :
- **`ro-RRT`** (`dev-1`): Într- o zi senină și friguroasă de aprilie , **pe** **când** ceasurile băteau ora treisprezece , Winston Smith , cu bărbia înfundată în piept pentru …
- **`lij-GLT`** (`bdl-c00-p003-s001`): … , à a quæ daggo replica , e no capiscio **comm'** **a** l' é che no m' aggiæ mandou o conto de sta spediçion insemme à …
- **`oc-TTB`** (`Bodon_Drac_2_languedocien.conllu.s48`): Las estelas dins lo cèl beluguejavan **mai** **que** pus .
- **`sc-ContSar`** (`casteddu-wiki-2`): Tenit assumancu 150.000 abitadoris , **intamis** **chi** sa Cittadi Metropolitana sua ( chi abarcat is comunus de Su Masi , Assèmini …
- **`scn-STB`** (`amarasapi_6`): Comu potti diri palora , Nardu si firrijau **agghiri** **di** Giuvannuzza : a sbinturata stava assittata comu pitrificata .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … jor que il l' a achatée comme son meuble , **sans** **ce** que l' en le puist rapeler par don desavenant mes , se il l' …
- **`frm-ALTM`** (`1425_Style_1_2_1_1_7`): **Toutes** **voyes** ce fault en Normendie ,
- **`pro-CronOc`** (`13th_Lagrasse_1230`): **Per** **estiers** cresatz que Karles ha donada Narbona ad .I. N' Aymeric que es de los pus nobles baros de Franssa e de los pus pros segon que ey ausit comtar .

</details>

</details>

<details id="q18-regional-and-historical-extensions" class="ud-texts-box grew-query-box">
<summary><strong>18. Regional, historical &amp; morphological extensions (<code>case:det</code>, <code>cc:nc</code>, <code>discourse:enunc</code>, <code>obl:pmod</code>, <code>Aspect</code>, <code>Voice</code>, <code>Polite</code>)</strong> — 8 patterns · 1,222 matches in 2/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q18-regional-and-historical-extensions.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q18-regional-and-historical-extensions.csv)

Verifies Old/Middle French contraction composites (`case:det`, `cc:nc`, `obj:advneg`, `nsubj:obj`), Occitan/Old Occitan `discourse:enunc`, Romanian `obl:pmod`, and uneven verbal/address features (`Aspect`, `Voice`, `Polite`).

### Grew Queries

#### 1. `case:det`

```text
pattern { X -[case:det]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bcase%3Adet%5D-%3E%20Y%20%7D&clust1_key=Y.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `cc:nc`

```text
pattern { X -[cc:nc]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bcc%3Anc%5D-%3E%20Y%20%7D&clust1_key=Y.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `obj:advneg`

```text
pattern { X -[obj:advneg]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bobj%3Aadvneg%5D-%3E%20Y%20%7D&clust1_key=Y.form" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `discourse:enunc`

```text
pattern { X -[discourse:enunc]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bdiscourse%3Aenunc%5D-%3E%20Y%20%7D&clust1_key=Y.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `obl:pmod`

```text
pattern { X -[obl:pmod]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bobl%3Apmod%5D-%3E%20Y%20%7D&clust1_key=Y.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 6. `Aspect` feature

```text
pattern { X [Aspect] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BAspect%5D%20%7D&clust1_key=X.Aspect" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 7. `Voice` feature

```text
pattern { X [Voice] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVoice%5D%20%7D&clust1_key=X.Voice" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 8. `Polite` feature

```text
pattern { X [Polite] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPolite%5D%20%7D&clust1_key=X.Polite" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `case:det` | `cc:nc` | `obj:advneg` | `discourse:enunc` | `obl:pmod` | `Aspect` feature | `Voice` feature | `Polite` feature | Top `Y.upos` (`case:det`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **74** | — |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **86** | — |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | 0 | 0 | 0 | 0 | 0 | 0 | **14,934** | 0 | — |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | 0 | 0 | 0 | 0 | 0 | **8,815** | **15,508** | 0 | — |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | 0 | 0 | 0 | 0 | 0 | 0 | **10,513** | 0 | — |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | 0 | 0 | 0 | 0 | **10,686** | 0 | 0 | **143** | — |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | **129** | 0 | 0 | 0 | 0 | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **11** | **6,635** | **36** | 0 | 0 | 0 | 0 | 0 | `ADP` (11) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,211** | **4,553** | 0 | 0 | 0 | 0 | 0 | 0 | `ADP` (1,211) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | 0 | 0 | 0 | **42** | 0 | 0 | **2,109** | 0 | — |
| **Total (51 treebanks)** | **51** | **6,696,323** | **1,222** | **11,188** | **36** | **171** | **10,686** | **8,815** | **43,064** | **303** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q18-regional-and-historical-extensions.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q18-regional-and-historical-extensions.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>case:det</code></th>
<th class="lang-ud"><code>cc:nc</code></th>
<th class="lang-ud"><code>obj:advneg</code></th>
<th class="lang-ud"><code>discourse:enunc</code></th>
<th class="lang-ud"><code>obl:pmod</code></th>
<th class="lang-ud"><code>Aspect</code> feature</th>
<th class="lang-ud"><code>Voice</code> feature</th>
<th class="lang-ud"><code>Polite</code> feature</th>
<th class="lang-ud">Top <code>Y.upos</code> (<code>case:det</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>74</strong></td>
<td class="lang-ca" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>11,160</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>2,210</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>736</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>581</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>247</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,211</strong></td>
<td class="lang-frm"><strong>4,553</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>ADP</code> (1,211)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>11</strong></td>
<td class="lang-fro"><strong>6,635</strong></td>
<td class="lang-fro"><strong>36</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>ADP</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>8,186</strong></td>
<td class="lang-it"><strong>13,041</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>629</strong></td>
<td class="lang-it"><strong>2,467</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>129</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>42</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>2,109</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,683</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>472</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>4,005</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,808</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>2,269</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>97</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>34</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>145</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,462</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>492</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>8,732</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>143</strong></td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>56</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>13</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>2</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>15</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (2 examples)</summary>

- **`fro-PROFITEROLE`** (`3340`): **Entresqu'** a le **vespre** est mult fort la bataille ;
- **`frm-PROFITEROLE`** (`585`): Et cerchoyent de se joindre **aux** **Bourguignons** .

</details>

</details>

### Related Grew Queries in Other UD Sections

- [**02. Indirect objects: iobj vs. obl:arg & nominal iobj**](/ud-structure/07-simple-clauses?id=q02-iobj-vs-obl-arg) *(in 2.2 Simple clauses)*
- [**04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) & stale auxpass**](/ud-structure/07-simple-clauses?id=q04-aux-and-modals) *(in 2.2 Simple clauses)*
- [**07. Pronominals & expletives (expl and expl:* subtypes)**](/ud-structure/07-simple-clauses?id=q07-expletives-se) *(in 2.2 Simple clauses)*
