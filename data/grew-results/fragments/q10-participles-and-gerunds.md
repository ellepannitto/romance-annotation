<details id="q10-participles-and-gerunds" class="ud-texts-box grew-query-box">
<summary><strong>10. Participles &amp; gerunds (<code>VERB</code> vs. <code>ADJ</code> vs. nominalized <code>NOUN</code>)</strong> — 4 patterns · 135,904 matches in 13/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q10-participles-and-gerunds.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q10-participles-and-gerunds.csv)

Examines how participles (`VerbForm=Part`) and gerunds (`VerbForm=Ger`) are distributed across `VERB`, `ADJ`, and `NOUN` (including nominalized participles and `frm`'s always-`VERB` rule).

### Grew Queries

#### 1. Participle as `VERB`

```text
pattern { X [VerbForm=Part, upos=VERB] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVerbForm%3DPart%2C%20upos%3DVERB%5D%20%7D&clust1_key=X.Tense" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. Participle as `ADJ`

```text
pattern { X [VerbForm=Part, upos=ADJ] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVerbForm%3DPart%2C%20upos%3DADJ%5D%20%7D&clust1_key=X.Tense" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. Participle as `NOUN`

```text
pattern { X [VerbForm=Part, upos=NOUN] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVerbForm%3DPart%2C%20upos%3DNOUN%5D%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. Gerund (`VerbForm=Ger`)

```text
pattern { X [VerbForm=Ger] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BVerbForm%3DGer%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | Participle as `VERB` | Participle as `ADJ` | Participle as `NOUN` | Gerund (`VerbForm=Ger`) | Top `X.Tense` (Participle as `VERB`) |
|---|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **6,831** | **5,589** | 0 | **1,194** | `Past` (6,830), `_` (1) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **12,201** | **8,809** | **333** | **3,579** | `Past` (8,363), `_` (3,836), `Pres` (2) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **22,099** | **61** | 0 | 0 | `Past` (18,530), `Pres` (2,288), `_` (1,281) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **479** | 0 | 0 | **188** | `_` (477), `Past` (2) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **24,373** | **6** | **11** | **2,295** | `Past` (22,536), `_` (1,439), `Pres` (396), `Fut` (2) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **27,259** | **1,926** | 0 | **5,432** | `_` (27,258), `Past` (1) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **28,838** | 0 | 0 | **7,456** | `_` (28,837), `Pres` (1) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **186** | 0 | 0 | **1** | `Past` (186) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | 0 | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **265** | 0 | 0 | **47** | `Past` (262), `Pres` (2), `_` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **116** | 0 | 0 | **52** | `Past` (116) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **6,458** | **11** | **55** | 0 | `Past` (5,994), `Pres` (459), `_` (5) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **3,293** | 0 | 0 | 0 | `Past` (2,906), `Pres` (387) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **3,506** | **516** | 0 | 0 | `Past` (3,091), `Pres` (395), `Fut` (19), `_` (1) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **135,904** | **16,918** | **399** | **20,244** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q10-participles-and-gerunds.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q10-participles-and-gerunds.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">Participle as <code>VERB</code></th>
<th class="lang-ud">Participle as <code>ADJ</code></th>
<th class="lang-ud">Participle as <code>NOUN</code></th>
<th class="lang-ud">Gerund (<code>VerbForm=Ger</code>)</th>
<th class="lang-ud">Top <code>X.Tense</code> (Participle as <code>VERB</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>6,831</strong></td>
<td class="lang-ca"><strong>5,589</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>1,194</strong></td>
<td class="lang-ca" style="text-align:left;"><code>Past</code> (6,830), <code>_</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>12,680</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (11,164), <code>Pres</code> (1,516)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>2,339</strong></td>
<td class="lang-fr"><strong>52</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>_</code> (1,280), <code>Past</code> (957), <code>Pres</code> (102)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>2,574</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (2,251), <code>Pres</code> (323)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>1,123</strong></td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (1,099), <code>Pres</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>763</strong></td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (705), <code>Pres</code> (58)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>897</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (746), <code>Pres</code> (150), <code>_</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>930</strong></td>
<td class="lang-fr"><strong>4</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (836), <code>Pres</code> (94)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>793</strong></td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>Past</code> (772), <code>Pres</code> (21)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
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
<td class="lang-frm"><strong>243</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>Past</code> (221), <code>Pres</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>3,050</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>Past</code> (2,685), <code>Pres</code> (365)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>624</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>Past</code> (601), <code>Pres</code> (23)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>5,834</strong></td>
<td class="lang-fro"><strong>11</strong></td>
<td class="lang-fro"><strong>55</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>Past</code> (5,393), <code>Pres</code> (436), <code>_</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>237</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>112</strong></td>
<td class="lang-gl" style="text-align:left;"><code>_</code> (237)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>242</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>76</strong></td>
<td class="lang-gl" style="text-align:left;"><code>_</code> (240), <code>Past</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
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
<td class="lang-it"><strong>8,363</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it"><strong>721</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (8,135), <code>Pres</code> (228)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>7,813</strong></td>
<td class="lang-it"><strong>4</strong></td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it"><strong>730</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (7,781), <code>Pres</code> (32)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>2,404</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>_</code> (1,439), <code>Past</code> (958), <code>Pres</code> (5), <code>Fut</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>478</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>59</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (478)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>385</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>54</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (385)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>550</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>79</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (539), <code>Pres</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>1,539</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>173</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (1,448), <code>Pres</code> (91)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>505</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>51</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (504), <code>Pres</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>1,607</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>244</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (1,598), <code>Pres</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>729</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>184</strong></td>
<td class="lang-it" style="text-align:left;"><code>Past</code> (710), <code>Pres</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>186</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>1</strong></td>
<td class="lang-lij" style="text-align:left;"><code>Past</code> (186)</td>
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
<td class="lang-pro"><strong>807</strong></td>
<td class="lang-pro"><strong>127</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>Past</code> (682), <code>Pres</code> (125)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>2,699</strong></td>
<td class="lang-pro"><strong>389</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>Past</code> (2,409), <code>Pres</code> (270), <code>Fut</code> (19), <code>_</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>3,876</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>855</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (3,875), <code>Past</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>901</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>345</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (901)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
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
<td class="lang-pt"><strong>8,033</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>380</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (8,033)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>8,839</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,880</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (8,839)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>2,141</strong></td>
<td class="lang-pt"><strong>1,049</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>747</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (2,141)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>2,749</strong></td>
<td class="lang-pt"><strong>583</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>518</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (2,749)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>161</strong></td>
<td class="lang-pt"><strong>148</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>121</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (161)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>92</strong></td>
<td class="lang-pt"><strong>100</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>58</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (92)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>467</strong></td>
<td class="lang-pt"><strong>46</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>528</strong></td>
<td class="lang-pt" style="text-align:left;"><code>_</code> (467)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>7,633</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,161</strong></td>
<td class="lang-ro" style="text-align:left;"><code>_</code> (7,633)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>3,889</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>693</strong></td>
<td class="lang-ro" style="text-align:left;"><code>_</code> (3,889)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>17,316</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>5,602</strong></td>
<td class="lang-ro" style="text-align:left;"><code>_</code> (17,315), <code>Pres</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>265</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>47</strong></td>
<td class="lang-sc" style="text-align:left;"><code>Past</code> (262), <code>Pres</code> (2), <code>_</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>116</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>52</strong></td>
<td class="lang-scn" style="text-align:left;"><code>Past</code> (116)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>4,819</strong></td>
<td class="lang-es"><strong>6,592</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es"><strong>1,405</strong></td>
<td class="lang-es" style="text-align:left;"><code>Past</code> (4,817), <code>_</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>6,937</strong></td>
<td class="lang-es"><strong>2,083</strong></td>
<td class="lang-es"><strong>332</strong></td>
<td class="lang-es"><strong>2,033</strong></td>
<td class="lang-es" style="text-align:left;"><code>_</code> (3,820), <code>Past</code> (3,116), <code>Pres</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>399</strong></td>
<td class="lang-es"><strong>108</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>108</strong></td>
<td class="lang-es" style="text-align:left;"><code>Past</code> (384), <code>_</code> (14), <code>Pres</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>46</strong></td>
<td class="lang-es"><strong>26</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>33</strong></td>
<td class="lang-es" style="text-align:left;"><code>Past</code> (46)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (13 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s1`): Fundació Privada Fira de Manresa ha **fet** un balanç de l' activitat de el Palau Firal durant els primers cinc mesos de l' any .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s7`): Miquilena , mientras tanto , se ha **convertido** una vez más desde que Chávez ocupa la Presidencia en el " comodín " de la partida , pues marcará la pauta sobre el inmediato futuro político .
- **`fr-GSD`** (`fr-ud-dev_00004`): … poissons , de crustacés , de poulpes dans des zones **pensées** jusqu' alors désertiques .
- **`gl-TreeGal`** (`7`): … e pobos a vivir en liberdade é irrenunciábel , e **convencidos** de que o dereito a o autogoberno é de natureza fundamental e de que non …
- **`it-ISDT`** (`isst_tanl-58`): I tre avevano da poco **lasciato** la cima e stavano cominciando la discesa .
- **`pt-Bosque`** (`CF876-6`): Pelo menos três acontecimentos podem ser **destacados** por o seu papel indutor de transformações :
- **`ro-RRT`** (`dev-1`): … ceasurile băteau ora treisprezece , Winston Smith , cu bărbia **înfundată** în piept pentru a scăpa de vântul care -l lua pe sus , se strecură …
- **`lij-GLT`** (`bdl-c00-p003-s001`): Graçie de i çetroin , che me son **arrivæ** ; m' é arrivou ascì a vòstra lettia de a settemaña passâ , à a …
- **`sc-ContSar`** (`casteddu-wiki-4`): Cittadi antiga cund una storia longa , Casteddu at **connottu** unus cantu de civiltadis .
- **`scn-STB`** (`amarasapi_4`): A màchina fu **arrivutata** di lu fetu pizzutu di gumma sbampata , Nardu tussìu e grapìu u finistrinu pi fari tràsiri aria .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … dedens l' an et le jor que il l' a **achatée** comme son meuble , sans ce que l' en le puist rapeler par don desavenant …
- **`frm-ALTM`** (`1425_Style_1_1_1_1_1`): … cesse , ne les vacacions de messions et l' Eschiquier **séant** .
- **`pro-CronOc`** (`13th_Lagrasse_1230`): Per estiers cresatz que Karles ha **donada** Narbona ad .I. N' Aymeric que es de los pus nobles baros de Franssa e de los pus pros segon que ey ausit comtar .

</details>

</details>
