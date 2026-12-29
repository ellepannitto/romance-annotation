<details id="q08-possessives-det" class="ud-texts-box grew-query-box">
<summary><strong>08. Possessives (<code>Poss=Yes</code>, <code>det:poss</code>, <code>det:predet</code>, multiple <code>det</code>)</strong> — 4 patterns · 50,766 matches in 13/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q08-possessives-det.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q08-possessives-det.csv)

Compares possessive tagging (`DET` vs. `PRON` vs. `ADJ`), Italian/Sicilian `det:poss` & `det:predet` subtypes, and co-occurring multiple `det` dependents on the same noun.

### Grew Queries

#### 1. `Poss=Yes` (all)

```text
pattern { X [Poss=Yes] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPoss%3DYes%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `det:poss`

```text
pattern { N -[det:poss]-> D }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bdet%3Aposs%5D-%3E%20D%20%7D&clust1_key=D.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `det:predet`

```text
pattern { N -[det:predet]-> D }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bdet%3Apredet%5D-%3E%20D%20%7D&clust1_key=D.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. Multiple `det` on same noun

```text
pattern { N -[det]-> D1; N -[det]-> D2; D1 < D2 }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20N%20-%5Bdet%5D-%3E%20D1%3B%20N%20-%5Bdet%5D-%3E%20D2%3B%20D1%20%3C%20D2%20%7D&clust1_key=D1.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `Poss=Yes` (all) | `det:poss` | `det:predet` | Multiple `det` on same noun | Top `X.upos` (`Poss=Yes` (all)) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **3,175** | 0 | 0 | **4,956** | `DET` (3,139), `PRON` (36) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **10,410** | 0 | 0 | **2,235** | `DET` (10,083), `PRON` (327) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **6,394** | 0 | 0 | **125** | `DET` (6,376), `ADJ` (12), `PRON` (3), `NOUN` (3) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **1,399** | 0 | 0 | **2,437** | `DET` (1,395), `PRON` (4) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **9,877** | **7,297** | **1,187** | **808** | `DET` (7,110), `PRON` (2,749), `ADJ` (17), `ADV` (1) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **2,297** | **2,501** | 0 | **5,900** | `DET` (2,254), `PRON` (43) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **9,671** | 0 | 0 | **2,156** | `DET` (9,634), `PRON` (37) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **56** | 0 | 0 | **70** | `DET` (52), `PRON` (4) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | **79** | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **75** | 0 | 0 | **34** | `ADJ` (72), `PRON` (3) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **55** | **54** | **24** | **2** | `DET` (54), `PRON` (1) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **5,206** | 0 | 0 | **596** | `DET` (4,865), `ADJ` (204), `PRON` (137) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,666** | 0 | 0 | **420** | `DET` (1,623), `PRON` (31), `ADJ` (12) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **485** | 0 | 0 | **368** | `DET` (349), `PRON` (80), `ADJ` (56) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **50,766** | **9,852** | **1,211** | **20,186** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q08-possessives-det.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q08-possessives-det.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>Poss=Yes</code> (all)</th>
<th class="lang-ud"><code>det:poss</code></th>
<th class="lang-ud"><code>det:predet</code></th>
<th class="lang-ud">Multiple <code>det</code> on same noun</th>
<th class="lang-ud">Top <code>X.upos</code> (<code>Poss=Yes</code> (all))</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>3,175</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>4,956</strong></td>
<td class="lang-ca" style="text-align:left;"><code>DET</code> (3,139), <code>PRON</code> (36)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>4,359</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>5</strong></td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (4,348), <code>ADJ</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>252</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>58</strong></td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (250), <code>ADJ</code> (1), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>532</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (531), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>466</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (466)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>365</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (365)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>57</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>275</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (275)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>144</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>DET</code> (141), <code>NOUN</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>101</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>9</strong></td>
<td class="lang-frm" style="text-align:left;"><code>DET</code> (100), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,565</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>411</strong></td>
<td class="lang-frm" style="text-align:left;"><code>DET</code> (1,523), <code>PRON</code> (30), <code>ADJ</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>345</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>33</strong></td>
<td class="lang-fro" style="text-align:left;"><code>DET</code> (331), <code>PRON</code> (13), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>4,861</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>563</strong></td>
<td class="lang-fro" style="text-align:left;"><code>DET</code> (4,534), <code>ADJ</code> (203), <code>PRON</code> (124)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>233</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>326</strong></td>
<td class="lang-gl" style="text-align:left;"><code>DET</code> (230), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>243</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>299</strong></td>
<td class="lang-gl" style="text-align:left;"><code>DET</code> (242), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>923</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>1,812</strong></td>
<td class="lang-gl" style="text-align:left;"><code>DET</code> (923)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>1,862</strong></td>
<td class="lang-it"><strong>1,869</strong></td>
<td class="lang-it"><strong>411</strong></td>
<td class="lang-it"><strong>29</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (1,829), <code>PRON</code> (32), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>1,282</strong></td>
<td class="lang-it"><strong>1,294</strong></td>
<td class="lang-it"><strong>359</strong></td>
<td class="lang-it"><strong>22</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (1,227), <code>PRON</code> (49), <code>ADJ</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>4,704</strong></td>
<td class="lang-it"><strong>2,079</strong></td>
<td class="lang-it"><strong>41</strong></td>
<td class="lang-it"><strong>373</strong></td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (2,605), <code>DET</code> (2,099)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>86</strong></td>
<td class="lang-it"><strong>64</strong></td>
<td class="lang-it"><strong>43</strong></td>
<td class="lang-it"><strong>22</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (80), <code>PRON</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>104</strong></td>
<td class="lang-it"><strong>103</strong></td>
<td class="lang-it"><strong>7</strong></td>
<td class="lang-it"><strong>21</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (104)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>120</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>159</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (119), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>558</strong></td>
<td class="lang-it"><strong>559</strong></td>
<td class="lang-it"><strong>90</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (552), <code>PRON</code> (5), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>110</strong></td>
<td class="lang-it"><strong>103</strong></td>
<td class="lang-it"><strong>31</strong></td>
<td class="lang-it"><strong>9</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (102), <code>PRON</code> (7), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>639</strong></td>
<td class="lang-it"><strong>593</strong></td>
<td class="lang-it"><strong>146</strong></td>
<td class="lang-it"><strong>155</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (600), <code>PRON</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>230</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>412</strong></td>
<td class="lang-it"><strong>403</strong></td>
<td class="lang-it"><strong>59</strong></td>
<td class="lang-it"><strong>10</strong></td>
<td class="lang-it" style="text-align:left;"><code>DET</code> (398), <code>ADJ</code> (9), <code>PRON</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>56</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>70</strong></td>
<td class="lang-lij" style="text-align:left;"><code>DET</code> (52), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>79</strong></td>
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>469</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>214</strong></td>
<td class="lang-pro" style="text-align:left;"><code>DET</code> (348), <code>PRON</code> (65), <code>ADJ</code> (56)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>16</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>154</strong></td>
<td class="lang-pro" style="text-align:left;"><code>PRON</code> (15), <code>DET</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>3</strong></td>
<td class="lang-pt"><strong>3</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,262</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt"><strong>1,322</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>631</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>5</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>220</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,176</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,554</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>641</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>1,030</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>608</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (1,012), <code>PRON</code> (18)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>640</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>385</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (638), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>103</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>198</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (102), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>197</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>151</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (182), <code>PRON</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>318</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>250</strong></td>
<td class="lang-pt" style="text-align:left;"><code>DET</code> (311), <code>PRON</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>3,364</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>576</strong></td>
<td class="lang-ro" style="text-align:left;"><code>DET</code> (3,337), <code>PRON</code> (27)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>3,142</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>257</strong></td>
<td class="lang-ro" style="text-align:left;"><code>DET</code> (3,138), <code>PRON</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>3,165</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,323</strong></td>
<td class="lang-ro" style="text-align:left;"><code>DET</code> (3,159), <code>PRON</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>75</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>34</strong></td>
<td class="lang-sc" style="text-align:left;"><code>ADJ</code> (72), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>55</strong></td>
<td class="lang-scn"><strong>54</strong></td>
<td class="lang-scn"><strong>24</strong></td>
<td class="lang-scn"><strong>2</strong></td>
<td class="lang-scn" style="text-align:left;"><code>DET</code> (54), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>5,634</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1,506</strong></td>
<td class="lang-es" style="text-align:left;"><code>DET</code> (5,558), <code>PRON</code> (76)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>4,481</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>680</strong></td>
<td class="lang-es" style="text-align:left;"><code>DET</code> (4,459), <code>PRON</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>249</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>31</strong></td>
<td class="lang-es" style="text-align:left;"><code>PRON</code> (227), <code>DET</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>46</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>18</strong></td>
<td class="lang-es" style="text-align:left;"><code>DET</code> (44), <code>PRON</code> (2)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (13 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s10`): … prova l' escenari que fa servir Alejandro Sanz en la **seva** gira .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s1`): … 16 meses a el poder de explotar a el máximo **su** oratoria y acusado por sus detractores de incontinencia verbal , enmudeció desde el momento en …
- **`fr-GSD`** (`fr-ud-dev_00002`): Les études durent six ans mais **leur** contenu diffère donc selon les Facultés .
- **`gl-TreeGal`** (`7`): … idea de que " os galegos e galegas declaramos a **nosa** libre e lexítima vontade de integrarmos nos en a estrutura plurinacional de o Estado español …
- **`it-ISDT`** (`isst_tanl-321`): … insieme da il buco nero che la scomparsa di la **loro** rassicurante rivalità atomica ha prodotto in la coscienza collettiva .
- **`pt-Bosque`** (`CF604-7`): Quando menino , gostava de estudar e não queria ser de circo , como **seus** pais .
- **`ro-RRT`** (`dev-1`): … pe sus , se strecură iute prin ușile de sticlă **ale** Blocului Victoria , deși nu destul de repede pentru a împiedica un vârtej de praf …
- **`lij-GLT`** (`bdl-c00-p003-s001`): … che me son arrivæ ; m' é arrivou ascì a **vòstra** lettia de a settemaña passâ , à a quæ daggo replica , e no capiscio …
- **`sc-ContSar`** (`casteddu-wiki-2`): Tenit assumancu 150.000 abitadoris , intamis chi sa Cittadi Metropolitana **sua** ( chi abarcat is comunus de Su Masi , Assèmini , Cabuderra , Ceraxius , …
- **`scn-STB`** (`amarasapi_5`): Nuḍḍu di li dui si la fidava a parrari , l' ùnici scrusci èranu i **so** ciati allintati e u ticchi-tacchi di lu muturi ca si stava rifriddannu .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … an et le jor que il l' a achatée comme **son** meuble , sans ce que l' en le puist rapeler par don desavenant mes , …
- **`frm-ALTM`** (`1425_Style_1_2_1_1_1`): Commenchement de plaidier est semondre et adjourner **son** adversaire .
- **`pro-CronOc`** (`13th_Lagrasse_1231`): E , si Matran **mo** marit se volia bateiar , Narbona e tota l' autra terra li rendria ,

</details>

</details>
