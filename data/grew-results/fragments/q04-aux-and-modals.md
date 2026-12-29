<details id="q04-aux-and-modals" class="ud-texts-box grew-query-box">
<summary><strong>04. Auxiliaries (<code>aux</code>, <code>aux:pass</code>, <code>aux:tense</code>, <code>aux:caus</code>) &amp; stale <code>auxpass</code></strong> — 5 patterns · 91,857 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q04-aux-and-modals.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q04-aux-and-modals.csv)

Compares auxiliary dependency relations and lemma inventories across all 51 treebanks: bare `aux` vs. French `aux:tense` & `aux:caus`, passive `aux:pass` vs. stale UD v1 `auxpass`, and modal verbs tagged as `AUX`.

### Grew Queries

#### 1. Bare `aux`

```text
pattern { V -[aux]-> A; A [upos=AUX] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Baux%5D-%3E%20A%3B%20A%20%5Bupos%3DAUX%5D%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `aux:tense`

```text
pattern { V -[aux:tense]-> A }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Baux%3Atense%5D-%3E%20A%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `aux:pass`

```text
pattern { V -[aux:pass]-> A }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Baux%3Apass%5D-%3E%20A%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. Stale `auxpass`

```text
pattern { V -[auxpass]-> A }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bauxpass%5D-%3E%20A%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `aux:caus`

```text
pattern { V -[aux:caus]-> A }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Baux%3Acaus%5D-%3E%20A%20%7D&clust1_key=A.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | Bare `aux` | `aux:tense` | `aux:pass` | Stale `auxpass` | `aux:caus` | Top `A.lemma` (Bare `aux`) |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **16,002** | 0 | **737** | 0 | 0 | `haver` (7,463), `anar` (6,934), `poder` (1,264), `estar` (275), `saber` (37) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **9,913** | 0 | **2,968** | 0 | 0 | `haber` (6,159), `poder` (2,277), `deber` (707), `estar` (669), `ser` (51) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **1,319** | **7,361** | **5,973** | 0 | **352** | `avoir` (1,020), `être` (170), `faire` (72), `avoer` (13), `voir` (12) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **1,500** | 0 | **87** | 0 | 0 | `poder` (636), `deber` (274), `ser` (206), `ter` (89), `estar` (87) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **19,141** | 0 | **5,503** | 0 | 0 | `avere` (7,313), `essere` (5,570), `potere` (3,058), `dovere` (1,883), `volere` (711) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **5,667** | 0 | **9,233** | 0 | 0 | `ter` (1,664), `ir` (1,287), `estar` (1,189), `haver` (266), `dever` (228) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **28,703** | 0 | **4,162** | 0 | 0 | `avea` (19,977), `vrea` (7,260), `fi` (835), `putea` (612), `ști` (12) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **206** | 0 | **16** | 0 | 0 | `avei` (89), `ëse` (78), `poei` (26), `voei` (6), `dovei` (5) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **355** | 0 | 0 | 0 | 0 | `aver` (166), `èsser` (160), `èstre` (19), `estar` (7), `èster` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **251** | 0 | **30** | 0 | 0 | `àere` (130), `èssere` (71), `pòdere` (28), `dèpere` (20), `chèrrere` (1) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **213** | 0 | **11** | 0 | 0 | `aviri` (83), `putiri` (52), `vuliri` (32), `stari` (24), `essiri` (20) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **5,155** | 0 | **1,591** | 0 | 0 | `avoir` (1,759), `estre` (658), `pouvoir` (463), `devoir` (377), `pöoir` (222) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **2,544** | 0 | **1,250** | 0 | 0 | `avoir` (934), `pouvoir` (273), `être` (227), `devoir` (146), `est` (89) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **888** | 0 | **1,409** | 0 | 0 | `aver` (240), `eser` (86), `aura` (77), `a` (39), `es` (34) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **91,857** | **7,361** | **32,970** | **0** | **352** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q04-aux-and-modals.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q04-aux-and-modals.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">Bare <code>aux</code></th>
<th class="lang-ud"><code>aux:tense</code></th>
<th class="lang-ud"><code>aux:pass</code></th>
<th class="lang-ud">Stale <code>auxpass</code></th>
<th class="lang-ud"><code>aux:caus</code></th>
<th class="lang-ud">Top <code>A.lemma</code> (Bare <code>aux</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>16,002</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>737</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>haver</code> (7,463), <code>anar</code> (6,934), <code>poder</code> (1,264), <code>estar</code> (275)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>10</strong></td>
<td class="lang-fr"><strong>3,838</strong></td>
<td class="lang-fr"><strong>3,401</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>250</strong></td>
<td class="lang-fr" style="text-align:left;"><code>voir</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>977</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>846</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>avoir</code> (779), <code>être</code> (123), <code>faire</code> (72), <code>sum</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr"><strong>948</strong></td>
<td class="lang-fr"><strong>759</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>34</strong></td>
<td class="lang-fr" style="text-align:left;"><code>voir</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1,012</strong></td>
<td class="lang-fr"><strong>105</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>16</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>5</strong></td>
<td class="lang-fr"><strong>492</strong></td>
<td class="lang-fr"><strong>134</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>27</strong></td>
<td class="lang-fr" style="text-align:left;"><code>avoir</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>283</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>241</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>13</strong></td>
<td class="lang-fr" style="text-align:left;"><code>avoir</code> (236), <code>être</code> (47)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr"><strong>568</strong></td>
<td class="lang-fr"><strong>226</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr" style="text-align:left;"><code>voir</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>503</strong></td>
<td class="lang-fr"><strong>247</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>3</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>42</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>14</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>avoer</code> (13), <code>étre</code> (8), <code>avant</code> (5), <code>avér</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>124</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>118</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>devoir</code> (45), <code>avoir</code> (39), <code>pouvoir</code> (27), <code>être</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>2,420</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>1,132</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>avoir</code> (895), <code>pouvoir</code> (246), <code>être</code> (214), <code>devoir</code> (101)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>434</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>322</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>avoir</code> (189), <code>devoir</code> (135), <code>pouvoir</code> (82), <code>être</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>4,721</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>1,269</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>avoir</code> (1,570), <code>estre</code> (658), <code>pouvoir</code> (381), <code>devoir</code> (242)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>177</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>37</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>poder</code> (59), <code>ir</code> (30), <code>ter</code> (25), <code>estar</code> (21)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>126</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>50</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>poder</code> (67), <code>estar</code> (21), <code>ter</code> (19), <code>deber</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>1,197</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>poder</code> (510), <code>deber</code> (251), <code>ser</code> (204), <code>haber</code> (47)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>6,036</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2,234</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (2,215), <code>essere</code> (1,812), <code>potere</code> (1,117), <code>dovere</code> (541)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>5,377</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,701</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (2,187), <code>essere</code> (1,685), <code>potere</code> (634), <code>dovere</code> (561)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>1,094</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>444</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (388), <code>avere</code> (335), <code>potere</code> (245), <code>dovere</code> (66)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>719</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>55</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (280), <code>essere</code> (175), <code>potere</code> (111), <code>dovere</code> (84)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>455</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (298), <code>essere</code> (93), <code>stare</code> (24), <code>volere</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>715</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (242), <code>avere</code> (160), <code>dovere</code> (99), <code>potere</code> (96)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>936</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>521</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (311), <code>potere</code> (217), <code>essere</code> (206), <code>dovere</code> (144)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>533</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>40</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (230), <code>essere</code> (125), <code>potere</code> (64), <code>dovere</code> (50)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>2,088</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>152</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (867), <code>essere</code> (556), <code>potere</code> (270), <code>dovere</code> (226)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>463</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>222</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>avere</code> (236), <code>essere</code> (107), <code>potere</code> (71), <code>dovere</code> (23)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>725</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>132</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>potere</code> (222), <code>avere</code> (194), <code>essere</code> (181), <code>dovere</code> (76)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>206</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>16</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>avei</code> (89), <code>ëse</code> (78), <code>poei</code> (26), <code>voei</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>355</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>aver</code> (166), <code>èsser</code> (160), <code>èstre</code> (19), <code>estar</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>320</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>212</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>aver</code> (234), <code>eser</code> (86)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>568</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>1,197</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>aura</code> (77), <code>a</code> (39), <code>es</code> (34), <code>ave</code> (33)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1,019</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,210</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (503), <code>ir</code> (341), <code>estar</code> (133), <code>haver</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>2,265</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>2,446</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (488), <code>ir</code> (408), <code>estar</code> (296), <code>dever</code> (221)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>250</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>241</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (59), <code>poder</code> (45), <code>estar</code> (31), <code>tinha</code> (16)</td>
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
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>581</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>3,394</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>estar</code> (350), <code>ter</code> (128), <code>ir</code> (51), <code>ser</code> (40)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>806</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>993</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (261), <code>ir</code> (217), <code>estar</code> (199), <code>haver</code> (68)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>174</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>775</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (124), <code>haver</code> (29), <code>estar</code> (11), <code>vir</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>75</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>54</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ir</code> (33), <code>ter</code> (24), <code>vir</code> (11), <code>estar</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>83</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>19</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ter</code> (32), <code>ir</code> (24), <code>estar</code> (13), <code>haver</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>414</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>101</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ir</code> (198), <code>estar</code> (152), <code>ter</code> (45), <code>ser</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>4,624</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,757</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>avea</code> (3,778), <code>vrea</code> (546), <code>fi</code> (300)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>1,986</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,076</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>avea</code> (1,719), <code>vrea</code> (154), <code>fi</code> (113)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>22,093</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>1,329</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>avea</code> (14,480), <code>vrea</code> (6,560), <code>putea</code> (612), <code>fi</code> (422)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>251</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>30</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>àere</code> (130), <code>èssere</code> (71), <code>pòdere</code> (28), <code>dèpere</code> (20)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>213</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>11</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>aviri</code> (83), <code>putiri</code> (52), <code>vuliri</code> (32), <code>stari</code> (24)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>6,339</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>922</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>haber</code> (4,183), <code>poder</code> (1,283), <code>deber</code> (512), <code>estar</code> (300)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>3,233</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1,908</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>haber</code> (1,819), <code>poder</code> (915), <code>estar</code> (299), <code>deber</code> (181)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>301</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>94</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>haber</code> (150), <code>poder</code> (65), <code>estar</code> (61), <code>deber</code> (14)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>40</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>44</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>poder</code> (14), <code>estar</code> (9), <code>haber</code> (7), <code>ser</code> (5)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s1`): Fundació Privada Fira de Manresa **ha** **fet** un balanç de l' activitat de el Palau Firal durant els primers cinc mesos de l' any .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s7`): Miquilena , mientras tanto , se **ha** **convertido** una vez más desde que Chávez ocupa la Presidencia en el " comodín " de la partida , pues marcará la pauta sobre el inmediato futuro político .
- **`fr-GSD`** (`fr-ud-dev_00240`): Il commanda ensuite le Chicago ( CA-14 ) et se **vit** **confier** le commandement de la 14e division de sous-marins basée à Pearl Harbor .
- **`gl-TreeGal`** (`7`): … o autogoberno é de natureza fundamental e de que non **pode** ser **outorgado** nin limitado , os redactores de a proposta recibida por lo BNG defenden …
- **`it-ISDT`** (`isst_tanl-58`): I tre **avevano** da poco **lasciato** la cima e stavano cominciando la discesa .
- **`pt-Bosque`** (`CF885-1`): Apesar de **ter** **conseguido** a guarda de Natasha , Conceição está aflita .
- **`ro-RRT`** (`dev-7`): Din două una : ori viitorul **avea** să fie **la** fel cu prezentul , în care caz nu l- ar mai fi …
- **`lij-GLT`** (`bdl-c00-p003-s001`): Graçie de i çetroin , che me **son** **arrivæ** ; m' é arrivou ascì a vòstra lettia de a settemaña passâ , à …
- **`oc-TTB`** (`Jornalet_508_Atacs_languedocien.conllu.s5`): Las autoritats israelianas **an** pas **confirmat** cap de los dos atacs , mas o an fach de fonts diplomaticas …
- **`sc-ContSar`** (`casteddu-wiki-3`): **Est** **sedi** de s' artzipìscamu de s' Arcidiòtzesi de Casteddu puru .
- **`scn-STB`** (`amarasapi_5`): Nuḍḍu di li dui si la fidava a parrari , l' ùnici scrusci èranu i so ciati allintati e u ticchi-tacchi di lu muturi ca si **stava** **rifriddannu** .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): Premierement , l' en **doit** **savoir** que un homme qui achate terre la puet donner a qui que il veut …
- **`frm-ALTM`** (`1425_Style_1_2_1_1_6`): sur quoy est à noter que en France en accion personnel et civil , les nobles **doivent** estre **adjournés** hors VIIIe .
- **`pro-CronOc`** (`13th_Lagrasse_1230`): Per estiers cresatz que Karles **ha** **donada** Narbona ad .I. N' Aymeric que es de los pus nobles baros de Franssa e de los pus pros segon que ey ausit comtar .

</details>

</details>
