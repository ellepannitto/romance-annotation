# UD Romance Languages — Guideline Documentation Comparison Tables

Source: local files under `romance-docs/<code>/` (cloned from `UniversalDependencies/docs`, `pages-source` branch). Every claim below is sourced to a specific file, checked directly (not copied from the earlier web-research pass). Where a language's documentation says nothing on a topic, the cell says **"not documented"** — this does not mean the phenomenon doesn't occur in the language, only that the language-specific UD docs are silent on it.

Codes: ca=Catalan, fr=French, gl=Galician, it=Italian, lij=Ligurian, frm=Middle French, nap=Neapolitan, oc=Occitan, fro=Old French, pro=Old Occitan, pt=Portuguese, ro=Romanian, scn=Sicilian, es=Spanish.

---

## 0. Documentation coverage summary

| Language | .md files | Coverage tier | Notes |
|---|---|---|---|
| French (fr) | 106 | **Rich** | Full dep-index, feat-index, pos-index, dedicated tokenization.md, morphology.md, syntax.md |
| Italian (it) | 105 | **Rich** | Same structure as French; dedicated tokenization.md with explicit fused-word examples |
| Portuguese (pt) | 73 | **Rich** | Full dep/feat/pos indexes, syntax.md, introduction.md |
| Spanish (es) | 70 | **Rich** | Full dep/feat/pos indexes, morphology.md, introduction.md |
| Old French (fro) | 52 | **Moderate–rich** | Full pos/feat/dep indexes but feat-index has only one custom feature page (Morph.md); several composite-relation pages (obj-advneg, nsubj-advmod, etc.) unique to this variety |
| Romanian (ro) | 40 | **Moderate** | dep-index present, but no dedicated pos/ or feat-index directory structure — POS notes live only in index.md; several custom feature pages (Compound, PartType, Position, Strength, Variant) |
| Catalan (ca) | 7 | **Sparse (index-driven)** | No dep/ or feat/ directory; almost everything is in one long index.md; only a handful of pos/ pages exist |
| Sicilian (scn) | 7 | **Sparse** | A few dep/ pages (acl-relcl, aux-pass, ccomp-reported, det-poss, det-predet) and one feat/Clitic.md, rest in index.md |
| Galician (gl) | 4 | **Sparse** | index.md, introduction.md, tokenization.md, feat/Clitic.md only |
| Occitan (oc) | 4 | **Sparse** | index.md plus 3 dep/ pages (acl-relcl, aux-pass, discourse-enunc); explicitly a young/small documentation set |
| Old Occitan (pro) | 4 | **Sparse** | Same shape as Occitan; documents "Old Gascon" variant-specific `discourse:enunc` relation |
| Middle French (frm) | 5 | **Sparse** | index.md plus 4 narrow dep/ pages (case-det, cc-nc, obl-advmod, obl-mod); no pos/feat pages at all |
| Ligurian (lij) | 1 | **Essentially absent (single-file)** | Everything in one index.md; no dep/, feat/, or pos/ subpages, but that single page is fairly detailed |
| Neapolitan (nap) | 1 | **Essentially absent (single-file)** | Same shape as Ligurian |

Pattern: coverage tracks number of treebanks/maturity in UD, not language family sub-branch — the four "big" Gallo-/Ibero-/Italo-Romance languages with many treebanks (fr, it, pt, es) have full documentation trees; the small/single-treebank or historical varieties (lij, nap, oc, pro, frm, ca, scn, gl) rely almost entirely on one index.md page.

---

## 1. Clitic pronouns

| Language | POS tag | Attachment / analysis | Dedicated feature | Source |
|---|---|---|---|---|
| ca | PRON (clitic accusative/dative) | Fixed preverbal position with finite verbs (separate word); postverbal with imperative/infinitive/gerund (written as one multiword token, but treated as a separate syntactic word); clitic doubling → noun=`obj`, clitic=`expl` | Not documented as a separate feature | [`ca/index.md`](/languages/ca/) |
| fr | PRON | Clitic accusative object is `obj`; fixed preverbal position (except imperative); `iobj` used for pronominal indirect objects with no preposition | Not documented as a separate feature | [`fr/index.md`](/languages/fr/) |
| gl | PRON | Proclitic or enclitic; may stack (`dixéronvolo`); enclitics written attached to verb (differs from Portuguese spelling convention) | `Clitic=Yes` (used only in Galician-TreeGal) | [`gl/feat/Clitic.md`](/languages/gl/feat/Clitic), [`gl/index.md`](/languages/gl/) |
| it | PRON | Systematically split off from host verb at tokenization (`specializzarsi` → `specializzare si`) | `Clitic=Yes/(unset)` boolean feature on PRON | [`it/feat/Clitic.md`](/languages/it/feat/Clitic), [`it/tokenization.md`](/languages/it/tokenization) |
| lij | PRON (+ euphonic PART `l'`) | `iobj` reserved for dative clitic complements only; prepositional indirect objects are `obl` | Not documented as a separate feature | [`lij/index.md`](/languages/lij/) |
| frm | — | not documented | not documented | — |
| nap | PRON | Clitic pronouns and "partitive clitics" mentioned as multiword-token triggers | not documented | [`nap/index.md`](/languages/nap/) |
| oc | — | not documented | not documented | — |
| fro | PRON | Several composite relation subtypes encode contracted clitic+relation combos (`obj:advneg`, `nsubj:obj`, etc.) | Not documented as a separate feature | [`fro/index.md`](/languages/fro/) |
| pro | — | not documented | not documented | — |
| pt | PRON (listed: se, me, te, lhe) | Mesoclisis/enclisis split at tokenization (`contar-lhe-ei` → `contar`+`lhe`+`ei`) | Not documented as a separate feature | [`pt/pos/PRON.md`](/languages/pt/pos/PRON), [`pt/index.md`](/languages/pt/) |
| ro | PRON | Long/stressed ("Strong") vs. short/clitic ("Weak") forms; hyphenated contracted clitic forms flagged separately | `Strength=Strong/Weak`, `Variant=Short` (contracted written form) | [`ro/feat/Strength.md`](/languages/ro/feat/Strength), [`ro/feat/Variant.md`](/languages/ro/feat/Variant) |
| scn | PRON | Feature page exists but left essentially empty (no clitic pronoun list filled in) | `Clitic=Yes` (boolean, page has no examples) | [`scn/feat/Clitic.md`](/languages/scn/feat/Clitic) |
| es | PRON | Same accusative-clitic fixed-position analysis as Catalan; clitic doubling for datives → full nominal=`obl:arg`, clitic=`expl`; *leísmo* explicitly discussed | Not documented as a separate feature | [`es/index.md`](/languages/es/) |

**Cross-language note:** it, gl, and scn are the only three languages that formalize clitic-hood as a morphological feature (`Clitic=Yes` on PRON); ro instead encodes the same distinction under `Strength`. ca, fr, es, lij, pt, fro, nap describe clitic behavior only in prose/relation choice, with no dedicated feature.

---

## 2. Auxiliary verbs / compound tense constructions

| Language | AUX inventory documented | Tense/passive/modal split | Source |
|---|---|---|---|
| ca | *ser*, *estar* (copula), *ser* (passive), *estar* (progressive), *haver* (perfect) | Explicit tense/passive/progressive/copula split | [`ca/index.md`](/languages/ca/) |
| fr | *être*, *avoir*, *faire*, *refaire* — "just three main auxiliary verbs" per corpus statistics, 5 lemmas across all corpora | copula+tense+passive (être), tense (avoir), causative (faire/refaire) | [`fr/pos/AUX_.md`](/languages/fr/pos/AUX_), [`fr/index.md`](/languages/fr/) |
| gl | *ser*, *estar* (copula) + periphrastic/modal auxiliaries (e.g. *poderían*) | Copula vs. periphrastic, not fully enumerated | [`gl/index.md`](/languages/gl/) |
| it | Divided into tense/passive/modal; modals explicitly treated as AUX per UD guidelines (*potere*, *dovere*) | Explicit 3-way split | [`it/pos/AUX_.md`](/languages/it/pos/AUX_) |
| lij | *Ëse*/*stâ* (copula), *stâ*/*vegnî* (passive), *Ëse*/*avei* (tense), *dovei/poei/savei/voei* (modals) | Explicit 4-way split, most granular of the sparse-doc languages | [`lij/index.md`](/languages/lij/) |
| frm | not documented (only VerbForm/Person/Number annotation conventions given, no AUX lemma list) | not documented | [`frm/index.md`](/languages/frm/) |
| nap | *essĕ* (copula+tense), *avé* (tense/perfective), progressive periphrasis (*stonghĕ venennĕ*) | copula/tense/progressive split | [`nap/index.md`](/languages/nap/) |
| oc | not documented in index.md directly (see pro, its closest documented relative) | not documented | — |
| fro | Generic UD definition only quoted; no language-specific AUX lemma list in index.md | not documented beyond generic definition | [`fro/pos/AUX_.md`](/languages/fro/pos/AUX_) |
| pro | *aver*, *èser*/*esser* — "only" these two considered auxiliaries; *èser* doubles as passive auxiliary and copula | 2-way (copula/passive vs. tense), explicitly restrictive ("only") | [`pro/index.md`](/languages/pro/) |
| pt | *ir* (tense, futuro perifrástico), *poder/dever/continuar* (modal+infinitive), *ser/ter/ir* (passive) | Explicit 3-way split | [`pt/pos/AUX_.md`](/languages/pt/pos/AUX_) |
| ro | Generic definition given; passive auxiliary explicitly uses **non-standard label `auxpass`** (not `aux:pass`) as an explicit exception | Explicitly flagged deviation in labeling convention | `ro/pos/AUX_.md` |
| scn | *essiri* (copula), *avíri* (only compound-tense auxiliary), *putiri/vuliri/sapiri/duviri* (modals), *essiri* (passive), *stari*+gerund (progressive) | Explicit 4-way split, richest prose description among sparse-doc languages | [`scn/index.md`](/languages/scn/) |
| es | *ser*/*estar* (copula), *haber* (perfect), modals (*poder*, *deber*); explicit note that a verb keeping semantic content (*coser* "to sew") stays VERB, not AUX | Explicit copula/perfect/modal split with a worked negative example | [`es/pos/AUX_.md`](/languages/es/pos/AUX_) |

**Cross-language note:** Romanian's documentation flags its own naming deviation (`auxpass` label instead of the `aux:pass` subtype convention used elsewhere) — worth verifying against actual treebank data in the second phase of this review. Ligurian and Sicilian, despite minimal file counts, have the most granular prose AUX taxonomies of the sparse-documentation group.

---

## 3. Copula constructions

| Language | Copula verb(s) | Notes on scope/restriction | Source |
|---|---|---|---|
| ca | *ser*, *estar* | Used in equational, attributional, locative, possessive, benefactory non-verbal clauses; verbs traditionally called copulas but not fitting UD's narrow definition become `xcomp`-taking main verbs instead | [`ca/index.md`](/languages/ca/) |
| fr | *être* | Same lemma triples as tense/passive auxiliary | [`fr/pos/AUX_.md`](/languages/fr/pos/AUX_) |
| gl | *ser*, *estar* | AUX tagged "when they behave as copula" | [`gl/index.md`](/languages/gl/) |
| it | (VA tag mentioned: "Auxiliary verb, copula") | Not detailed with lemma list in reviewed files | [`it/pos/AUX_.md`](/languages/it/pos/AUX_) |
| lij | *Ëse*, *stâ* | Both function as copulas | [`lij/index.md`](/languages/lij/) |
| frm | not documented | not documented | — |
| nap | *essĕ* | Also functions as tense auxiliary | [`nap/index.md`](/languages/nap/) |
| oc | not documented | not documented | — |
| fro | not documented (generic `cop` relation page exists but not read for lemma specifics) | [`fro/dep/cop.md`](/languages/fro/dep/cop) exists | [`fro/dep/cop.md`](/languages/fro/dep/cop) |
| pro | *èser*/*esser* | Doubles as passive auxiliary too | [`pro/index.md`](/languages/pro/) |
| pt | (cop.md page exists) | not deeply excerpted here | [`pt/dep/cop.md`](/languages/pt/dep/cop) |
| ro | (cop.md page exists) | not deeply excerpted here | [`ro/dep/cop.md`](/languages/ro/dep/cop) |
| scn | *essiri* | Also compound-tense/passive functions overlap on same lemma | [`scn/index.md`](/languages/scn/) |
| es | *ser*, *estar* | Only these two verbs "have the copula status" — explicitly narrows traditional grammar's broader pseudo-copula class | [`es/index.md`](/languages/es/) |

**Cross-language note:** Ibero-Romance (ca, es) explicitly documents the UD-vs-traditional-grammar narrowing of "copula" (rejecting pseudo-copulas); Italo-Romance/Gallo-Romance docs state the copula lemma(s) without discussing this boundary explicitly in the files reviewed.

---

## 4. Negation

| Language | Negative marker(s) | POS / feature treatment | Source |
|---|---|---|---|
| ca | *no* | `Polarity=Neg` (only value used); *mai* "never" is ADV | [`ca/index.md`](/languages/ca/), [`ca/pos/ADV.md`](/languages/ca/pos/ADV) |
| fr | *ne, pas, plus, jamais* | `Polarity=Neg`; **exception**: `ne` is tagged PART only in UD_French-ParTUT (and rarely UD_French-FTB) — ADV elsewhere | [`fr/index.md`](/languages/fr/), [`fr/pos/PART.md`](/languages/fr/pos/PART) |
| gl | — | not documented | — |
| it | *non* | `advmod:neg` relation subtype used for adverbal negative modifiers | [`it/dep/advmod-neg.md`](/languages/it/dep/advmod-neg) |
| lij | *nisciun* etc. | Only mentioned as example of negative DET-tagged word | [`lij/index.md`](/languages/lij/) |
| frm | — | not documented | — |
| nap | — | not documented explicitly | — |
| oc | — | not documented | — |
| fro | *ne* | Composite relation subtype `obj:advneg` (contraction of negation+object) documented | [`fro/index.md`](/languages/fro/), [`fro/dep/obj-advneg.md`](/languages/fro/dep/obj-advneg) |
| pro | — | not documented | — |
| pt | *não, nem* (predicative, PART); *nunca, jamais, sem* (ADV) | Explicit POS split: predicative negators = PART, negative adverbs = ADV | [`pt/pos/PART.md`](/languages/pt/pos/PART), [`pt/pos/ADV.md`](/languages/pt/pos/ADV) |
| ro | *nu* (particle), *nici* (ADV), *ne-* (morpheme, nonstandard treebank) | `Polarity=Pos/Neg` on VERB/AUX/ADJ/ADV; explicitly **not** used on pronouns/determiners — those instead use `PronType=Neg` | [`ro/index.md`](/languages/ro/) |
| scn | — | not documented | — |
| es | *no* | `Polarity=Neg` (only value used); separately, bare negative answers may be ADV or PART **without** `Polarity=Neg`, varying by treebank | [`es/index.md`](/languages/es/), [`es/feat/Polarity.md`](/languages/es/feat/Polarity) |

**Cross-language note:** ca, fr, es converge on `Polarity=Neg` as the feature of choice. French is the only language whose docs flag an explicit **cross-treebank POS inconsistency** for the same negator (`ne` as PART in 1 of ~7 treebanks, ADV elsewhere) — a documented internal deviation, not just a cross-language one. Romanian is the only language documenting a POS-conditioned feature split (`Polarity` for gradable categories vs. `PronType=Neg` for pronominal negatives).

---

## 5. Preposition+article contractions / other fusional tokenization

| Language | Contraction handling | Example | Source |
|---|---|---|---|
| ca | Split into two syntactic words (multiword token) | *al = a + el*, *del = de + el* | [`ca/index.md`](/languages/ca/) |
| fr | Split per universal guidelines; some forms ambiguous and only conditionally split | *au → à + le*; *du, des* ambiguous | [`fr/tokenization.md`](/languages/fr/tokenization), [`fr/index.md`](/languages/fr/) |
| gl | Split into multiword tokens; explicitly flags real-word ambiguity | *ao=a+o*, *polo=por+o*; *dese* ambiguous between verb form and contraction | [`gl/index.md`](/languages/gl/) |
| it | Split ("fused words"); treebank has **no multiword tokens at all** — fusion handled entirely as fused single-token splitting | *della = di + la*, *all' = a + l'* | [`it/tokenization.md`](/languages/it/tokenization) |
| lij | Split into multiword tokens | *inta = inte + a*, *do = de + o* | [`lij/index.md`](/languages/lij/) |
| frm | not documented | — | — |
| nap | Split, tagged ADP+DET | (pattern only, no worked example beyond general statement) | [`nap/index.md`](/languages/nap/) |
| oc | Split per UD guidelines | *dau = de+lo*, *als = a+los*, *pel = per+lo* | [`oc/index.md`](/languages/oc/) |
| fro | Contractions currently kept as **single words**, not split — explicitly noted as likely to change in future, with composite relation subtypes used to compensate | *sin = si+en* | [`fro/index.md`](/languages/fro/) |
| pro | Split into multiword tokens | *del = de+lo*, *dels = de+los* | [`pro/index.md`](/languages/pro/) |
| pt | Split; contractions described as "ubiquitous, from verbs to prepositions"; hyphenated compounds under review for splitting | *do=de+o*, *no=em+o*; also mesoclisis/enclisis splitting | [`pt/index.md`](/languages/pt/) |
| ro | not documented (Romanian's definite article is an enclitic suffix, not a separate preposition+article contraction — consistent with the absence of this topic in its docs) | — | — |
| scn | Split into multiword tokens, including clitic+clitic and clitic+pronoun fusions | *ôn=a+nu*, *mâ=mi+la*, *dimmillu=di+mi+lu* | [`scn/index.md`](/languages/scn/) |
| es | Split into multiword tokens | *al=a+el*, *del=de+el* | [`es/index.md`](/languages/es/) |

**Cross-language note:** Old French is the clear outlier — it is the only variety whose docs explicitly say contraction-splitting is **not** currently done (kept as single fused words), with a compensating apparatus of ~7 composite relation subtypes (`case:det`, `nsubj:obj`, `obj:advmod`, etc.) invented specifically to encode the un-split fusion syntactically. Every other documented language performs the split. Romanian's silence is explainable structurally (no preposition+article contraction exists there) rather than a documentation gap.

---

## 6. Multiword expressions / fixed expressions (`fixed` relation)

| Language | Dedicated `fixed` documentation? | Notes | Source |
|---|---|---|---|
| ca | No dedicated page; no discussion found of the `fixed` relation specifically | not documented | — |
| fr | Yes | Distinguishes `fixed` from `flat`/`compound`; notes *il y a* has two readings (regular vs. frozen adposition-like) | [`fr/dep/fixed.md`](/languages/fr/dep/fixed) |
| gl | not documented | — | — |
| it | Yes | Redirects from legacy `mwe` page; typically adverbial+preposition combos (*a*, *di*) | [`it/dep/fixed.md`](/languages/it/dep/fixed) |
| lij | not documented | — | — |
| frm | not documented | — | — |
| nap | not documented | — | — |
| oc | not documented | — | — |
| fro | not documented (no `fixed.md` file) | — | — |
| pro | not documented | — | — |
| pt | Yes | Explicitly scoped against Sag et al.'s "fixed expressions" category, excluding anything covered by `flat`/`compound` | [`pt/dep/fixed.md`](/languages/pt/dep/fixed) |
| ro | not documented (no `fixed.md` file) | — | — |
| scn | not documented | — | — |
| es | not documented (no `fixed.md` file; only incidental, unrelated uses of the word "fixed" in prose) | — | — |

**Cross-language note:** Only the three richest-documented languages (fr, it, pt) have a dedicated `fixed` relation page at all. This is a documentation-depth artifact rather than evidence that other Romance languages lack fixed MWEs — but it means any cross-language comparison of MWE annotation practice cannot rely on the docs alone for 11 of 14 varieties and would need direct treebank inspection.

---

## 7. Indirect objects / dative arguments (`iobj` vs. `obl:arg`)

| Language | Relation used for recipient/beneficiary | Explicit rationale given | Source |
|---|---|---|---|
| ca | `obl:arg` — **`iobj` explicitly said to have "no use in Catalan"** | Recipients are oblique-marked (preposition or dative clitic), not core arguments in UD terms; clitic doubling → nominal=`obl:arg`, clitic=`expl` | [`ca/index.md`](/languages/ca/) |
| fr | `iobj` — used directly, but **only** for pronominal indirect objects with no preposition | Prepositional recipients are `obl`, not `iobj` | [`fr/index.md`](/languages/fr/) |
| gl | not documented explicitly (no `iobj.md`, no index.md discussion found) | — | — |
| it | `iobj` — used directly for dative clitic pronouns only; prepositional realizations are `obl` | Explicit worked examples (*Le regalò...*, *Mi pare che...*) | [`it/dep/iobj.md`](/languages/it/dep/iobj) |
| lij | `iobj` — restricted **only** to dative pronominal clitics; prepositional phrases are `obl` | Same restrictive pattern as Italian, stated explicitly | [`lij/index.md`](/languages/lij/) |
| frm | not documented | — | — |
| nap | not documented | — | — |
| oc | not documented | — | — |
| fro | `iobj` — used for any core-argument nominal that is neither subject nor object (broader, more traditional definition; not clitic-restricted) | Worked CoNLL-U example with a full NP as `iobj`, not just a clitic | [`fro/dep/iobj.md`](/languages/fro/dep/iobj) |
| pro | not documented (no `iobj.md`) | — | — |
| pt | `iobj` — used broadly, including with a full nominal (not clitic-restricted); explicit note that with only one object, `obj` is used regardless of semantic role | Detailed worked contrast (*ensinar* with subject-matter object vs. recipient object) | [`pt/dep/iobj.md`](/languages/pt/dep/iobj) |
| ro | `iobj` — used broadly for recipient/addressee/beneficiary, **and** extended to the +Animate direct object of double-accusative verbs (non-standard extension) | Explicit worked examples, including the double-accusative case | [`ro/dep/iobj.md`](/languages/ro/dep/iobj) |
| scn | not documented (no `iobj.md`) | — | — |
| es | `obl:arg` — **`iobj` explicitly said to have "no use in Spanish"**; `iobj` only appears in code-switched English text | Nearly identical rationale/wording to Catalan; clitic doubling → nominal=`obl:arg`, clitic=`expl` | [`es/dep/iobj.md`](/languages/es/dep/iobj) |

**Cross-language note — this confirms the known split directly from primary sources:** Ibero-Romance (ca, es) **excludes** `iobj` entirely in favor of `obl:arg`, using near-identical wording across both languages' docs (likely written by the same contributor/pass). Italo-Romance (it, lij) **keeps** `iobj` but restricts it narrowly to dative clitic pronouns. Gallo-Romance/Old Romance (fro, pt) and Romanian use `iobj` in the **broader**, non-clitic-restricted sense, including for full nominal phrases — the most permissive interpretation of the three patterns. This is a genuine three-way analytical split, not just a documentation-depth difference, and is a strong candidate for phase-2 treebank verification.

---

## 8. Relative clauses / relative pronouns (`acl:relcl`)

| Language | `acl:relcl` documented? | Relative markers noted | Source |
|---|---|---|---|
| ca | Yes (in index.md, not a dedicated page) | *que* (relative pronoun, not a subordinating conjunction in this use) | [`ca/index.md`](/languages/ca/) |
| fr | Yes, dedicated page | *qui* | [`fr/dep/acl-relcl.md`](/languages/fr/dep/acl-relcl) |
| gl | not documented | — | — |
| it | Yes, dedicated page | Relative pronoun (*il quale*, *cui*), relative conjunction (*che*), or relative adverb (*dove*) — 3-way marker typology | [`it/dep/acl-relcl.md`](/languages/it/dep/acl-relcl) |
| lij | Listed as a used subtype, no dedicated page | not detailed | [`lij/index.md`](/languages/lij/) |
| frm | not documented | — | — |
| nap | not documented | — | — |
| oc | Yes, dedicated page (restricted to one treebank) | Used specifically in **UD_Occitan-CorAG** (Old Gascon) | [`oc/dep/acl-relcl.md`](/languages/oc/dep/acl-relcl) |
| fro | not documented (no dedicated page found among reviewed files) | — | — |
| pro | Yes, dedicated page (same text as oc's page — cross-listed Old Gascon variant) | Same CorAG-specific scope as Occitan's page | [`pro/dep/acl-relcl.md`](/languages/pro/dep/acl-relcl) |
| pt | Yes, dedicated page | Finite relative clauses only | [`pt/dep/acl-relcl.md`](/languages/pt/dep/acl-relcl) |
| ro | not documented (no dedicated page found among reviewed files) | — | — |
| scn | Yes, dedicated page | Relative pronoun / relative conjunction / adverb — same 3-way typology as Italian (near-identical wording) | [`scn/dep/acl-relcl.md`](/languages/scn/dep/acl-relcl) |
| es | Listed as a used subtype, no dedicated page | not detailed beyond the listing | [`ca/index.md`](/languages/ca/)-style listing (es equivalent found only as a bare listing) | 

**Cross-language note:** Sicilian's `acl:relcl` page is near-verbatim identical to Italian's (expected, given Sicilian's documentation was likely modeled directly on Italian's). Occitan and Old Occitan share the *same* page content, both scoped to the single treebank UD_Occitan-CorAG (Old Gascon) — meaning modern Occitan's own relative-clause behavior is **not actually documented** despite the page nominally existing under `oc/`.

---

## 9. Other explicitly flagged language-specific deviations from universal UD guidelines

| Language | Deviation | Source |
|---|---|---|
| fr | `ne` tagged PART only in 1 of ~7 treebanks (ParTUT), ADV elsewhere — explicit cross-treebank inconsistency flagged in the docs themselves, with a live Grew-match query link | [`fr/pos/PART.md`](/languages/fr/pos/PART), [`fr/index.md`](/languages/fr/) |
| gl | `PART` tag "only used in the Galician treebank" (i.e., not in Galician-TreeGal/PUD); `Clitic` feature and several relation subtypes (`aux:pass`, `flat:name`, `flat:foreign`, `nsubj:pass`) explicitly noted as used "currently only in the Galician-TreeGal and Galician-PUD treebanks" | [`gl/index.md`](/languages/gl/) |
| it | Modal verbs explicitly handled as AUX "following the UD guidelines" (called out as a deliberate guideline-compliant choice, not a deviation) | [`it/pos/AUX_.md`](/languages/it/pos/AUX_) |
| ro | Passive auxiliary relation uses non-standard label `auxpass` instead of `aux:pass` — explicitly called an "exception" in the docs | `ro/pos/AUX_.md` |
| ro | `Polarity` feature deliberately withheld from pronouns/determiners in favor of `PronType=Neg` | [`ro/index.md`](/languages/ro/) |
| es / ca | Both explicitly override the traditional-grammar term "indirect object": docs state in near-identical language that `iobj` "has no use" in the language | [`es/dep/iobj.md`](/languages/es/dep/iobj), [`ca/index.md`](/languages/ca/) |
| pro | Old Gascon-specific `discourse:enunc` relation invented for an enunciative particle *que*, explicitly marked as not part of the universal relation set | [`pro/index.md`](/languages/pro/) |
| fro | Multiple non-standard composite relation subtypes (`obj:advneg`, `nsubj:obj`, `case:det`, `cc:nc`, `mark:advmod`, `obl:advmod`, `advmod:obl`, `nsubj:advmod`, `obj:advmod`, `obj:obl`) invented to compensate for not splitting fused word forms | [`fro/index.md`](/languages/fro/) |

---

## Summary of the strongest cross-language disagreements found (candidates for treebank-adherence checking in phase 2)

1. **`iobj` vs `obl:arg` for recipients** — three-way split: Ibero-Romance excludes `iobj` (ca, es) / Italo-Romance restricts it to clitics (it, lij) / Gallo-Romance & Romanian use it broadly (fro, pt, ro).
2. **Contraction splitting at tokenization** — universal except Old French, which explicitly keeps fused forms unsplit and compensates with composite relation labels.
3. **`Clitic` as a formal feature** — only it, gl, scn declare it; ro uses `Strength` instead; everyone else leaves it undeclared.
4. **Within-language POS inconsistency for negation** — French's `ne` is PART in only 1 of ~7 treebanks.
5. **AUX label for passive** — Romanian's docs claim a non-standard `auxpass` label where the rest of UD (and presumably Romanian's own treebanks) would use `aux:pass`; this specific claim needs direct CoNLL-U verification since it looks like it may describe UD v1-era practice rather than current v2 annotation.

*(Point 5 is flagged as uncertain rather than confirmed — the `ro/pos/AUX_.md` page's wording reads as it could be describing a historical/v1 convention. This should be checked against actual current Romanian treebank files before being reported as a live deviation.)*
