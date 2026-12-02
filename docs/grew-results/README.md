# Grew Query Suite & Local Execution Results (UD v2.19)

Systematic verification of **18 linguistic phenomena** (**79 standard Grew patterns**) highlighted in the Romance language-specific UD documentation, executed locally across all **51 curated UD v2.19 treebanks** (296,667 sentences, 6,696,323 syntactic words).

Click any phenomenon below to view:
- Copyable **Grew patterns** with one-click **`universal.grew.fr`** launch links (raw `.grew` files also saved in [`data/grew-suite/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/grew-suite)),
- A **14-language summary table** with top clustered lemmas / UPOS / values,
- A complete **51-treebank color-coded table** backed by an editable CSV ([`data/grew-results/`](https://github.com/ellepannitto/romance-annotation/tree/main/data/grew-results) with a `notes` column), and
- **Real matched example sentences** extracted directly from the treebanks.

## All 18 Grew Query Result Pages

| # | Phenomenon / Grew Query Set | UD Section | Patterns | Primary Pattern Total (51 TBs) | Languages with Matches |
|---|---|---|---:|---:|---:|
| `01` | [**PART tag usage & lemma inventory**](/grew-results/q01-part-tag) | [3.1 POS tags](/ud-structure/11-pos-tags) | 1 | **20,557** | **11/14** |
| `02` | [**Indirect objects: `iobj` vs. `obl:arg` & nominal `iobj`**](/grew-results/q02-iobj-vs-obl-arg) | [2.2 Simple clauses](/ud-structure/07-simple-clauses) | 3 | **27,598** | **13/14** |
| `03` | [**Clitic pronoun feature encoding (`Clitic` vs. `Strength` vs. `PrepCase`)**](/grew-results/q03-clitic-features) | [3.2 Features](/ud-structure/12-features) | 3 | **18,252** | **4/14** |
| `04` | [**Auxiliaries (`aux`, `aux:pass`, `aux:tense`, `aux:caus`) & stale `auxpass`**](/grew-results/q04-aux-and-modals) | [2.2 Simple clauses](/ud-structure/07-simple-clauses) | 5 | **91,857** | **14/14** |
| `05` | [**Copula constructions (`cop` lemma inventory)**](/grew-results/q05-copula-constructions) | [2.2 Simple clauses](/ud-structure/07-simple-clauses) | 1 | **85,359** | **14/14** |
| `06` | [**Negation (`Polarity=Neg`, `PronType=Neg`, `advmod:neg`, French `ne`)**](/grew-results/q06-negation-polarity) | [2.2 Simple clauses](/ud-structure/07-simple-clauses) | 6 | **40,767** | **12/14** |
| `07` | [**Pronominals & expletives (`expl` and `expl:*` subtypes)**](/grew-results/q07-expletives-se) | [2.2 Simple clauses](/ud-structure/07-simple-clauses) | 7 | **21,152** | **14/14** |
| `08` | [**Possessives (`Poss=Yes`, `det:poss`, `det:predet`, multiple `det`)**](/grew-results/q08-possessives-det) | [2.1 Nominals](/ud-structure/06-nominals) | 4 | **50,766** | **13/14** |
| `09` | [**Layered features (`[psor]`, `[lex]`, `[cxtx]`, `[denom]`)**](/grew-results/q09-layered-features) | [3.3 Layered features](/ud-structure/13-layered-features) | 7 | **14,066** | **8/14** |
| `10` | [**Participles & gerunds (`VERB` vs. `ADJ` vs. nominalized `NOUN`)**](/grew-results/q10-participles-and-gerunds) | [1.2 Morphology](/ud-structure/02-morphology) | 4 | **135,904** | **13/14** |
| `11` | [**Relative clauses (`acl:relcl` & `*:relcl` extensions)**](/grew-results/q11-relative-clauses) | [2.3 Complex clauses](/ud-structure/08-complex-clauses) | 4 | **60,928** | **12/14** |
| `12` | [**Comparative constructions (`advcl:cmp` & `Degree=Cmp|Sup|Abs`)**](/grew-results/q12-comparatives-and-degree) | [2.4 Comparative constructions](/ud-structure/09-comparatives) | 4 | **775** | **1/14** |
| `13` | [**Cleft sentences & reported speech (`advcl:cleft`, `ccomp:reported` vs. `ccomp:speech`)**](/grew-results/q13-clefts-and-reported-speech) | [2.5 Other constructions](/ud-structure/10-other-constructions) | 3 | **367** | **1/14** |
| `14` | [**Subordination: `xcomp` vs. `advcl`, `advcl:pred`, and `acl:inf`**](/grew-results/q14-xcomp-vs-advcl) | [2.3 Complex clauses](/ud-structure/08-complex-clauses) | 4 | **61,884** | **14/14** |
| `15` | [**MWEs & inconsistently used relations (`fixed`, `flat`, `compound`, `appos`, `list`, `dislocated`)**](/grew-results/q15-mwe-and-divergent-relations) | [3.4 Syntactic relations](/ud-structure/14-syntactic-relations) | 7 | **54,581** | **14/14** |
| `16` | [**Foreign expressions, typos & spoken disfluencies**](/grew-results/q16-foreign-and-typos) | [1.5 Typos / 3.6 Foreign](/ud-structure/05-typos) | 6 | **6,289** | **11/14** |
| `17` | [**Differential Object Marking (DOM) & nominal `Case`**](/grew-results/q17-dom-and-nominal-case) | [2.1 Nominals](/ud-structure/06-nominals) | 2 | **8,626** | **13/14** |
| `18` | [**Regional, historical & morphological extensions (`case:det`, `cc:nc`, `discourse:enunc`, `obl:pmod`, `Aspect`, `Voice`, `Polite`)**](/grew-results/q18-regional-and-historical-extensions) | [3.4 Syntactic relations](/ud-structure/14-syntactic-relations) | 8 | **1,222** | **2/14** |

## Re-Running Locally

```bash
python3 scripts/run_grew_queries.py
```
