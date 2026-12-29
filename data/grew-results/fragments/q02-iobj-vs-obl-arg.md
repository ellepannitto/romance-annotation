<details id="q02-iobj-vs-obl-arg" class="ud-texts-box grew-query-box">
<summary><strong>02. Indirect objects: <code>iobj</code> vs. <code>obl:arg</code> &amp; nominal <code>iobj</code></strong> — 3 patterns · 27,598 matches in 13/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q02-iobj-vs-obl-arg.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q02-iobj-vs-obl-arg.csv)

Tests the sharpest 3-way split in Romance UD: `ca`/`es` banning `iobj` in favor of `obl:arg`, `fr`/`it`/`lij` restricting `iobj` strictly to dative clitic pronouns (no `NOUN`/`PROPN`), and `pt`/`ro`/`fro` allowing full nominal `iobj`.

### Grew Queries

#### 1. `iobj` (all)

```text
pattern { V [upos=VERB]; V -[iobj]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20%5Bupos%3DVERB%5D%3B%20V%20-%5Biobj%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `iobj` on `NOUN`/`PROPN`

```text
pattern { V [upos=VERB]; V -[iobj]-> X; X [upos=NOUN|PROPN] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20%5Bupos%3DVERB%5D%3B%20V%20-%5Biobj%5D-%3E%20X%3B%20X%20%5Bupos%3DNOUN%7CPROPN%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `obl:arg`

```text
pattern { V [upos=VERB]; V -[obl:arg]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20%5Bupos%3DVERB%5D%3B%20V%20-%5Bobl%3Aarg%5D-%3E%20X%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `iobj` (all) | `iobj` on `NOUN`/`PROPN` | `obl:arg` | Top `X.upos` (`iobj` (all)) |
|---|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | 0 | 0 | **8,316** | — |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **1** | 0 | **9,439** | `PRON` (1) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **2,184** | **3** | **9,617** | `PRON` (2,160), `ADV` (20), `NOUN` (3), `ADP` (1) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **718** | **294** | 0 | `PRON` (401), `NOUN` (262), `PROPN` (32), `ADJ` (11), `ADP` (7) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **3,946** | **11** | **309** | `PRON` (3,923), `NOUN` (8), `ADP` (5), `PROPN` (3), `VERB` (2) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **1,699** | **770** | **1,520** | `PRON` (915), `NOUN` (608), `PROPN` (162), `NUM` (8), `X` (3) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **12,701** | **2,955** | 0 | `PRON` (9,697), `NOUN` (2,423), `PROPN` (532), `NUM` (20), `ADJ` (13) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **100** | 0 | **69** | `PRON` (100) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **272** | **5** | 0 | `PRON` (267), `NOUN` (4), `PROPN` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **66** | **10** | 0 | `PRON` (56), `NOUN` (10) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **243** | 0 | 0 | `PRON` (243) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **3,347** | **5** | **3** | `PRON` (3,338), `NOUN` (3), `VERB` (2), `PROPN` (2), `DET` (2) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,452** | 0 | **41** | `PRON` (1,450), `ADV` (2) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **869** | 0 | 0 | `PRON` (869) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **27,598** | **4,053** | **29,314** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q02-iobj-vs-obl-arg.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q02-iobj-vs-obl-arg.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>iobj</code> (all)</th>
<th class="lang-ud"><code>iobj</code> on <code>NOUN</code>/<code>PROPN</code></th>
<th class="lang-ud"><code>obl:arg</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>iobj</code> (all))</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>8,316</strong></td>
<td class="lang-ca" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>843</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>6,777</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (843)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>472</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (472)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>132</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1,247</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (131), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>356</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>423</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (356)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>186</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>709</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (186)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>110</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (96), <code>ADV</code> (13), <code>ADP</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>39</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (35), <code>ADV</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>434</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (7), <code>ADV</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>37</strong></td>
<td class="lang-fr"><strong>3</strong></td>
<td class="lang-fr"><strong>27</strong></td>
<td class="lang-fr" style="text-align:left;"><code>PRON</code> (34), <code>NOUN</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>31</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>PRON</code> (31)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,421</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>41</strong></td>
<td class="lang-frm" style="text-align:left;"><code>PRON</code> (1,419), <code>ADV</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>105</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>PRON</code> (105)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>3,242</strong></td>
<td class="lang-fro"><strong>5</strong></td>
<td class="lang-fro"><strong>3</strong></td>
<td class="lang-fro" style="text-align:left;"><code>PRON</code> (3,233), <code>NOUN</code> (3), <code>VERB</code> (2), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>128</strong></td>
<td class="lang-gl"><strong>49</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>PRON</code> (78), <code>NOUN</code> (39), <code>PROPN</code> (10), <code>DET</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>70</strong></td>
<td class="lang-gl"><strong>26</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>PRON</code> (44), <code>NOUN</code> (15), <code>PROPN</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>520</strong></td>
<td class="lang-gl"><strong>219</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>PRON</code> (279), <code>NOUN</code> (208), <code>PROPN</code> (11), <code>ADJ</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>673</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (673)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>427</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (419), <code>ADP</code> (5), <code>AUX</code> (1), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>1,090</strong></td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it"><strong>309</strong></td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (1,087), <code>DET</code> (1), <code>NOUN</code> (1), <code>PROPN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>255</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (253), <code>VERB</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>61</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (60), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>53</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (53)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>79</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (79)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>197</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (191), <code>NOUN</code> (4), <code>PROPN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>927</strong></td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (924), <code>X</code> (2), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>21</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (21)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>163</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>PRON</code> (163)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>100</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>69</strong></td>
<td class="lang-lij" style="text-align:left;"><code>PRON</code> (100)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>272</strong></td>
<td class="lang-oc"><strong>5</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>PRON</code> (267), <code>NOUN</code> (4), <code>PROPN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>491</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>PRON</code> (491)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>378</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>PRON</code> (378)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>676</strong></td>
<td class="lang-pt"><strong>407</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>NOUN</code> (344), <code>PRON</code> (259), <code>PROPN</code> (63), <code>NUM</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>474</strong></td>
<td class="lang-pt"><strong>363</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>NOUN</code> (264), <code>PRON</code> (109), <code>PROPN</code> (99), <code>X</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>12</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (10), <code>ADP</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>13</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,520</strong></td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>100</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (100)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>64</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (64)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>173</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (173)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>137</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (137)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>50</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>PRON</code> (50)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>1,434</strong></td>
<td class="lang-ro"><strong>733</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>PRON</code> (687), <code>NOUN</code> (674), <code>PROPN</code> (59), <code>ADJ</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>265</strong></td>
<td class="lang-ro"><strong>205</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>NOUN</code> (204), <code>PRON</code> (55), <code>DET</code> (3), <code>X</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>11,002</strong></td>
<td class="lang-ro"><strong>2,017</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>PRON</code> (8,955), <code>NOUN</code> (1,545), <code>PROPN</code> (472), <code>NUM</code> (20)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>66</strong></td>
<td class="lang-sc"><strong>10</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>PRON</code> (56), <code>NOUN</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>243</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>PRON</code> (243)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>7,266</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>2,028</strong></td>
<td class="lang-es" style="text-align:left;"><code>PRON</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>53</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>92</strong></td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (13 examples)</summary>

- **`es-GSD`** (`es-train-010-s8`): … también la descarga en formato mp3 de las canciones " **Give** ' **em** hell , kid " y " Helena " .
- **`fr-GSD`** (`fr-ud-dev_00013`): On retrouve ici une touche très melvillienne et qui au lieu de souligner la thématique de le livre **y** **ajoute** du sens .
- **`gl-TreeGal`** (`30`): O novo xornal gratuito Qué! ( 25 de febreiro ) **dedica** a súa portada a a longa **duración** de a xornada de traballo .
- **`it-ISDT`** (`isst_tanl-555`): … tentennamenti di la Nato e di l' Onu , non **gli** **restava** che firmare un patto con il diavolo , squillano le trombe e , salutato …
- **`pt-Bosque`** (`CF893-5`): A câmera de Raoul Coutard conseguiu **transformar** Paris em uma **cidade** gélida , sem contar a ousadia de montar sequências inteiras em negativo .
- **`ro-RRT`** (`dev-10`): **I** se **întâmpla** ceva curios : nu numai că părea să -și fi pierdut capacitatea de a se exprima , dar parcă uitase și ce voise de la bun început să spună .
- **`lij-GLT`** (`bdl-c00-p003-s001`): Graçie de i çetroin , che **me** son **arrivæ** ; m' é arrivou ascì a vòstra lettia de a settemaña passâ , …
- **`oc-TTB`** (`Kipling_Mowgli_2_languedocien.conllu.s19`): Furgaràn la Sèlva per lo cercar ... el serà luènh , mas nosautres e nòstres pichons , **nos** **caldrà** córrer , quand botaràn fuòc a la bauca .
- **`sc-ContSar`** (`casteddu-wiki-7`): … sa politica e de s' arti de s' isula , **connotta** po is **molimentus** romanus , po s' Acropoli de s' edadi de mesu , de …
- **`scn-STB`** (`amarasapi_1`): « Amara a mia , a stu Zuccu , e a cu' **mi** cci **purtau** ! » , arripitiva 'n sichitanza Nardu .
- **`fro-ALTM`** (`1314_Atir_1_1_3_1_1`): Item , l' en doit savoir , puis que fame est mariée , que l' en n' est pas tenu a **respondre** **li** de partie .
- **`frm-ALTM`** (`1425_Style_1_2_1_1_9`): D' iceulx adjournemens est ung général à respondre à aucun contre autre à tout ce qu' il **lui** vouldroit **demander** et contre lui requerre :
- **`pro-CronOc`** (`13th_Lagrasse_1231`): E , si Matran mo marit se volia bateiar , Narbona e tota l' autra terra **li** **rendria** ,

</details>

</details>
