# 1.1. Tokenization and word segmentation — Romance Unified Draft

[← Incubator Overview](/incubator/) · [Compare Existing Romance Docs](/ud-structure/01-tokenization) · [UD General Guideline ↗](https://universaldependencies.org/u/overview/tokenization.html)

> **Status:** `Open` · **UD Group:** Basic principles · **Lead / Reviewers:** *TBD*

## 1. Reference & Empirical Links

- **UD General baseline:** UD adopts a **lexicalist** notion of syntactic word distinct from orthographic tokens. Multi-word tokens (`i-j` lines in CoNLL-U) split clitics and morphophonological contractions (e.g. preposition + article fusions) into separate syntactic words; words with spaces are allowed only for closed classes such as formatted numbers.
- **Cross-Romance documentation comparison:** [1.1. Tokenization and word segmentation](/ud-structure/01-tokenization)
- **Empirical 51-treebank tokenization audit & issue draft:** [1.1. Tokenization & Sentence-Splitting Audit](/ud-structure/audits/01-tokenization) · [MWT Action Plan & Literature](/ud-structure/audits/01-tokenization-mwt-plan)
- **Empirical Grew query results (51 treebanks):** [16. Foreign expressions, typos & spoken disfluencies](/ud-structure/05-typos?id=q16-foreign-and-typos), [18. Regional, historical & morphological extensions (case:det, cc:nc, discourse:enunc, obl:pmod, Aspect, Voice, Polite)](/ud-structure/14-syntactic-relations?id=q18-regional-and-historical-extensions)
- **Typological background (*Oxford Guide*):** [03. Tonic & clitic pronouns](/oxford-romance/phenomena/03-pronouns-and-clitics)

## 2. Open Harmonization Issues & Draft Proposals

*(Click **Edit this page on GitHub ↗** in the top banner to draft proposals, add CoNLL-U examples, or leave `@Note<YourName>: ...` comments directly below any issue.)*

### 2.1 Preposition + article contractions (MWT)

- **UD General baseline:** Split via MWT (`ADP` + `DET`)
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.2 Verb + enclitic / mesoclitic pronouns (MWT)

- **UD General baseline:** Split clitics off host verb via MWT
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.3 Apostrophes (elision / apheresis / apocope)

- **UD General baseline:** Language-specific; separate syntactic words
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.4 Sentence segmentation policy

- **UD General baseline:** Standard orthographic sentences
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

### 2.5 Dedicated `tokenization.md` & doc accuracy

- **UD General baseline:** Dedicated `u/overview/tokenization.html`
- **Proposed pan-Romance rule:** *TBD*
- **Motivated language-specific exceptions:** *TBD*
- **Examples:** *TBD*

## 3. Decision Log

| Issue | Status | Agreed Decision | Rationale / Reference | Date |
|---|---|---|---|---|
| Preposition + article contractions (MWT) | `Open` | *TBD* | — | — |
| Verb + enclitic / mesoclitic pronouns (MWT) | `Open` | *TBD* | — | — |
| Apostrophes (elision / apheresis / apocope) | `Open` | *TBD* | — | — |
| Sentence segmentation policy | `Open` | *TBD* | — | — |
| Dedicated `tokenization.md` & doc accuracy | `Open` | *TBD* | — | — |

## 4. Team Discussion

Add discussion notes below using `@NoteLudovica:`, `@NoteSylvain:`, `@NoteBruno:`, `@NoteNatasha:`, `@NoteMadalina:`, `@NoteSantiago:`, or `@NoteAntoni:`.
