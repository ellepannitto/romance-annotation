<details id="q11-relative-clauses" class="ud-texts-box grew-query-box">
<summary><strong>11. Relative clauses (<code>acl:relcl</code> &amp; <code>*:relcl</code> extensions)</strong> — 4 patterns · 60,928 matches in 12/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q11-relative-clauses.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q11-relative-clauses.csv)

Checks universal `acl:relcl` adoption (including `oc-TTB` = 0 vs. `pro-CorAG`/`pro-CronOc`) and Italian/Ligurian extensions (`advcl:relcl`, `ccomp:relcl`, `csubj:relcl`).

### Grew Queries

#### 1. `acl:relcl`

```text
pattern { N -[acl:relcl]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bacl%3Arelcl%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `advcl:relcl`

```text
pattern { X -[advcl:relcl]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Badvcl%3Arelcl%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `ccomp:relcl`

```text
pattern { X -[ccomp:relcl]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bccomp%3Arelcl%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `csubj:relcl`

```text
pattern { X -[csubj:relcl]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bcsubj%3Arelcl%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `acl:relcl` | `advcl:relcl` | `ccomp:relcl` | `csubj:relcl` | Top `V.upos` (`acl:relcl`) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **7,966** | 0 | 0 | 0 | `VERB` (7,449), `ADJ` (223), `NOUN` (209), `AUX` (37), `PROPN` (14) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **13,444** | 0 | 0 | 0 | `VERB` (12,519), `NOUN` (398), `ADJ` (370), `PRON` (51), `AUX` (40) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **6,121** | 0 | 0 | 0 | `VERB` (5,535), `NOUN` (248), `ADJ` (219), `PRON` (67), `ADV` (15) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **57** | 0 | 0 | 0 | `VERB` (54), `ADJ` (1), `PROPN` (1), `NOUN` (1) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **12,780** | **125** | 0 | 0 | `VERB` (11,797), `ADJ` (409), `NOUN` (355), `PRON` (78), `ADV` (49) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **11,885** | 0 | 0 | 0 | `VERB` (11,019), `NOUN` (398), `ADJ` (333), `PRON` (73), `PROPN` (27) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | 0 | 0 | 0 | 0 | — |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **103** | **1** | 0 | 0 | `VERB` (85), `ADJ` (8), `PRON` (4), `NOUN` (4), `PROPN` (1) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | 0 | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **87** | 0 | 0 | 0 | `VERB` (81), `ADJ` (3), `NOUN` (2), `AUX` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **132** | 0 | 0 | 0 | `VERB` (118), `NOUN` (4), `ADJ` (4), `PRON` (3), `AUX` (2) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **3,798** | 0 | 0 | 0 | `VERB` (3,515), `ADJ` (161), `NOUN` (97), `AUX` (11), `PROPN` (6) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **3,039** | **38** | 0 | 0 | `VERB` (2,751), `ADJ` (124), `NOUN` (120), `AUX` (17), `PRON` (13) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **1,516** | 0 | 0 | 0 | `VERB` (1,414), `NOUN` (51), `ADJ` (29), `PRON` (10), `ADV` (10) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **60,928** | **164** | **0** | **0** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q11-relative-clauses.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q11-relative-clauses.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>acl:relcl</code></th>
<th class="lang-ud"><code>advcl:relcl</code></th>
<th class="lang-ud"><code>ccomp:relcl</code></th>
<th class="lang-ud"><code>csubj:relcl</code></th>
<th class="lang-ud">Top <code>V.upos</code> (<code>acl:relcl</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>7,966</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>VERB</code> (7,449), <code>ADJ</code> (223), <code>NOUN</code> (209), <code>AUX</code> (37)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>3,240</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (2,950), <code>NOUN</code> (129), <code>ADJ</code> (107), <code>PRON</code> (30)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>861</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (805), <code>NOUN</code> (32), <code>ADJ</code> (23), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>520</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (472), <code>NOUN</code> (27), <code>ADJ</code> (16), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>311</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (268), <code>ADJ</code> (17), <code>NOUN</code> (8), <code>PRON</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>509</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (432), <code>ADJ</code> (29), <code>NOUN</code> (21), <code>PRON</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>301</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (256), <code>NOUN</code> (23), <code>ADJ</code> (14), <code>PRON</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>227</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (217), <code>ADJ</code> (9), <code>PROPN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>77</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (71), <code>NOUN</code> (4), <code>ADJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>75</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (64), <code>NOUN</code> (4), <code>PRON</code> (3), <code>ADJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>121</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>VERB</code> (112), <code>NOUN</code> (5), <code>ADJ</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>2,918</strong></td>
<td class="lang-frm"><strong>38</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>VERB</code> (2,639), <code>ADJ</code> (120), <code>NOUN</code> (115), <code>AUX</code> (17)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>251</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>VERB</code> (241), <code>NOUN</code> (5), <code>ADJ</code> (4), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>3,547</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>VERB</code> (3,274), <code>ADJ</code> (157), <code>NOUN</code> (92), <code>AUX</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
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
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>57</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>VERB</code> (54), <code>ADJ</code> (1), <code>PROPN</code> (1), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>3,173</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (2,996), <code>ADJ</code> (83), <code>NOUN</code> (77), <code>PRON</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>2,993</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (2,760), <code>ADJ</code> (111), <code>NOUN</code> (93), <code>PRON</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>3,250</strong></td>
<td class="lang-it"><strong>119</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (2,948), <code>ADJ</code> (125), <code>NOUN</code> (86), <code>ADV</code> (34)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>349</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (293), <code>NOUN</code> (19), <code>ADJ</code> (14), <code>PROPN</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>83</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (81), <code>NOUN</code> (1), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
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
<td class="lang-it"><strong>531</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (497), <code>NOUN</code> (16), <code>ADJ</code> (13), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>207</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (195), <code>NOUN</code> (5), <code>PRON</code> (4), <code>AUX</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>846</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (791), <code>ADJ</code> (16), <code>AUX</code> (9), <code>NOUN</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>241</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (213), <code>ADJ</code> (13), <code>NOUN</code> (11), <code>PROPN</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>1,107</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (1,023), <code>NOUN</code> (39), <code>ADJ</code> (33), <code>PRON</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>103</strong></td>
<td class="lang-lij"><strong>1</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>VERB</code> (85), <code>ADJ</code> (8), <code>PRON</code> (4), <code>NOUN</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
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
<td class="lang-pro"><strong>402</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>VERB</code> (365), <code>NOUN</code> (21), <code>ADJ</code> (7), <code>PRON</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>1,114</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>VERB</code> (1,049), <code>NOUN</code> (30), <code>ADJ</code> (22), <code>ADV</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>2,745</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (2,539), <code>ADJ</code> (100), <code>NOUN</code> (70), <code>PRON</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>3,241</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (3,081), <code>NOUN</code> (108), <code>PRON</code> (20), <code>ADJ</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>233</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (216), <code>ADJ</code> (8), <code>NOUN</code> (7), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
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
<td class="lang-pt"><strong>2,112</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (1,922), <code>ADJ</code> (100), <code>NOUN</code> (84), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>1,907</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (1,744), <code>NOUN</code> (78), <code>ADJ</code> (56), <code>PRON</code> (17)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>977</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (906), <code>NOUN</code> (33), <code>ADJ</code> (29), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>248</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (219), <code>NOUN</code> (11), <code>ADJ</code> (8), <code>PRON</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>134</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (123), <code>ADJ</code> (5), <code>PRON</code> (4), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>288</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (269), <code>ADJ</code> (8), <code>NOUN</code> (5), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro">0</td>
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
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>87</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>VERB</code> (81), <code>ADJ</code> (3), <code>NOUN</code> (2), <code>AUX</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>132</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>VERB</code> (118), <code>NOUN</code> (4), <code>ADJ</code> (4), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>7,874</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (7,296), <code>ADJ</code> (240), <code>NOUN</code> (236), <code>AUX</code> (36)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>5,292</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (4,959), <code>NOUN</code> (156), <code>ADJ</code> (124), <code>PRON</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>244</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (233), <code>ADJ</code> (5), <code>NOUN</code> (4), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>34</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (31), <code>NOUN</code> (2), <code>ADJ</code> (1)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (12 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s9`): Un d' aquests casos ha estat el de els **Armats** de Manresa , que van **utilitzar** el Palau Firal durant 11 dies per a els assajos .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s1`): … por sus detractores de incontinencia verbal , enmudeció desde el **momento** en el que el Tribunal Supremo de Justicia ( TSJ ) **decidió** suspender temporalmente los …
- **`fr-GSD`** (`fr-ud-dev_00004`): L' « oasis de vie » , dans un **milieu** où **règne** l' obscurité totale et une pression hydrostatique importante , est riche et varié …
- **`gl-CTG`** (`dev-6`): As **situacións** de pobreza severa _ en as que as persoas **viven** a a marxe de a …
- **`it-ISDT`** (`isst_tanl-124`): Tutti gli esseri umani sanno di poter essere più di **ciò** che **sono** .
- **`pt-Bosque`** (`CF877-2`): Vera Lúcia Barbosa , 40 , morreu em a última quarta presa por o cinto de segurança a o **carro** em que **estava** , que caiu em o rio Tietê .
- **`lij-GLT`** (`bdl-c00-p003-s001`): Graçie de i **çetroin** , che me son **arrivæ** ; m' é arrivou ascì a vòstra lettia de a …
- **`sc-ContSar`** (`casteddu-wiki-2`): Tenit assumancu 150.000 abitadoris , intamis chi sa **Cittadi** Metropolitana sua ( chi **abarcat** is comunus de Su Masi , Assèmini , Cabuderra , …
- **`scn-STB`** (`amarasapi_1`): « Amara a mia , a stu Zuccu , e a **cu'** mi cci **purtau** ! » , arripitiva 'n sichitanza Nardu .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): Premierement , l' en doit savoir que un **homme** qui **achate** terre la puet donner a qui que il veut dedens l' an et …
- **`frm-ALTM`** (`1425_Style_1_1_1_1_1`): … Eglise de la paroisse ne les jours de toutes les **festes** que la court de l' église **cesse** , ne les vacacions de messions et l' …
- **`pro-CronOc`** (`13th_Lagrasse_1230`): Per estiers cresatz que Karles ha donada Narbona ad .I. **N'** Aymeric que **es** de los pus nobles baros de Franssa e de los pus pros segon que ey ausit comtar .

</details>

</details>
