<details id="q14-xcomp-vs-advcl" class="ud-texts-box grew-query-box">
<summary><strong>14. Subordination: <code>xcomp</code> vs. <code>advcl</code>, <code>advcl:pred</code>, and <code>acl:inf</code></strong> — 4 patterns · 61,884 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q14-xcomp-vs-advcl.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q14-xcomp-vs-advcl.csv)

Compares `xcomp` vs. `advcl` frequencies and dependent UPOS distributions (plus `advcl:pred` and `acl:inf`) to spot cross-treebank divergence in control infinitives and secondary predicates.

### Grew Queries

#### 1. `xcomp`

```text
pattern { V -[xcomp]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bxcomp%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `advcl`

```text
pattern { V -[advcl]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Badvcl%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `advcl:pred`

```text
pattern { V -[advcl:pred]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Badvcl%3Apred%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `acl:inf`

```text
pattern { N -[acl:inf]-> V }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bacl%3Ainf%5D-%3E%20V%20%7D&clust1_key=V.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `xcomp` | `advcl` | `advcl:pred` | `acl:inf` | Top `X.upos` (`xcomp`) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **4,567** | **6,918** | 0 | 0 | `VERB` (3,518), `ADJ` (825), `NOUN` (143), `DET` (24), `AUX` (19) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **9,010** | **16,807** | 0 | 0 | `VERB` (6,702), `ADJ` (1,474), `NOUN` (510), `PROPN` (189), `PRON` (51) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **8,809** | **7,000** | 0 | 0 | `VERB` (6,760), `NOUN` (877), `ADJ` (773), `PROPN` (232), `ADV` (47) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **1,172** | **1,315** | 0 | 0 | `VERB` (658), `ADJ` (318), `NOUN` (154), `PRON` (19), `PROPN` (6) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **7,577** | **15,461** | **376** | 0 | `VERB` (4,291), `ADJ` (1,923), `NOUN` (938), `PROPN` (159), `ADV` (91) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **15,992** | **15,378** | 0 | **52** | `VERB` (11,520), `ADJ` (2,980), `NOUN` (1,217), `PROPN` (116), `PRON` (58) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **5,929** | **20,730** | 0 | 0 | `VERB` (2,178), `NOUN` (1,979), `ADJ` (1,147), `PROPN` (204), `PRON` (177) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **91** | **94** | 0 | 0 | `VERB` (71), `ADJ` (9), `NOUN` (8), `PRON` (3) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **543** | **393** | 0 | 0 | `VERB` (460), `ADJ` (64), `NOUN` (14), `PRON` (4), `NUM` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **81** | **116** | 0 | 0 | `VERB` (53), `NOUN` (12), `ADJ` (9), `PROPN` (4), `ADV` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **208** | **237** | 0 | 0 | `VERB` (154), `ADJ` (34), `NOUN` (11), `PROPN` (8), `PRON` (1) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **3,343** | **5,738** | 0 | 0 | `VERB` (2,801), `NOUN` (232), `ADJ` (217), `PROPN` (79), `PRON` (8) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **2,430** | **3,318** | 0 | 0 | `VERB` (2,046), `NOUN` (159), `ADJ` (110), `PROPN` (94), `ADV` (11) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **2,132** | **2,953** | 0 | 0 | `VERB` (1,894), `ADJ` (163), `NOUN` (45), `PROPN` (25), `PRON` (4) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **61,884** | **96,458** | **376** | **52** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q14-xcomp-vs-advcl.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q14-xcomp-vs-advcl.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>xcomp</code></th>
<th class="lang-ud"><code>advcl</code></th>
<th class="lang-ud"><code>advcl:pred</code></th>
<th class="lang-ud"><code>acl:inf</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>xcomp</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>4,567</strong></td>
<td class="lang-ca"><strong>6,918</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>VERB</code> (3,518), <code>ADJ</code> (825), <code>NOUN</code> (143), <code>DET</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>4,474</strong></td>
<td class="lang-fr"><strong>3,454</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (3,098), <code>NOUN</code> (639), <code>ADJ</code> (455), <code>PROPN</code> (189)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>1,148</strong></td>
<td class="lang-fr"><strong>1,441</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (1,029), <code>ADJ</code> (54), <code>NOUN</code> (42), <code>PROPN</code> (18)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>879</strong></td>
<td class="lang-fr"><strong>617</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (732), <code>NOUN</code> (70), <code>ADJ</code> (68), <code>PROPN</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>538</strong></td>
<td class="lang-fr"><strong>437</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (473), <code>ADJ</code> (36), <code>NOUN</code> (18), <code>ADV</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>553</strong></td>
<td class="lang-fr"><strong>363</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (490), <code>ADJ</code> (33), <code>NOUN</code> (22), <code>ADV</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>464</strong></td>
<td class="lang-fr"><strong>282</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (365), <code>ADJ</code> (76), <code>NOUN</code> (15), <code>PROPN</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>401</strong></td>
<td class="lang-fr"><strong>199</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (331), <code>ADJ</code> (36), <code>NOUN</code> (29), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>242</strong></td>
<td class="lang-fr"><strong>106</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (153), <code>NOUN</code> (34), <code>ADV</code> (34), <code>PROPN</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>110</strong></td>
<td class="lang-fr"><strong>101</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (89), <code>ADJ</code> (12), <code>NOUN</code> (8), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>121</strong></td>
<td class="lang-frm"><strong>177</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>VERB</code> (114), <code>NOUN</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>2,309</strong></td>
<td class="lang-frm"><strong>3,141</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>VERB</code> (1,932), <code>NOUN</code> (152), <code>ADJ</code> (110), <code>PROPN</code> (94)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>163</strong></td>
<td class="lang-fro"><strong>401</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>VERB</code> (151), <code>ADJ</code> (11), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>3,180</strong></td>
<td class="lang-fro"><strong>5,337</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>VERB</code> (2,650), <code>NOUN</code> (231), <code>ADJ</code> (206), <code>PROPN</code> (79)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>237</strong></td>
<td class="lang-gl"><strong>366</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>VERB</code> (190), <code>ADJ</code> (35), <code>NOUN</code> (11), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>265</strong></td>
<td class="lang-gl"><strong>211</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>VERB</code> (223), <code>ADJ</code> (32), <code>NOUN</code> (9), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>670</strong></td>
<td class="lang-gl"><strong>738</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADJ</code> (251), <code>VERB</code> (245), <code>NOUN</code> (134), <code>PRON</code> (17)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>2,274</strong></td>
<td class="lang-it"><strong>3,725</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (1,324), <code>ADJ</code> (514), <code>NOUN</code> (330), <code>PROPN</code> (65)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>998</strong></td>
<td class="lang-it"><strong>3,985</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ADJ</code> (408), <code>VERB</code> (300), <code>NOUN</code> (264), <code>PROPN</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>1,459</strong></td>
<td class="lang-it"><strong>3,830</strong></td>
<td class="lang-it"><strong>376</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (782), <code>ADJ</code> (472), <code>ADV</code> (76), <code>DET</code> (49)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>248</strong></td>
<td class="lang-it"><strong>381</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (145), <code>ADJ</code> (42), <code>NOUN</code> (32), <code>PROPN</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>118</strong></td>
<td class="lang-it"><strong>110</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (82), <code>ADJ</code> (27), <code>PROPN</code> (5), <code>NOUN</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>180</strong></td>
<td class="lang-it"><strong>350</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (124), <code>ADJ</code> (44), <code>NOUN</code> (11), <code>DET</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>457</strong></td>
<td class="lang-it"><strong>698</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (280), <code>ADJ</code> (92), <code>NOUN</code> (71), <code>PROPN</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>261</strong></td>
<td class="lang-it"><strong>293</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (186), <code>ADJ</code> (37), <code>NOUN</code> (26), <code>PROPN</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>939</strong></td>
<td class="lang-it"><strong>1,242</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (648), <code>ADJ</code> (140), <code>NOUN</code> (98), <code>PROPN</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>249</strong></td>
<td class="lang-it"><strong>250</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (157), <code>ADJ</code> (45), <code>NOUN</code> (42), <code>PROPN</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>394</strong></td>
<td class="lang-it"><strong>597</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>VERB</code> (263), <code>ADJ</code> (102), <code>NOUN</code> (15), <code>PRON</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>91</strong></td>
<td class="lang-lij"><strong>94</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>VERB</code> (71), <code>ADJ</code> (9), <code>NOUN</code> (8), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>543</strong></td>
<td class="lang-oc"><strong>393</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>VERB</code> (460), <code>ADJ</code> (64), <code>NOUN</code> (14), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>572</strong></td>
<td class="lang-pro"><strong>913</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>VERB</code> (468), <code>ADJ</code> (76), <code>PROPN</code> (15), <code>NOUN</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>1,560</strong></td>
<td class="lang-pro"><strong>2,040</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>VERB</code> (1,426), <code>ADJ</code> (87), <code>NOUN</code> (33), <code>PROPN</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>3,209</strong></td>
<td class="lang-pt"><strong>2,640</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (2,430), <code>NOUN</code> (355), <code>ADJ</code> (329), <code>PRON</code> (36)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>3,138</strong></td>
<td class="lang-pt"><strong>2,670</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>52</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADJ</code> (1,649), <code>VERB</code> (1,325), <code>NOUN</code> (136), <code>PROPN</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>387</strong></td>
<td class="lang-pt"><strong>119</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (312), <code>ADJ</code> (33), <code>NOUN</code> (23), <code>ADV</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>2,690</strong></td>
<td class="lang-pt"><strong>1,164</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (2,683), <code>ADJ</code> (3), <code>NOUN</code> (2), <code>AUX</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>2,224</strong></td>
<td class="lang-pt"><strong>3,729</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (1,411), <code>NOUN</code> (448), <code>ADJ</code> (313), <code>PROPN</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>2,354</strong></td>
<td class="lang-pt"><strong>2,325</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (1,795), <code>ADJ</code> (345), <code>NOUN</code> (167), <code>PROPN</code> (23)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>880</strong></td>
<td class="lang-pt"><strong>1,388</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (696), <code>ADJ</code> (140), <code>NOUN</code> (41), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>307</strong></td>
<td class="lang-pt"><strong>351</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (235), <code>ADJ</code> (52), <code>NOUN</code> (13), <code>AUX</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>304</strong></td>
<td class="lang-pt"><strong>288</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (226), <code>ADJ</code> (62), <code>NOUN</code> (12), <code>AUX</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>499</strong></td>
<td class="lang-pt"><strong>704</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>VERB</code> (407), <code>ADJ</code> (54), <code>NOUN</code> (20), <code>ADV</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>1,167</strong></td>
<td class="lang-ro"><strong>3,279</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>NOUN</code> (418), <code>ADJ</code> (382), <code>VERB</code> (273), <code>ADV</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>485</strong></td>
<td class="lang-ro"><strong>1,411</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>NOUN</code> (237), <code>ADJ</code> (130), <code>VERB</code> (59), <code>ADV</code> (45)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>4,277</strong></td>
<td class="lang-ro"><strong>16,040</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>VERB</code> (1,846), <code>NOUN</code> (1,324), <code>ADJ</code> (635), <code>PROPN</code> (182)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>81</strong></td>
<td class="lang-sc"><strong>116</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>VERB</code> (53), <code>NOUN</code> (12), <code>ADJ</code> (9), <code>PROPN</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>208</strong></td>
<td class="lang-scn"><strong>237</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>VERB</code> (154), <code>ADJ</code> (34), <code>NOUN</code> (11), <code>PROPN</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>5,392</strong></td>
<td class="lang-es"><strong>9,223</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (4,366), <code>ADJ</code> (742), <code>NOUN</code> (213), <code>PRON</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>3,072</strong></td>
<td class="lang-es"><strong>7,118</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (1,893), <code>ADJ</code> (693), <code>NOUN</code> (262), <code>PROPN</code> (179)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>470</strong></td>
<td class="lang-es"><strong>180</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (371), <code>NOUN</code> (35), <code>ADJ</code> (35), <code>ADV</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>76</strong></td>
<td class="lang-es"><strong>286</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>VERB</code> (72), <code>ADJ</code> (4)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-4-s5`): Aquest mateix vaixell **tornarà** a **atracar** a el port de Tarragona els propers dies 11 i 18 de juny .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s1`): … el que el Tribunal Supremo de Justicia ( TSJ ) **decidió** **suspender** temporalmente los comicios múltiples ante la imposibilidad " técnica " de celebrar los el …
- **`fr-GSD`** (`fr-ud-dev_00004`): … poissons , de crustacés , de poulpes dans des zones **pensées** jusqu' alors **désertiques** .
- **`gl-TreeGal`** (`7`): … con a democracia e con o dereito de todas as **persoas** e pobos a **vivir** en liberdade é irrenunciábel , e convencidos de que o dereito …
- **`it-ISDT`** (`isst_tanl-124`): Tutti gli esseri umani **sanno** di poter essere **più** di ciò che sono .
- **`pt-Bosque`** (`CF876-6`): Pelo menos três acontecimentos **podem** ser **destacados** por o seu papel indutor de transformações :
- **`ro-RRT`** (`dev-1`): … Blocului Victoria , deși nu destul de repede pentru a **împiedica** un vârtej de praf și nisip să **pătrundă** o dată cu el .
- **`lij-GLT`** (`bdl-c00-p005-s001`): … , e che quand' a vëgne à Milan a s' **incarrega** de **tegnî** vòstra figgia in cà sò , de dâ ghe a mente e de …
- **`oc-TTB`** (`Linguistica_Occitana_languedocien.conllu.s4`): Mas nos **anam** **concentrar** aicí sus la basa textuala que permetrà de recampar de matèria viva , e …
- **`sc-ContSar`** (`casteddu-wiki-8`): Est puru su **centru** economicu e de s' industria , ca **tenit** unu portu de is prus de importu …
- **`scn-STB`** (`amarasapi_5`): Nuḍḍu di li dui si la **fidava** a **parrari** , l' ùnici scrusci èranu i so ciati allintati e u ticchi-tacchi di lu muturi ca si stava rifriddannu .
- **`fro-ALTM`** (`1314_Atir_1_1_3_1_1`): Item , l' en doit savoir , puis que fame est mariée , que l' en n' est pas **tenu** a **respondre** li de partie .
- **`frm-ALTM`** (`1425_Style_1_1_1_1_1`): Il **est** à **noter** que l' en ne plaide en aucunes festes de Nostre Dame à IX …
- **`pro-CronOc`** (`13th_Lagrasse_1230`): Per estiers cresatz que Karles ha donada Narbona ad .I. N' Aymeric que es de los pus nobles baros de Franssa e de los pus pros segon que ey **ausit** **comtar** .

</details>

</details>
