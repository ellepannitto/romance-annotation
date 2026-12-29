<details id="q17-dom-and-nominal-case" class="ud-texts-box grew-query-box">
<summary><strong>17. Differential Object Marking (DOM) &amp; nominal <code>Case</code></strong> — 2 patterns · 8,626 matches in 13/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q17-dom-and-nominal-case.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q17-dom-and-nominal-case.csv)

Detects case-marked direct objects (`V -[obj]-> N; N -[case]-> P`, capturing Spanish/Sardinian/Sicilian `a` and Romanian `pe` DOM) and morphological `Case` on nouns/proper nouns (`ro`, `fro`, `pro`).

### Grew Queries

#### 1. `obj` with `case` (DOM)

```text
pattern { V -[obj]-> N; N -[case]-> P }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bobj%5D-%3E%20N%3B%20N%20-%5Bcase%5D-%3E%20P%20%7D&clust1_key=P.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `Case` on `NOUN`/`PROPN`

```text
pattern { X [upos=NOUN|PROPN, Case] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5Bupos%3DNOUN%7CPROPN%2C%20Case%5D%20%7D&clust1_key=X.Case" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `obj` with `case` (DOM) | `Case` on `NOUN`/`PROPN` | Top `P.lemma` (`obj` with `case` (DOM)) |
|---|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **807** | 0 | `a` (768), `de` (21), `per` (7), `amb` (6), `en` (4) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **3,613** | 0 | `a` (3,565), `de` (36), `con` (3), `en` (3), `alrededor` (1) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **352** | 0 | `que` (193), `de` (110), `à` (15), `jusque` (13), `par` (5) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **609** | 0 | `a` (460), `de` (52), `en` (14), `xa` (5), `tamén` (5) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **142** | 0 | `di` (107), `a` (11), `in` (5), `da` (3), `con` (3) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **2,071** | **1** | `a` (697), `de` (575), `em` (284), `com` (239), `para` (81) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **560** | **182,401** | `pe` (441), `de` (49), `în` (11), `cu` (11), `din` (8) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | 0 | 0 | — |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **12** | 0 | `de` (8), `a` (2), `per` (1), `sens` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **3** | 0 | `in` (1), `su` (1), `de` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **2** | 0 | `a` (2) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **217** | 0 | `de` (182), `d'` (10), `fors` (5), `à` (3), `a` (3) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **225** | 0 | `de` (200), `d'` (10), `à` (4), `a` (2), `par` (1) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **13** | 0 | `de` (5), `prop` (1), `seguien` (1), `de-` (1), `a-` (1) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **8,626** | **182,402** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q17-dom-and-nominal-case.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q17-dom-and-nominal-case.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>obj</code> with <code>case</code> (DOM)</th>
<th class="lang-ud"><code>Case</code> on <code>NOUN</code>/<code>PROPN</code></th>
<th class="lang-ud">Top <code>P.lemma</code> (<code>obj</code> with <code>case</code> (DOM))</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>807</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>a</code> (768), <code>de</code> (21), <code>per</code> (7), <code>amb</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>171</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>que</code> (152), <code>jusque</code> (8), <code>à</code> (8), <code>de</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>43</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (28), <code>touchant</code> (4), <code>par</code> (4), <code>avec</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>à</code> (4), <code>jusque</code> (3), <code>que</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>27</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>que</code> (15), <code>de</code> (10), <code>par</code> (1), <code>dans</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>45</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (25), <code>que</code> (15), <code>dans</code> (2), <code>à</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>29</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (21), <code>que</code> (6), <code>jusque</code> (1), <code>à</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>17</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (14), <code>que</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>6</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>5</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>de</code> (4), <code>a</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>7</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>de</code> (4), <code>par</code> (1), <code>devant</code> (1), <code>à</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>218</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>de</code> (196), <code>d&#x27;</code> (10), <code>à</code> (3), <code>a</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>5</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>à</code> (2), <code>de</code> (2), <code>depuis</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>212</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>de</code> (180), <code>d&#x27;</code> (10), <code>fors</code> (5), <code>a</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>32</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>a</code> (27), <code>de</code> (3), <code>arredor</code> (1), <code>pesar</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>67</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>a</code> (57), <code>de</code> (8), <code>por</code> (1), <code>ata</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>510</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>a</code> (376), <code>de</code> (41), <code>en</code> (14), <code>xa</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>da</code> (1), <code>&#x27;s</code> (1), <code>in</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>oltre</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>88</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (77), <code>in</code> (3), <code>a</code> (3), <code>senza</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>25</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (19), <code>a</code> (2), <code>da</code> (1), <code>con</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>a</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (4), <code>a</code> (1), <code>da</code> (1), <code>in</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (4), <code>a</code> (2), <code>contro</code> (1), <code>con</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>di</code> (1), <code>fino</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>5</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>a</code> (2), <code>quale</code> (1), <code>di</code> (1), <code>durante</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>12</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>de</code> (8), <code>a</code> (2), <code>per</code> (1), <code>sens</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>3</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>de</code> (2), <code>prop</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>10</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>de</code> (3), <code>seguien</code> (1), <code>de-</code> (1), <code>a-</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1,639</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>a</code> (588), <code>de</code> (434), <code>em</code> (253), <code>com</code> (194)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>300</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>de</code> (121), <code>a</code> (89), <code>com</code> (41), <code>em</code> (25)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>14</strong></td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt" style="text-align:left;"><code>de</code> (9), <code>em</code> (2), <code>a</code> (2), <code>até</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>104</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>de_</code> (64), <code>a</code> (9), <code>de</code> (9), <code>em_</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>11</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>a</code> (9), <code>sobre</code> (1), <code>de</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>3</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>de</code> (1), <code>em</code> (1), <code>com</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>423</strong></td>
<td class="lang-ro"><strong>37,212</strong></td>
<td class="lang-ro" style="text-align:left;"><code>pe</code> (383), <code>de</code> (19), <code>din</code> (5), <code>în</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>52</strong></td>
<td class="lang-ro"><strong>28,442</strong></td>
<td class="lang-ro" style="text-align:left;"><code>pe</code> (39), <code>de</code> (5), <code>în</code> (4), <code>la</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>85</strong></td>
<td class="lang-ro"><strong>116,747</strong></td>
<td class="lang-ro" style="text-align:left;"><code>de</code> (25), <code>pe</code> (19), <code>cu</code> (9), <code>la</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>3</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>in</code> (1), <code>su</code> (1), <code>de</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>2</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>a</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>2,436</strong></td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>a</code> (2,409), <code>de</code> (22), <code>con</code> (3), <code>en</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>1,152</strong></td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>a</code> (1,141), <code>de</code> (6), <code>alrededor</code> (1), <code>hasta</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>25</strong></td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>a</code> (15), <code>de</code> (8), <code>según</code> (1), <code>do</code> (1)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (13 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s2`): En aquest temps , el Palau ha acollit 13 activitats diverses , a banda de els certàmens firals de gran format , algunes de les quals no s' han **obert** **a** el **públic** .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s8`): … la Defensoría de el Pueblo para evitar que el Congresillo **designe** " a dedo " mañana , viernes , **a** la nueva **directiva** de el Consejo …
- **`fr-GSD`** (`fr-ud-dev_00056`): La junk-food rend **aussi** accro **que** les **drogues** dures !
- **`gl-TreeGal`** (`95`): … necesidade de unir se , " como factor necesario para **derrotar** **a** **Fraga** " .
- **`it-ISDT`** (`isst_tanl-2664`): Non c' è reato " , sorride De Maio che quest' anno tra sacro e profano ha **avuto** un bel **da** **fare** .
- **`pt-Bosque`** (`CF876-7`): 1) o esgotamento de o modelo **baseado** **em** a **intervenção** de o Estado -- proteção contra a competição externa , regimes especiais …
- **`ro-RRT`** (`dev-7`): … prezentul , în care caz nu l- ar mai fi **ascultat** nimeni **pe** **el** , ori avea să fie altfel decât prezentul , așa că demersul …
- **`oc-TTB`** (`Wiki_Tambornet_languedocien.conllu.s33`): La mandolina s' utiliza pas que per l' engatjament e per **permetre** **a** la **pelòta** d' anar pus luènh pus aisidament e per li balhar un efièch .
- **`sc-ContSar`** (`NEW-casteddu-wiki-21`): **Pigada** de is austrianus **in** su **1708** e torrada a cunchistai de is spanniolus in su 1717 , est assinnada cun totu sa Sardinnia a su Duca de Savòia in su 1720 .
- **`scn-STB`** (`amarasapi_44`): Nardu **ajutau** **a** **Giuvannuzza** a scìnniri e nun fìciru mancu na vintina di passi ca na màchina famigghiari si parchijau davanzi a iḍḍi a l' autra banna di la strata .
- **`fro-ALTM`** (`1314_Atir_1_1_32_1_1`): … , l' en doit savoir que , se tel homme **baille** de son fieu **a** **louage** a terme et il muert , tout ira en la …
- **`frm-ALTM`** (`1425_Style_1_4_1_1_8`): … le dit querellant pourra dire qu' il ne veult point **faire** **d'** **amende** , et que il requiert une loy ; laquelle le viconte se c' …
- **`pro-CronOc`** (`13th_Lagrasse_1521`): E , domentre que **parlavon** **d'** aquestas **paraulas** entre ssi , Falco de Montesclayre , e l' avesque de Carcassona …

</details>

</details>
