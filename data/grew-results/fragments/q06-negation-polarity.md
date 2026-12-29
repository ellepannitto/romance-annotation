<details id="q06-negation-polarity" class="ud-texts-box grew-query-box">
<summary><strong>06. Negation (<code>Polarity=Neg</code>, <code>PronType=Neg</code>, <code>advmod:neg</code>, French <code>ne</code>)</strong> — 6 patterns · 40,767 matches in 12/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q06-negation-polarity.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q06-negation-polarity.csv)

Audits sentence negation features and relations: `Polarity=Neg` UPOS distribution, Romanian's rule withholding `Polarity=Neg` from `PRON`/`DET`, Italian's `advmod:neg`, and French's `ne` (`PART` in `ParTUT` vs. `ADV` elsewhere).

### Grew Queries

#### 1. `Polarity=Neg` (all)

```text
pattern { X [Polarity=Neg] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPolarity%3DNeg%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `Polarity=Neg` on `PRON`/`DET`

```text
pattern { X [Polarity=Neg, upos=PRON|DET] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPolarity%3DNeg%2C%20upos%3DPRON%7CDET%5D%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `PronType=Neg`

```text
pattern { X [PronType=Neg] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5BPronType%3DNeg%5D%20%7D&clust1_key=X.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `advmod:neg`

```text
pattern { V -[advmod:neg]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Badvmod%3Aneg%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `ne` as `PART`

```text
pattern { X [lemma="ne", upos=PART] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5Blemma%3D%22ne%22%2C%20upos%3DPART%5D%20%7D&clust1_key=X.form" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 6. `ne` as `ADV`

```text
pattern { X [lemma="ne", upos=ADV] }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20%5Blemma%3D%22ne%22%2C%20upos%3DADV%5D%20%7D&clust1_key=X.form" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `Polarity=Neg` (all) | `Polarity=Neg` on `PRON`/`DET` | `PronType=Neg` | `advmod:neg` | `ne` as `PART` | `ne` as `ADV` | Top `X.upos` (`Polarity=Neg` (all)) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **2,992** | 0 | **1** | 0 | 0 | 0 | `ADV` (2,985), `INTJ` (7) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **5,991** | 0 | **805** | 0 | 0 | 0 | `ADV` (5,955), `CCONJ` (28), `INTJ` (4), `PART` (4) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **6,150** | 0 | **477** | 0 | **190** | **3,140** | `ADV` (5,948), `PART` (190), `SCONJ` (7), `INTJ` (5) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **515** | 0 | **47** | 0 | 0 | 0 | `ADV` (333), `PART` (120), `ADP` (47), `CCONJ` (15) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **176** | 0 | **8,863** | **1,465** | 0 | **39** | `ADV` (127), `INTJ` (48), `NOUN` (1) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **3,528** | 0 | **52** | 0 | 0 | 0 | `ADV` (3,526), `NOUN` (2) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **13,028** | 0 | **1,174** | 0 | 0 | **2** | `ADV` (8,509), `PART` (2,190), `SCONJ` (972), `VERB` (726), `CCONJ` (600) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | 0 | 0 | **18** | 0 | 0 | 0 | — |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | 0 | **1** | **19** | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **55** | 0 | 0 | 0 | 0 | 0 | `ADV` (55) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **2** | 0 | **157** | 0 | 0 | 0 | `INTJ` (2) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **5,119** | **195** | 0 | 0 | 0 | **1,402** | `ADV` (4,922), `PRON` (195), `CCONJ` (2) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,236** | 0 | **101** | 0 | 0 | **73** | `ADV` (1,236) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **1,975** | **221** | **39** | 0 | 0 | 0 | `ADV` (1,319), `CCONJ` (267), `ADP` (166), `DET` (158), `PRON` (63) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **40,767** | **416** | **11,734** | **1,465** | **191** | **4,675** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q06-negation-polarity.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q06-negation-polarity.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>Polarity=Neg</code> (all)</th>
<th class="lang-ud"><code>Polarity=Neg</code> on <code>PRON</code>/<code>DET</code></th>
<th class="lang-ud"><code>PronType=Neg</code></th>
<th class="lang-ud"><code>advmod:neg</code></th>
<th class="lang-ud"><code>ne</code> as <code>PART</code></th>
<th class="lang-ud"><code>ne</code> as <code>ADV</code></th>
<th class="lang-ud">Top <code>X.upos</code> (<code>Polarity=Neg</code> (all))</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>2,992</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca"><strong>1</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>ADV</code> (2,985), <code>INTJ</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>3,237</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>225</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1,636</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (3,233), <code>INTJ</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>287</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>644</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (287)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>792</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>54</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>405</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (791), <code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>500</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>68</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>78</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (497), <code>SCONJ</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>747</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>70</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>220</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (743), <code>SCONJ</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>315</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>44</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>190</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>PART</code> (190), <code>ADV</code> (125)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>221</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>16</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>128</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (221)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>51</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>28</strong></td>
<td class="lang-fr" style="text-align:left;"><code>ADV</code> (51)</td>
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
<td class="lang-fr"><strong>1</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>101</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>73</strong></td>
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,236</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>ADV</code> (1,236)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>383</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>282</strong></td>
<td class="lang-fro" style="text-align:left;"><code>ADV</code> (383)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>4,736</strong></td>
<td class="lang-fro"><strong>195</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>1,120</strong></td>
<td class="lang-fro" style="text-align:left;"><code>ADV</code> (4,539), <code>PRON</code> (195), <code>CCONJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>277</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADV</code> (215), <code>ADP</code> (47), <code>CCONJ</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>118</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>ADV</code> (118)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>120</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>47</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>PART</code> (120)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>15</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,971</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (15)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>39</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,950</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (29), <code>ADV</code> (9), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,493</strong></td>
<td class="lang-it"><strong>1,465</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>39</strong></td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>737</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>92</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (2), <code>ADV</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>221</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>328</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>299</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1,453</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>117</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ADV</code> (117)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>319</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij"><strong>18</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc"><strong>1</strong></td>
<td class="lang-oc"><strong>19</strong></td>
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>476</strong></td>
<td class="lang-pro"><strong>86</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>ADV</code> (333), <code>CCONJ</code> (56), <code>PRON</code> (45), <code>DET</code> (41)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>1,499</strong></td>
<td class="lang-pro"><strong>135</strong></td>
<td class="lang-pro"><strong>39</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>ADV</code> (986), <code>CCONJ</code> (211), <code>ADP</code> (165), <code>DET</code> (117)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>1,367</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>45</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADV</code> (1,367)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>1,490</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>7</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADV</code> (1,488), <code>NOUN</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>106</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADV</code> (106)</td>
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
<td class="lang-pt"><strong>565</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>ADV</code> (565)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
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
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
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
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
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
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>1,629</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>338</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>2</strong></td>
<td class="lang-ro" style="text-align:left;"><code>PART</code> (1,626), <code>ADV</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>1,535</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>49</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>SCONJ</code> (972), <code>PART</code> (563)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>9,864</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>787</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>ADV</code> (8,506), <code>VERB</code> (726), <code>CCONJ</code> (600), <code>AUX</code> (31)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>55</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>ADV</code> (55)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>2</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>157</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>INTJ</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>3,798</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>539</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (3,795), <code>INTJ</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>1,897</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>250</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (1,866), <code>CCONJ</code> (28), <code>PART</code> (2), <code>INTJ</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>130</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>2</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (128), <code>PART</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>166</strong></td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>14</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>ADV</code> (166)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (12 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s2`): En aquest temps , el Palau ha acollit 13 activitats diverses , a banda de els certàmens firals de gran format , algunes de les quals **no** s' han obert a el públic .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s8`): Si el TSJ **no** lo remedia a el admitir un recurso de la Defensoría de el Pueblo para evitar …
- **`fr-GSD`** (`fr-ud-dev_00008`): Les compagnies aériennes à bas coût **ne** connaissent pas la crise .
- **`gl-TreeGal`** (`7`): … a o autogoberno é de natureza fundamental e de que **non** pode ser outorgado nin limitado , os redactores de a proposta recibida por lo BNG …
- **`it-ISDT`** (`isst_tanl-864`): " Ma **no** , non è così - replica Ante - .
- **`pt-Bosque`** (`CF876-2`): Já **não** é correto pensar que o progresso técnico é um privilégio de as grandes empresas
- **`ro-RRT`** (`dev-1`): … iute prin ușile de sticlă ale Blocului Victoria , deși **nu** destul de repede pentru a împiedica un vârtej de praf și nisip să pătrundă o …
- **`sc-ContSar`** (`NEW-casteddu-wiki-6`): Infatis **no** s' intendit prus de " Carales " , ma de " Santa Ìgia " ( Santa Gilla , Santa Illa , it. Santa Cecilia ) .
- **`scn-STB`** (`amarasapi_16`): « Ca comu **no** ! Quannu a vinnìu u cristianu cchiù cuntenti di lu munnu era , stava fitennu ḍḍa cosa . »
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … l' avoit tenue par ans et par jors , il **n'** en porroit donner que le tiers que ce ne fust don desavenant .
- **`frm-PROFITEROLE`** (`71`): mais le neu de ceste matière **ne** luy fut jamais descouvert
- **`pro-CronOc`** (`13th_Lagrasse_1232`): mays **no** o vol far ni pas Narbona no pot retenir mal son grat .

</details>

</details>
