<details id="q16-foreign-and-typos" class="ud-texts-box grew-query-box">
<summary><strong>16. Foreign expressions, typos &amp; spoken disfluencies</strong> — 6 patterns · 6,289 matches in 11/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q16-foreign-and-typos.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q16-foreign-and-typos.csv)

Checks `Foreign=Yes`, `flat:foreign`, `Typo=Yes`, `goeswith`, `reparandum`, and spoken reformulation `conj:reform` across written, social-media, and spoken corpora.

### Grew Queries

#### 1. `Foreign=Yes`

```text
pattern { X [Foreign=Yes] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BForeign%3DYes%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `flat:foreign`

```text
pattern { X -[flat:foreign]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bflat%3Aforeign%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `Typo=Yes`

```text
pattern { X [Typo=Yes] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BTypo%3DYes%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `goeswith`

```text
pattern { X -[goeswith]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bgoeswith%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `reparandum`

```text
pattern { X -[reparandum]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Breparandum%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 6. `conj:reform`

```text
pattern { X -[conj:reform]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bconj%3Areform%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `Foreign=Yes` | `flat:foreign` | `Typo=Yes` | `goeswith` | `reparandum` | `conj:reform` | Top `X.upos` (`Foreign=Yes`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **31** | 0 | 0 | 0 | 0 | 0 | `NOUN` (9), `ADP` (6), `VERB` (4), `DET` (4), `PRON` (3) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **440** | 0 | **1,041** | **2** | **165** | 0 | `NOUN` (97), `X` (91), `DET` (62), `PROPN` (43), `ADJ` (36) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **2,583** | **1,467** | **1,001** | **44** | **1,654** | **312** | `X` (2,582), `NUM` (1) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **318** | **60** | **2** | **1** | 0 | 0 | `X` (83), `NUM` (77), `NOUN` (52), `VERB` (33), `PROPN` (18) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **1,529** | **827** | **27** | **14** | **533** | **333** | `X` (1,509), `NOUN` (10), `PROPN` (4), `ADJ` (2), `ADP` (1) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **1,222** | **402** | **1,161** | **36** | **29** | 0 | `X` (906), `PROPN` (195), `NOUN` (114), `DET` (3), `ADJ` (2) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **121** | 0 | **72** | **78** | **18** | 0 | `PROPN` (59), `X` (31), `NOUN` (23), `ADJ` (5), `ADP` (1) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **26** | 0 | **24** | 0 | 0 | 0 | `NOUN` (9), `DET` (6), `ADP` (6), `PROPN` (2), `X` (2) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | 0 | **5** | 0 | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **5** | 0 | **1** | **1** | 0 | 0 | `NOUN` (2), `ADJ` (2), `VERB` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | 0 | 0 | 0 | 0 | 0 | 0 | — |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **12** | 0 | 0 | 0 | 0 | 0 | `NOUN` (6), `ADP` (3), `ADV` (2), `X` (1) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **2** | 0 | **2** | 0 | **1** | 0 | `X` (2) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | 0 | 0 | 0 | 0 | **1** | 0 | — |
| **Total (51 treebanks)** | **51** | **6,696,323** | **6,289** | **2,756** | **3,331** | **176** | **2,406** | **645** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q16-foreign-and-typos.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q16-foreign-and-typos.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>Foreign=Yes</code></th>
<th class="lang-ud"><code>flat:foreign</code></th>
<th class="lang-ud"><code>Typo=Yes</code></th>
<th class="lang-ud"><code>goeswith</code></th>
<th class="lang-ud"><code>reparandum</code></th>
<th class="lang-ud"><code>conj:reform</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>Foreign=Yes</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>31</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>NOUN</code> (9), <code>ADP</code> (6), <code>VERB</code> (4), <code>DET</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>1,946</strong></td>
<td class="lang-fr"><strong>1,075</strong></td>
<td class="lang-fr"><strong>933</strong></td>
<td class="lang-fr"><strong>38</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>X</code> (1,946)</td>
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
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>193</strong></td>
<td class="lang-fr"><strong>136</strong></td>
<td class="lang-fr"><strong>40</strong></td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>X</code> (193)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>787</strong></td>
<td class="lang-fr"><strong>138</strong></td>
<td class="lang-fr" style="text-align:left;"><code>X</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>18</strong></td>
<td class="lang-fr"><strong>8</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>866</strong></td>
<td class="lang-fr"><strong>174</strong></td>
<td class="lang-fr" style="text-align:left;"><code>X</code> (18)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>5</strong></td>
<td class="lang-fr"><strong>3</strong></td>
<td class="lang-fr"><strong>11</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>X</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>175</strong></td>
<td class="lang-fr"><strong>113</strong></td>
<td class="lang-fr"><strong>8</strong></td>
<td class="lang-fr"><strong>3</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>X</code> (175)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>244</strong></td>
<td class="lang-fr"><strong>131</strong></td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>X</code> (243), <code>NUM</code> (1)</td>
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
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>2</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>2</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>1</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>X</code> (2)</td>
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
<td class="lang-fro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>12</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>NOUN</code> (6), <code>ADP</code> (3), <code>ADV</code> (2), <code>X</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>4</strong></td>
<td class="lang-gl"><strong>2</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>X</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>79</strong></td>
<td class="lang-gl"><strong>58</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>X</code> (79)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>235</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>2</strong></td>
<td class="lang-gl"><strong>1</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>NUM</code> (77), <code>NOUN</code> (52), <code>VERB</code> (33), <code>PROPN</code> (18)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>225</strong></td>
<td class="lang-it"><strong>129</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>X</code> (220), <code>PROPN</code> (4), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>387</strong></td>
<td class="lang-it"><strong>170</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>X</code> (383), <code>NOUN</code> (2), <code>ADP</code> (1), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>194</strong></td>
<td class="lang-it"><strong>127</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>X</code> (194)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>7</strong></td>
<td class="lang-it"><strong>4</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>532</strong></td>
<td class="lang-it"><strong>333</strong></td>
<td class="lang-it" style="text-align:left;"><code>NOUN</code> (3), <code>X</code> (1), <code>AUX</code> (1), <code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>X</code> (4), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>122</strong></td>
<td class="lang-it"><strong>65</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>X</code> (122)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>36</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>X</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>586</strong></td>
<td class="lang-it"><strong>294</strong></td>
<td class="lang-it"><strong>19</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>X</code> (583), <code>NOUN</code> (2), <code>ADJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>X</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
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
<td class="lang-lij"><strong>26</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>24</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>NOUN</code> (9), <code>DET</code> (6), <code>ADP</code> (6), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>5</strong></td>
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
<td class="lang-pro"><strong>1</strong></td>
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
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt"><strong>77</strong></td>
<td class="lang-pt"><strong>59</strong></td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>35</strong></td>
<td class="lang-pt"><strong>9</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PROPN</code> (26), <code>DET</code> (3), <code>NOUN</code> (2), <code>ADJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>170</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PROPN</code> (164), <code>NOUN</code> (6)</td>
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
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>166</strong></td>
<td class="lang-pt"><strong>82</strong></td>
<td class="lang-pt"><strong>15</strong></td>
<td class="lang-pt"><strong>9</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>X</code> (150), <code>NOUN</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>383</strong></td>
<td class="lang-pt"><strong>70</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>5</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>X</code> (383)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>321</strong></td>
<td class="lang-pt"><strong>116</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>X</code> (233), <code>NOUN</code> (88)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>22</strong></td>
<td class="lang-pt"><strong>14</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>3</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>X</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>4</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>123</strong></td>
<td class="lang-pt"><strong>34</strong></td>
<td class="lang-pt"><strong>1,087</strong></td>
<td class="lang-pt"><strong>26</strong></td>
<td class="lang-pt"><strong>16</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>X</code> (118), <code>PROPN</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>121</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>65</strong></td>
<td class="lang-ro"><strong>72</strong></td>
<td class="lang-ro"><strong>1</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>PROPN</code> (59), <code>X</code> (31), <code>NOUN</code> (23), <code>ADJ</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>6</strong></td>
<td class="lang-ro"><strong>5</strong></td>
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
<td class="lang-ro"><strong>1</strong></td>
<td class="lang-ro"><strong>1</strong></td>
<td class="lang-ro"><strong>17</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>5</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>1</strong></td>
<td class="lang-sc"><strong>1</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>NOUN</code> (2), <code>ADJ</code> (2), <code>VERB</code> (1)</td>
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
<td class="lang-scn" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>97</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>2</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>DET</code> (33), <code>ADJ</code> (19), <code>NOUN</code> (18), <code>PROPN</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>276</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1,039</strong></td>
<td class="lang-es"><strong>2</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>X</code> (87), <code>NOUN</code> (52), <code>PROPN</code> (31), <code>DET</code> (23)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>67</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>NOUN</code> (27), <code>VERB</code> (7), <code>PRON</code> (6), <code>DET</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>164</strong></td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (11 examples)</summary>

- **`ca-AnCora`** (`CESS-CAT-A-20010315-27617-s19`): … fins i tot a qui no s' hi abona : **gratis** et amore .
- **`es-AnCora`** (`CESS-CAST-A-20000317-13968-s16`): … a bajar los impuestos " , el diario conservador " **Le** Figaro " indica que " este Gobierno de izquierda se enfrenta ahora a sus electores …
- **`fr-GSD`** (`fr-ud-dev_00022`): Il a fait partie de groupes musicaux comme **Los** Abuelos de la Nada et Los Rodríguez .
- **`gl-TreeGal`** (`705`): … , podendo aventurar nos a falar de un escritor de **best** sellers .
- **`it-ISDT`** (`quest-1817`): Quanti " **home** run " ha segnato Henry " Hank " Aaron in il corso di la sua carriera in il campionato maggiore ?
- **`pt-Bosque`** (`CP341-9`): Em a praia Grande , já terminou a Taça de Portugal de **bodyboard** , disputada por equipas e a vitória coube a o Surfing Clube de a Caparica .
- **`ro-RRT`** (`dev-67`): Era ceva aproape **normal** pentru oamenii peste treizeci de ani să le fie frică de proprii lor copii .
- **`lij-GLT`** (`wp-tintin-p001-s001`): **Les** Aventures de Tintin a l' é unna colleçion belga de stöie disegnæ , dæta à …
- **`sc-ContSar`** (`wiki-acabadora-10`): Casi sempri su corpu pigàt a sa fronti , e de innoi , forsis , su fueddu acabadora , de su spannyolu **acabar** , spaçai , ki a strintu bolit nai " donai a conca " .
- **`fro-PROFITEROLE`** (`10625`): quant il ot usé **corpus** domini il dist a mon seignor Gauvain qu' il li traie le glaive de le piz ,
- **`frm-PROFITEROLE`** (`3213`): « **Amen** , dit il ,

</details>

</details>
