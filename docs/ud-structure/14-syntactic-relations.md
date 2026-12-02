# 3.4. Syntactic relations

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Documentation of tags, features and relations · [UD General Guideline ↗](https://universaldependencies.org/u/dep/index.html)
> **Specific pages comparison:** [Page-by-Page Relations & Subtypes Recap (108 pages) →](/ud-structure/recap/dep)


<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q15-mwe-and-divergent-relations">15. MWEs &amp; inconsistently used relations (fixed, flat, compound, appos, list, dislocated)</a></li><li><a href="#/grew-results/q02-iobj-vs-obl-arg">02. Indirect objects: iobj vs. obl:arg &amp; nominal iobj</a></li><li><a href="#/grew-results/q04-aux-and-modals">04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) &amp; stale auxpass</a></li><li><a href="#/grew-results/q07-expletives-se">07. Pronominals &amp; expletives (expl and expl:* subtypes)</a></li><li><a href="#/grew-results/q18-regional-and-historical-extensions">18. Regional, historical &amp; morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)</a></li></ul></div>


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
  * [`acl:relcl`](https://universaldependencies.org/languages/es/dep/acl) for relative clauses
  * [`nsubj:pass`](https://universaldependencies.org/languages/es/dep/nsubj-pass) for nominal subjects of passive verbs
  * [`csubj:pass`](https://universaldependencies.org/languages/es/dep/csubj-pass) for clausal subjects of passive verbs
  * [`aux:pass`](https://universaldependencies.org/languages/es/dep/aux-pass) for passive auxiliaries
  * [`expl:pv`](https://universaldependencies.org/u/dep/expl.html) for obligatory reflexive pronouns attached to pronominal (inherently reflexive) verbs
  * [`expl:pass`](https://universaldependencies.org/u/dep/expl.html) for reflexive pronouns in reflexive passive constructions
  * [`obl:arg`](https://universaldependencies.org/u/dep/obl.html) for oblique arguments, in particular recipients/beneficiaries coded as dative pronouns or phrases with the preposition _a_
* The following relation types are not used in Spanish at all:
  [`clf`](https://universaldependencies.org/u/dep/clf.html), [`iobj`](https://universaldependencies.org/languages/es/dep/iobj)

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
  * [`nsubj:pass`](https://universaldependencies.org/languages/ro/dep/nsubj-pass) for nominal subjects of passive verbs
  * [`csubj:pass`](https://universaldependencies.org/languages/ro/dep/csubj-pass) for clausal subjects of passive verbs
  * [`nmod:agent`](https://universaldependencies.org/languages/ro/dep/nmod) for agents of passive verbs
  * [`nmod:pmod`](https://universaldependencies.org/languages/ro/dep/nmod) for prepositional objects which cannot be omitted as determiners of some verbs.
  * [`expl:impers`](https://universaldependencies.org/languages/ro/dep/expl) for impersonal value of the reflexive
  * [`expl:pv`](https://universaldependencies.org/languages/ro/dep/expl) for reflexive clitics of inherently reflexive verbs
  * [`expl:pass`](https://universaldependencies.org/languages/ro/dep/expl) for reflexive clitics with passive value
  * [`expl:poss`](https://universaldependencies.org/languages/ro/dep/expl-poss) for reflexive clitics with possessive value
  * [`aux:pass`](https://universaldependencies.org/languages/ro/dep/aux-pass) for passive auxiliaries
  * [`nmod:tmod`](https://universaldependencies.org/languages/ro/dep/nmod) for prepositional nouns with temporal value
  * [`advcl:tcl`](https://universaldependencies.org/languages/ro/dep/advcl-tcl)  for adverbial clauses with temporal value
  * [`advmod:tmod`](https://universaldependencies.org/languages/ro/dep/advmod-tmod) for adverbs with temporal value
* The following main types are also used alone: [`expl`](https://universaldependencies.org/languages/ro/dep/expl) if a [`nsubj`](https://universaldependencies.org/languages/ro/dep/nsubj), [`obj`](https://universaldependencies.org/languages/ro/dep/obj) or [`iobj`](https://universaldependencies.org/languages/ro/dep/iobj) is repeated by a pronoun.

**Dedicated `dep/` pages (33)**: [`acl`](/languages/ro/dep/acl), [`advcl:tcl`](/languages/ro/dep/advcl-tcl), [`advcl`](/languages/ro/dep/advcl), [`advmod:tmod`](/languages/ro/dep/advmod-tmod), [`advmod`](/languages/ro/dep/advmod), [`amod`](/languages/ro/dep/amod), [`appos`](/languages/ro/dep/appos), [`aux:pass`](/languages/ro/dep/aux-pass), [`aux`](/languages/ro/dep/aux_), [`case`](/languages/ro/dep/case), [`cc`](/languages/ro/dep/cc), [`ccomp:pmod`](/languages/ro/dep/ccomp-pmod), [`ccomp`](/languages/ro/dep/ccomp), [`compound`](/languages/ro/dep/compound), [`conj`](/languages/ro/dep/conj), [`cop`](/languages/ro/dep/cop), [`csubj:pass`](/languages/ro/dep/csubj-pass), [`csubj`](/languages/ro/dep/csubj), [`det`](/languages/ro/dep/det), [`discourse:emo`](/languages/ro/dep/discourse-emo), [`expl:poss`](/languages/ro/dep/expl-poss), [`expl`](/languages/ro/dep/expl), [`iobj`](/languages/ro/dep/iobj), [`mark`](/languages/ro/dep/mark), [`nmod`](/languages/ro/dep/nmod), [`nsubj:pass`](/languages/ro/dep/nsubj-pass), [`nsubj`](/languages/ro/dep/nsubj), [`nummod`](/languages/ro/dep/nummod), [`obj`](/languages/ro/dep/obj), [`obl:pmod`](/languages/ro/dep/obl-pmod), [`orphan`](/languages/ro/dep/orphan), [`root`](/languages/ro/dep/root), [`vocative:mention`](/languages/ro/dep/vocative-mention)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 48 words</summary>

**Source: `index.md` — Relations Overview** ([open full Ligurian docs](/languages/lij/))

The following relation subtypes are used: [`acl:relcl`](https://universaldependencies.org/languages/lij/dep/acl-relcl), [`advcl:relcl`](https://universaldependencies.org/languages/lij/dep/advcl-relcl), [`aux:pass`](https://universaldependencies.org/languages/lij/dep/aux-pass), [`csubj:pass`](https://universaldependencies.org/languages/lij/dep/csubj-pass), [`expl:impers`](https://universaldependencies.org/languages/lij/dep/expl-impers), [`expl:pass`](https://universaldependencies.org/languages/lij/dep/expl-pass), [`expl:pv`](https://universaldependencies.org/languages/lij/dep/expl-pv), [`nsubj:outer`](https://universaldependencies.org/languages/lij/dep/nsubj-outer), [`nsubj:pass`](https://universaldependencies.org/languages/lij/dep/nsubj-pass), [`obl:agent`](https://universaldependencies.org/languages/lij/dep/obl-agent), and [`obl:arg`](https://universaldependencies.org/languages/lij/dep/obl-arg).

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
