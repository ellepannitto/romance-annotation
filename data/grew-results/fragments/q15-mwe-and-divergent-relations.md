<details id="q15-mwe-and-divergent-relations" class="ud-texts-box grew-query-box">
<summary><strong>15. MWEs &amp; inconsistently used relations (<code>fixed</code>, <code>flat</code>, <code>compound</code>, <code>appos</code>, <code>list</code>, <code>dislocated</code>)</strong> — 7 patterns · 54,581 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q15-mwe-and-divergent-relations.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q15-mwe-and-divergent-relations.csv)

Audits relations flagged as inconsistently used across Romance treebanks (`fixed`, `flat` vs. `flat:name`, `compound`, `appos`, `list`, `dislocated`).

### Grew Queries

#### 1. `fixed`

```text
pattern { X -[fixed]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bfixed%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. Bare `flat`

```text
pattern { X -[flat]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bflat%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `flat:name`

```text
pattern { X -[flat:name]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bflat%3Aname%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `compound`

```text
pattern { X -[compound]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bcompound%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `appos`

```text
pattern { X -[appos]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bappos%5D-%3E%20Y%20%7D&clust1_key=Y.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 6. `list`

```text
pattern { X -[list]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Blist%5D-%3E%20Y%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 7. `dislocated`

```text
pattern { X -[dislocated]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bdislocated%5D-%3E%20Y%20%7D&clust1_key=Y.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `fixed` | Bare `flat` | `flat:name` | `compound` | `appos` | `list` | `dislocated` | Top `X.upos` (`fixed`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **6,987** | **18,013** | 0 | **2,620** | **7,687** | 0 | **24** | `ADP` (3,220), `ADV` (1,249), `SCONJ` (854), `NOUN` (764), `PRON` (391) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **7,789** | **21,765** | **200** | **1,849** | **16,624** | **21** | **158** | `ADP` (3,327), `ADV` (2,279), `NOUN` (709), `SCONJ` (438), `ADJ` (322) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **6,335** | **2,666** | **8,901** | **137** | **7,957** | 0 | **289** | `ADP` (3,359), `ADV` (1,605), `DET` (454), `PRON` (411), `CCONJ` (191) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **656** | **185** | **587** | **194** | **377** | **11** | 0 | `ADP` (395), `ADV` (123), `VERB` (67), `NOUN` (25), `SCONJ` (14) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **3,023** | **2,820** | **10,264** | **2,087** | **4,016** | **273** | **588** | `ADV` (1,765), `ADP` (803), `NOUN` (346), `SCONJ` (33), `CCONJ` (14) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **14,498** | **29,817** | **19,329** | **408** | **14,430** | **592** | **123** | `ADP` (7,377), `ADV` (3,171), `NUM` (1,312), `DET` (806), `PRON` (487) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **11,843** | **2,439** | 0 | **406** | **6,175** | **11** | 0 | `ADP` (9,648), `ADV` (1,245), `NOUN` (207), `SCONJ` (194), `VERB` (183) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **152** | **9** | 0 | 0 | **23** | 0 | **15** | `ADP` (93), `ADV` (51), `PRON` (4), `NOUN` (2), `VERB` (1) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **253** | **196** | 0 | **5** | **99** | 0 | **87** | `ADP` (133), `ADV` (78), `DET` (10), `CCONJ` (7), `SCONJ` (7) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **73** | **27** | **40** | **4** | **35** | 0 | **16** | `ADP` (49), `PRON` (8), `ADV` (6), `SCONJ` (4), `VERB` (4) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **66** | 0 | **27** | **9** | **19** | 0 | **11** | `ADV` (57), `ADP` (8), `INTJ` (1) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **1,105** | **1,080** | **76** | **2** | **650** | 0 | **278** | `ADV` (826), `ADP` (234), `SCONJ` (33), `PRON` (8), `DET` (3) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **656** | **587** | **322** | 0 | **606** | 0 | **113** | `ADV` (413), `ADP` (180), `SCONJ` (21), `PRON` (15), `VERB` (14) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **1,145** | **1,135** | 0 | 0 | **366** | 0 | **53** | `ADV` (453), `ADP` (422), `SCONJ` (142), `PRON` (97), `VERB` (11) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **54,581** | **80,739** | **39,746** | **7,721** | **59,064** | **908** | **1,755** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q15-mwe-and-divergent-relations.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q15-mwe-and-divergent-relations.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>fixed</code></th>
<th class="lang-ud">Bare <code>flat</code></th>
<th class="lang-ud"><code>flat:name</code></th>
<th class="lang-ud"><code>compound</code></th>
<th class="lang-ud"><code>appos</code></th>
<th class="lang-ud"><code>list</code></th>
<th class="lang-ud"><code>dislocated</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>fixed</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>6,987</strong></td>
<td class="lang-ca"><strong>18,013</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>2,620</strong></td>
<td class="lang-ca"><strong>7,687</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>24</strong></td>
<td class="lang-ca" style="text-align:left;"><code>ADP</code> (3,220), <code>ADV</code> (1,249), <code>SCONJ</code> (854), <code>NOUN</code> (764)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>3,077</strong></td>
<td class="lang-fr"><strong>16</strong></td>
<td class="lang-fr"><strong>7,004</strong></td>
<td class="lang-fr"><strong>6</strong></td>
<td class="lang-fr"><strong>6,323</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>50</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (1,963), <code>ADV</code> (723), <code>DET</code> (185), <code>PRON</code> (83)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>793</strong></td>
<td class="lang-fr"><strong>2,377</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>349</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>53</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (313), <code>ADV</code> (228), <code>PRON</code> (176), <code>DET</code> (33)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>531</strong></td>
<td class="lang-fr"><strong>2</strong></td>
<td class="lang-fr"><strong>808</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>521</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>11</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (329), <code>ADV</code> (114), <code>PRON</code> (58), <code>DET</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>756</strong></td>
<td class="lang-fr"><strong>22</strong></td>
<td class="lang-fr"><strong>31</strong></td>
<td class="lang-fr"><strong>14</strong></td>
<td class="lang-fr"><strong>87</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (269), <code>ADV</code> (225), <code>DET</code> (99), <code>CCONJ</code> (81)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>672</strong></td>
<td class="lang-fr"><strong>95</strong></td>
<td class="lang-fr"><strong>164</strong></td>
<td class="lang-fr"><strong>44</strong></td>
<td class="lang-fr"><strong>257</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>4</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (220), <code>ADV</code> (181), <code>DET</code> (92), <code>CCONJ</code> (80)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>178</strong></td>
<td class="lang-fr"><strong>138</strong></td>
<td class="lang-fr"><strong>61</strong></td>
<td class="lang-fr"><strong>66</strong></td>
<td class="lang-fr"><strong>67</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>11</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (70), <code>ADV</code> (66), <code>PRON</code> (24), <code>NOUN</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>242</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>252</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>278</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>3</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (160), <code>ADV</code> (46), <code>NOUN</code> (13), <code>PRON</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>46</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>581</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>55</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>139</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (19), <code>DET</code> (16), <code>ADV</code> (7), <code>PRON</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>40</strong></td>
<td class="lang-fr"><strong>16</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>7</strong></td>
<td class="lang-fr"><strong>20</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>17</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADP</code> (16), <code>ADV</code> (15), <code>DET</code> (4), <code>VERB</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>75</strong></td>
<td class="lang-frm"><strong>10</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>9</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>4</strong></td>
<td class="lang-frm" style="text-align:left;"><code>ADP</code> (31), <code>ADV</code> (28), <code>PRON</code> (9), <code>DET</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>581</strong></td>
<td class="lang-frm"><strong>577</strong></td>
<td class="lang-frm"><strong>322</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>597</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>109</strong></td>
<td class="lang-frm" style="text-align:left;"><code>ADV</code> (385), <code>ADP</code> (149), <code>SCONJ</code> (21), <code>VERB</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>154</strong></td>
<td class="lang-fro"><strong>1</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>3</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>9</strong></td>
<td class="lang-fro" style="text-align:left;"><code>ADP</code> (76), <code>ADV</code> (70), <code>PRON</code> (6), <code>DET</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>951</strong></td>
<td class="lang-fro"><strong>1,079</strong></td>
<td class="lang-fro"><strong>76</strong></td>
<td class="lang-fro"><strong>2</strong></td>
<td class="lang-fro"><strong>647</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>269</strong></td>
<td class="lang-fro" style="text-align:left;"><code>ADV</code> (756), <code>ADP</code> (158), <code>SCONJ</code> (33), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>261</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>325</strong></td>
<td class="lang-gl"><strong>25</strong></td>
<td class="lang-gl"><strong>103</strong></td>
<td class="lang-gl"><strong>8</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADP</code> (143), <code>ADV</code> (53), <code>VERB</code> (29), <code>NOUN</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>395</strong></td>
<td class="lang-gl"><strong>1</strong></td>
<td class="lang-gl"><strong>262</strong></td>
<td class="lang-gl"><strong>23</strong></td>
<td class="lang-gl"><strong>256</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADP</code> (252), <code>ADV</code> (70), <code>VERB</code> (38), <code>NOUN</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>184</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>146</strong></td>
<td class="lang-gl"><strong>18</strong></td>
<td class="lang-gl"><strong>3</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>1,023</strong></td>
<td class="lang-it"><strong>592</strong></td>
<td class="lang-it"><strong>3,484</strong></td>
<td class="lang-it"><strong>757</strong></td>
<td class="lang-it"><strong>916</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>32</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (724), <code>ADP</code> (184), <code>NOUN</code> (99), <code>SCONJ</code> (5)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>941</strong></td>
<td class="lang-it"><strong>863</strong></td>
<td class="lang-it"><strong>2,934</strong></td>
<td class="lang-it"><strong>688</strong></td>
<td class="lang-it"><strong>2,019</strong></td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it"><strong>51</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (584), <code>ADP</code> (172), <code>NOUN</code> (165), <code>ADJ</code> (8)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>16</strong></td>
<td class="lang-it"><strong>37</strong></td>
<td class="lang-it"><strong>112</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>68</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>6</strong></td>
<td class="lang-it" style="text-align:left;"><code>CCONJ</code> (8), <code>ADP</code> (5), <code>ADV</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>99</strong></td>
<td class="lang-it"><strong>24</strong></td>
<td class="lang-it"><strong>50</strong></td>
<td class="lang-it"><strong>14</strong></td>
<td class="lang-it"><strong>29</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>98</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (56), <code>ADP</code> (34), <code>SCONJ</code> (4), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>28</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>14</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it" style="text-align:left;"><code>SCONJ</code> (12), <code>ADP</code> (9), <code>ADV</code> (6), <code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>87</strong></td>
<td class="lang-it"><strong>54</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>89</strong></td>
<td class="lang-it"><strong>37</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (51), <code>ADP</code> (27), <code>NOUN</code> (5), <code>VERB</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>174</strong></td>
<td class="lang-it"><strong>230</strong></td>
<td class="lang-it"><strong>366</strong></td>
<td class="lang-it"><strong>185</strong></td>
<td class="lang-it"><strong>78</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ADP</code> (131), <code>ADV</code> (25), <code>NOUN</code> (10), <code>NUM</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>86</strong></td>
<td class="lang-it"><strong>61</strong></td>
<td class="lang-it"><strong>433</strong></td>
<td class="lang-it"><strong>63</strong></td>
<td class="lang-it"><strong>91</strong></td>
<td class="lang-it"><strong>5</strong></td>
<td class="lang-it"><strong>43</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (56), <code>ADP</code> (19), <code>NOUN</code> (10), <code>NUM</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>230</strong></td>
<td class="lang-it"><strong>453</strong></td>
<td class="lang-it"><strong>2,686</strong></td>
<td class="lang-it"><strong>210</strong></td>
<td class="lang-it"><strong>535</strong></td>
<td class="lang-it"><strong>262</strong></td>
<td class="lang-it"><strong>141</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (103), <code>ADP</code> (97), <code>NOUN</code> (10), <code>INTJ</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>147</strong></td>
<td class="lang-it"><strong>481</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>48</strong></td>
<td class="lang-it"><strong>97</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ADP</code> (76), <code>ADV</code> (62), <code>DET</code> (4), <code>NOUN</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>192</strong></td>
<td class="lang-it"><strong>25</strong></td>
<td class="lang-it"><strong>196</strong></td>
<td class="lang-it"><strong>33</strong></td>
<td class="lang-it"><strong>132</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>207</strong></td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (95), <code>ADP</code> (49), <code>NOUN</code> (42), <code>VERB</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>152</strong></td>
<td class="lang-lij"><strong>9</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>23</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>15</strong></td>
<td class="lang-lij" style="text-align:left;"><code>ADP</code> (93), <code>ADV</code> (51), <code>PRON</code> (4), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>253</strong></td>
<td class="lang-oc"><strong>196</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>5</strong></td>
<td class="lang-oc"><strong>99</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>87</strong></td>
<td class="lang-oc" style="text-align:left;"><code>ADP</code> (133), <code>ADV</code> (78), <code>DET</code> (10), <code>CCONJ</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>402</strong></td>
<td class="lang-pro"><strong>675</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>110</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>24</strong></td>
<td class="lang-pro" style="text-align:left;"><code>ADP</code> (145), <code>ADV</code> (142), <code>SCONJ</code> (67), <code>PRON</code> (32)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>743</strong></td>
<td class="lang-pro"><strong>460</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>256</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro"><strong>29</strong></td>
<td class="lang-pro" style="text-align:left;"><code>ADV</code> (311), <code>ADP</code> (277), <code>SCONJ</code> (75), <code>PRON</code> (65)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1,657</strong></td>
<td class="lang-pt"><strong>471</strong></td>
<td class="lang-pt"><strong>5,652</strong></td>
<td class="lang-pt"><strong>367</strong></td>
<td class="lang-pt"><strong>3,072</strong></td>
<td class="lang-pt"><strong>19</strong></td>
<td class="lang-pt"><strong>9</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (729), <code>ADV</code> (497), <code>DET</code> (178), <code>SCONJ</code> (117)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>1,162</strong></td>
<td class="lang-pt"><strong>5,353</strong></td>
<td class="lang-pt"><strong>2,032</strong></td>
<td class="lang-pt"><strong>21</strong></td>
<td class="lang-pt"><strong>6,009</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (482), <code>ADV</code> (480), <code>DET</code> (85), <code>CCONJ</code> (38)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>313</strong></td>
<td class="lang-pt"><strong>162</strong></td>
<td class="lang-pt"><strong>153</strong></td>
<td class="lang-pt"><strong>20</strong></td>
<td class="lang-pt"><strong>285</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (179), <code>ADV</code> (69), <code>AUX</code> (20), <code>SCONJ</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>4,974</strong></td>
<td class="lang-pt"><strong>23,547</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>54</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (2,034), <code>NUM</code> (1,293), <code>ADV</code> (953), <code>NOUN</code> (420)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>3,793</strong></td>
<td class="lang-pt"><strong>83</strong></td>
<td class="lang-pt"><strong>5,701</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>2,406</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (2,669), <code>ADV</code> (526), <code>VERB</code> (207), <code>DET</code> (188)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>1,346</strong></td>
<td class="lang-pt"><strong>90</strong></td>
<td class="lang-pt"><strong>3,356</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,039</strong></td>
<td class="lang-pt"><strong>27</strong></td>
<td class="lang-pt"><strong>76</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (730), <code>ADV</code> (288), <code>PRON</code> (158), <code>DET</code> (94)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>664</strong></td>
<td class="lang-pt"><strong>58</strong></td>
<td class="lang-pt"><strong>1,469</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>446</strong></td>
<td class="lang-pt"><strong>9</strong></td>
<td class="lang-pt"><strong>1</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (281), <code>ADV</code> (221), <code>PRON</code> (126), <code>DET</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>172</strong></td>
<td class="lang-pt"><strong>17</strong></td>
<td class="lang-pt"><strong>262</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>86</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>15</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (94), <code>ADV</code> (34), <code>PRON</code> (24), <code>DET</code> (12)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>136</strong></td>
<td class="lang-pt"><strong>22</strong></td>
<td class="lang-pt"><strong>13</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>11</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>16</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (73), <code>DET</code> (22), <code>ADV</code> (17), <code>PRON</code> (13)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>281</strong></td>
<td class="lang-pt"><strong>14</strong></td>
<td class="lang-pt"><strong>691</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>1,022</strong></td>
<td class="lang-pt"><strong>537</strong></td>
<td class="lang-pt"><strong>5</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ADP</code> (106), <code>ADV</code> (86), <code>PRON</code> (60), <code>DET</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>5,017</strong></td>
<td class="lang-ro"><strong>1,500</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>69</strong></td>
<td class="lang-ro"><strong>1,139</strong></td>
<td class="lang-ro"><strong>10</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>ADP</code> (4,010), <code>ADV</code> (599), <code>SCONJ</code> (114), <code>NOUN</code> (90)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>3,233</strong></td>
<td class="lang-ro"><strong>393</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>9</strong></td>
<td class="lang-ro"><strong>1,539</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>ADP</code> (2,178), <code>ADV</code> (583), <code>VERB</code> (181), <code>NOUN</code> (116)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>3,593</strong></td>
<td class="lang-ro"><strong>546</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>328</strong></td>
<td class="lang-ro"><strong>3,497</strong></td>
<td class="lang-ro"><strong>1</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>ADP</code> (3,460), <code>ADV</code> (63), <code>SCONJ</code> (49), <code>CCONJ</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>73</strong></td>
<td class="lang-sc"><strong>27</strong></td>
<td class="lang-sc"><strong>40</strong></td>
<td class="lang-sc"><strong>4</strong></td>
<td class="lang-sc"><strong>35</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>16</strong></td>
<td class="lang-sc" style="text-align:left;"><code>ADP</code> (49), <code>PRON</code> (8), <code>ADV</code> (6), <code>SCONJ</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>66</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>27</strong></td>
<td class="lang-scn"><strong>9</strong></td>
<td class="lang-scn"><strong>19</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>11</strong></td>
<td class="lang-scn" style="text-align:left;"><code>ADV</code> (57), <code>ADP</code> (8), <code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>4,893</strong></td>
<td class="lang-es"><strong>14,328</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1,424</strong></td>
<td class="lang-es"><strong>7,524</strong></td>
<td class="lang-es"><strong>21</strong></td>
<td class="lang-es"><strong>103</strong></td>
<td class="lang-es" style="text-align:left;"><code>ADP</code> (2,575), <code>ADV</code> (871), <code>NOUN</code> (537), <code>SCONJ</code> (258)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>2,618</strong></td>
<td class="lang-es"><strong>7,427</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>393</strong></td>
<td class="lang-es"><strong>8,760</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>54</strong></td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (1,346), <code>ADP</code> (621), <code>NOUN</code> (168), <code>SCONJ</code> (157)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>200</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es"><strong>200</strong></td>
<td class="lang-es"><strong>15</strong></td>
<td class="lang-es"><strong>320</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es" style="text-align:left;"><code>ADP</code> (105), <code>ADV</code> (45), <code>SCONJ</code> (22), <code>VERB</code> (16)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>78</strong></td>
<td class="lang-es"><strong>9</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>17</strong></td>
<td class="lang-es"><strong>20</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADP</code> (26), <code>ADV</code> (17), <code>PRON</code> (12), <code>DET</code> (10)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s6`): En aquests primers cinc mesos d' any , el Palau Firal ha acollit 13 activitats , **a** **més** de els certàmens firals .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s1`): … que llegó hace 16 meses a el poder de explotar **a** **el** máximo su oratoria y acusado por sus detractores de incontinencia verbal , enmudeció desde …
- **`fr-GSD`** (`fr-ud-dev_00010`): … a fait encore une fois l' objet de sévères reproches **quant** **à** son soutien inconditionnel à le Maroc dans le dossier de le Sahara occidental qui …
- **`gl-TreeGal`** (`47`): … a publicación de algúns de os seus títulos e , **xunto** **con** a súa morte , deploramos que en vida Cabrera Infante , de xeito expreso …
- **`it-ISDT`** (`isst_tanl-1073`): Subito dopo l' arresto Orejuela è stato trasferito a Bogotà , dove **prima** **ancora** di sottopor lo a l' interrogatorio da parte di i magistrati è stato esibito a i giornalisti .
- **`pt-Bosque`** (`CF876-6`): **Pelo** **menos** três acontecimentos podem ser destacados por o seu papel indutor de transformações :
- **`ro-RRT`** (`dev-1`): Într- o zi senină și friguroasă de aprilie , **pe** **când** ceasurile băteau ora treisprezece , Winston Smith , cu bărbia înfundată în piept pentru …
- **`lij-GLT`** (`bdl-c00-p003-s001`): … , à a quæ daggo replica , e no capiscio **comm'** **a** l' é che no m' aggiæ mandou o conto de sta spediçion insemme à …
- **`oc-TTB`** (`Bodon_Drac_2_languedocien.conllu.s48`): Las estelas dins lo cèl beluguejavan **mai** **que** pus .
- **`sc-ContSar`** (`casteddu-wiki-2`): Tenit assumancu 150.000 abitadoris , **intamis** **chi** sa Cittadi Metropolitana sua ( chi abarcat is comunus de Su Masi , Assèmini …
- **`scn-STB`** (`amarasapi_6`): Comu potti diri palora , Nardu si firrijau **agghiri** **di** Giuvannuzza : a sbinturata stava assittata comu pitrificata .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … jor que il l' a achatée comme son meuble , **sans** **ce** que l' en le puist rapeler par don desavenant mes , se il l' …
- **`frm-ALTM`** (`1425_Style_1_2_1_1_7`): **Toutes** **voyes** ce fault en Normendie ,
- **`pro-CronOc`** (`13th_Lagrasse_1230`): **Per** **estiers** cresatz que Karles ha donada Narbona ad .I. N' Aymeric que es de los pus nobles baros de Franssa e de los pus pros segon que ey ausit comtar .

</details>

</details>
