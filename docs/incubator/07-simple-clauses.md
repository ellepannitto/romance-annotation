# 2.2. Simple clauses — Romance Unified Draft

[← Incubator Overview](/incubator/) · [Compare Existing Romance Docs](/ud-structure/07-simple-clauses) · [UD General Guideline ↗](https://universaldependencies.org/u/overview/simple-syntax.html)

> **Status:** `Open` · **UD Group:** Annotation guidelines · **Lead / Reviewers:** *TBD*

## 1. Reference & Empirical Links

- **UD General baseline:** Covers simple verbal and non-verbal clauses: core arguments (`nsubj`, `obj`, `iobj`) vs. obliques (`obl`), passive clauses (`nsubj:pass` + `aux:pass`), content-head non-verbal predicates (`cop` restricted to pure copulas), tense/aspect/mood auxiliaries (`aux`), expletives (`expl`), and negation (`advmod` + `Polarity=Neg`).
- **Cross-Romance documentation comparison:** [2.2. Simple clauses](/ud-structure/07-simple-clauses)
- **Empirical Grew query results (51 treebanks):** [02. Indirect objects: iobj vs. obl:arg & nominal iobj](/ud-structure/07-simple-clauses?id=q02-iobj-vs-obl-arg), [04. Auxiliaries (aux, aux:pass, aux:tense, aux:caus) & stale auxpass](/ud-structure/07-simple-clauses?id=q04-aux-and-modals), [05. Copula constructions (cop lemma inventory)](/ud-structure/07-simple-clauses?id=q05-copula-constructions), [06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)](/ud-structure/07-simple-clauses?id=q06-negation-polarity), [07. Pronominals & expletives (expl and expl:* subtypes)](/ud-structure/07-simple-clauses?id=q07-expletives-se)
- **Typological background (*Oxford Guide*):** [05. Verbal categories, auxiliaries, TMA & voice](/oxford-romance/phenomena/05-verbal-categories-tma-voice), [06. Negation, copula & existentials](/oxford-romance/phenomena/06-negation-copula-existentials)

## 2. Open Harmonization Issues & Draft Proposals

*(Click **Edit this page on GitHub ↗** in the top banner to draft proposals, add CoNLL-U examples, or leave `@Note<YourName>: ...` comments directly below any issue.)*

### 2.1 Indirect objects (`iobj` vs. `obl:arg`)

- **UD General baseline:** `iobj` for bare core recipient; `obl` / `obl:arg` for prepositional recipient
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.2 Copula inventory (`cop`)

- **UD General baseline:** Pure copula (`ESSE`, plus `STARE` where stage-level copula)
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.3 Modal verbs (`AUX` vs. `VERB`)

- **UD General baseline:** Language-specific; grammaticalized modals may be `AUX`
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.4 Tense/passive auxiliary subtypes

- **UD General baseline:** `aux` (tense) + `aux:pass` (passive)
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.5 Expletive / reflexive `SE` (`expl:*`)

- **UD General baseline:** `expl` (optional `expl:pv`, `expl:pass`, `expl:impers`)
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.6 Negation syntax & POS

- **UD General baseline:** `advmod` + `Polarity=Neg` (or `PART`)
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.7 Differential Object Marking (DOM)

- **UD General baseline:** `obj` + `case` dependent on animated direct object
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

## 3. Decision Log

| Issue | Status | Agreed Decision | Rationale / Reference | Date |
|---|---|---|---|---|
| Indirect objects (`iobj` vs. `obl:arg`) | `Open` | *TBD* | — | — |
| Copula inventory (`cop`) | `Open` | *TBD* | — | — |
| Modal verbs (`AUX` vs. `VERB`) | `Open` | *TBD* | — | — |
| Tense/passive auxiliary subtypes | `Open` | *TBD* | — | — |
| Expletive / reflexive `SE` (`expl:*`) | `Open` | *TBD* | — | — |
| Negation syntax & POS | `Open` | *TBD* | — | — |
| Differential Object Marking (DOM) | `Open` | *TBD* | — | — |

## 4. Team Discussion

Add discussion notes below using `@NoteLudovica:`, `@NoteSylvain:`, `@NoteBruno:`, `@NoteNatasha:`, `@NoteMadalina:`, `@NoteSantiago:`, or `@NoteAntoni:`.
