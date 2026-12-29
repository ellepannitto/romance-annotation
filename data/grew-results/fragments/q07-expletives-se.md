<details id="q07-expletives-se" class="ud-texts-box grew-query-box">
<summary><strong>07. Pronominals &amp; expletives (<code>expl</code> and <code>expl:*</code> subtypes)</strong> — 7 patterns · 21,152 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q07-expletives-se.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q07-expletives-se.csv)

Maps the fragmentation of reflexive, passive, impersonal, subject, possessive, and clitic-doubling expletives (`il se passe quelque chose`, `si dice`, `se vende`, etc.) across bare `expl` and 6 language-specific `expl:*` subtypes.

### Grew Queries

#### 1. Bare `expl`

```text
pattern { V -[expl]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `expl:pv`

```text
pattern { V -[expl:pv]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Apv%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `expl:pass`

```text
pattern { V -[expl:pass]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Apass%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 4. `expl:impers`

```text
pattern { V -[expl:impers]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Aimpers%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 5. `expl:subj`

```text
pattern { V -[expl:subj]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Asubj%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 6. `expl:poss`

```text
pattern { V -[expl:poss]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Aposs%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 7. `expl:comp`

```text
pattern { V -[expl:comp]-> X }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20V%20-%5Bexpl%3Acomp%5D-%3E%20X%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | Bare `expl` | `expl:pv` | `expl:pass` | `expl:impers` | `expl:subj` | `expl:poss` | `expl:comp` | Top `X.lemma` (Bare `expl`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **175** | **1** | **518** | **500** | 0 | 0 | 0 | `ell` (135), `en` (34), `el` (3), `jo` (2), `que` (1) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **504** | **8,636** | **2,415** | **371** | 0 | 0 | 0 | `él` (483), `yo` (21) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **833** | **1,773** | **853** | 0 | **2,323** | 0 | **778** | `se` (395), `il` (244), `lui` (93), `o` (52), `y` (21) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **619** | 0 | **68** | 0 | 0 | 0 | 0 | `se` (528), `lle` (53), `me` (15), `nos` (12), `o` (9) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **8,197** | **1,390** | **599** | **1,235** | 0 | 0 | 0 | `si` (4,914), `ci` (2,027), `mi` (284), `vi` (192), `ne` (175) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **2,463** | **1,437** | **797** | **825** | 0 | 0 | 0 | `se` (2,405), `me` (36), `nos` (10), `ele` (4), `este` (2) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **2,365** | **15,005** | **2,157** | **286** | 0 | **774** | 0 | `el` (1,821), `eu` (214), `tu` (183), `care` (27), `acesta` (24) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **197** | **63** | **13** | **21** | 0 | 0 | 0 | `o` (138), `ghe` (39), `ne` (13), `ti` (4), `scià` (2) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **378** | 0 | 0 | 0 | 0 | 0 | 0 | `se` (232), `i` (53), `ne` (22), `te` (19), `me` (16) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **117** | 0 | 0 | **2** | 0 | 0 | 0 | `si` (71), `nche` (14), `bi` (11), `nde` (7), `su` (4) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **328** | **3** | **1** | **11** | 0 | 0 | 0 | `si` (176), `ci` (85), `mi` (25), `ni` (22), `ti` (15) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **2,156** | 0 | **4** | 0 | 0 | 0 | 0 | `il` (505), `se1` (424), `s'` (420), `se` (327), `soi` (247) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,883** | 0 | **20** | 0 | 0 | 0 | 0 | `se1` (667), `il` (648), `se` (258), `s'` (156), `me` (46) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **937** | 0 | 0 | 0 | 0 | 0 | 0 | `se` (654), `s'` (84), `y` (61), `-s` (39), `vos` (18) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **21,152** | **28,308** | **7,445** | **3,251** | **2,323** | **774** | **778** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q07-expletives-se.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q07-expletives-se.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">Bare <code>expl</code></th>
<th class="lang-ud"><code>expl:pv</code></th>
<th class="lang-ud"><code>expl:pass</code></th>
<th class="lang-ud"><code>expl:impers</code></th>
<th class="lang-ud"><code>expl:subj</code></th>
<th class="lang-ud"><code>expl:poss</code></th>
<th class="lang-ud"><code>expl:comp</code></th>
<th class="lang-ud">Top <code>X.lemma</code> (Bare <code>expl</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>175</strong></td>
<td class="lang-ca"><strong>1</strong></td>
<td class="lang-ca"><strong>518</strong></td>
<td class="lang-ca"><strong>500</strong></td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;"><code>ell</code> (135), <code>en</code> (34), <code>el</code> (3), <code>jo</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>1,017</strong></td>
<td class="lang-fr"><strong>686</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>931</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>211</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>623</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>se</code> (375), <code>il</code> (244), <code>te</code> (2), <code>si</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>242</strong></td>
<td class="lang-fr"><strong>57</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>237</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>44</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>118</strong></td>
<td class="lang-fr"><strong>24</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>314</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>245</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>74</strong></td>
<td class="lang-fr"><strong>37</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>425</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>224</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>131</strong></td>
<td class="lang-fr"><strong>82</strong></td>
<td class="lang-fr"><strong>27</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>lui</code> (93), <code>y</code> (20), <code>en</code> (7), <code>nous</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>77</strong></td>
<td class="lang-fr"><strong>13</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>83</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>28</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>131</strong></td>
<td class="lang-fr"><strong>9</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>333</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr"><strong>26</strong></td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>79</strong></td>
<td class="lang-fr"><strong>32</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>o</code> (52), <code>se</code> (20), <code>a</code> (2), <code>en</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>64</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>il</code> (33), <code>se</code> (31)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,819</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm"><strong>20</strong></td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;"><code>se1</code> (667), <code>il</code> (615), <code>se</code> (227), <code>s&#x27;</code> (156)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>139</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>se</code> (75), <code>il</code> (60), <code>vous</code> (3), <code>je</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>2,017</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro"><strong>4</strong></td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;"><code>il</code> (445), <code>se1</code> (424), <code>s&#x27;</code> (420), <code>se</code> (252)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>289</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>se</code> (223), <code>lle</code> (40), <code>nos</code> (9), <code>me</code> (9)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>330</strong></td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;"><code>se</code> (305), <code>lle</code> (13), <code>me</code> (6), <code>nos</code> (3)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl"><strong>68</strong></td>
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
<td class="lang-it"><strong>2,181</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>374</strong></td>
<td class="lang-it"><strong>424</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (1,513), <code>ci</code> (467), <code>se</code> (47), <code>vi</code> (44)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>2,528</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it"><strong>52</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (1,888), <code>ci</code> (396), <code>vi</code> (72), <code>mi</code> (51)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>107</strong></td>
<td class="lang-it"><strong>1,390</strong></td>
<td class="lang-it"><strong>137</strong></td>
<td class="lang-it"><strong>296</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ne</code> (44), <code>egli</code> (20), <code>se</code> (14), <code>ci</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>608</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>8</strong></td>
<td class="lang-it"><strong>60</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ci</code> (370), <code>si</code> (89), <code>mi</code> (51), <code>ce</code> (26)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>98</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>7</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (50), <code>mi</code> (16), <code>ci</code> (15), <code>ne</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>267</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (161), <code>ci</code> (83), <code>vi</code> (7), <code>mi</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>288</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>2</strong></td>
<td class="lang-it"><strong>62</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (212), <code>ci</code> (53), <code>mi</code> (10), <code>vi</code> (6)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>277</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>18</strong></td>
<td class="lang-it"><strong>58</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ci</code> (114), <code>si</code> (112), <code>ce</code> (13), <code>mi</code> (10)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>1,057</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>56</strong></td>
<td class="lang-it"><strong>191</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>ci</code> (390), <code>si</code> (364), <code>mi</code> (87), <code>ti</code> (54)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>227</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>1</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (172), <code>ci</code> (34), <code>ne</code> (10), <code>mi</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>559</strong></td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>3</strong></td>
<td class="lang-it"><strong>84</strong></td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;"><code>si</code> (350), <code>ci</code> (99), <code>c&#x27;</code> (43), <code>vi</code> (29)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>197</strong></td>
<td class="lang-lij"><strong>63</strong></td>
<td class="lang-lij"><strong>13</strong></td>
<td class="lang-lij"><strong>21</strong></td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij">0</td>
<td class="lang-lij" style="text-align:left;"><code>o</code> (138), <code>ghe</code> (39), <code>ne</code> (13), <code>ti</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>378</strong></td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc">0</td>
<td class="lang-oc" style="text-align:left;"><code>se</code> (232), <code>i</code> (53), <code>ne</code> (22), <code>te</code> (19)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>375</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>se</code> (327), <code>vos</code> (17), <code>nos</code> (12), <code>me</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>562</strong></td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
<td class="lang-pro" style="text-align:left;"><code>se</code> (327), <code>s&#x27;</code> (84), <code>y</code> (61), <code>-s</code> (39)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>985</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>4</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (980), <code>ele</code> (4), <code>eu</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>231</strong></td>
<td class="lang-pt"><strong>505</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (231)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>93</strong></td>
<td class="lang-pt">0</td>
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
<td class="lang-pt">0</td>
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
<td class="lang-pt"><strong>2</strong></td>
<td class="lang-pt"><strong>839</strong></td>
<td class="lang-pt"><strong>793</strong></td>
<td class="lang-pt"><strong>253</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>este</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>544</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>161</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (521), <code>me</code> (16), <code>nos</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>359</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>319</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (358), <code>nos</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>103</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>60</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (93), <code>me</code> (6), <code>nos</code> (2), <code>que</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>119</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>27</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (109), <code>me</code> (8), <code>mesmo</code> (1), <code>todo</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>120</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>5</strong></td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;"><code>se</code> (113), <code>me</code> (6), <code>sem</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>555</strong></td>
<td class="lang-ro"><strong>2,246</strong></td>
<td class="lang-ro"><strong>1,134</strong></td>
<td class="lang-ro"><strong>130</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>613</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>el</code> (530), <code>eu</code> (10), <code>tu</code> (5), <code>unul</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>97</strong></td>
<td class="lang-ro"><strong>551</strong></td>
<td class="lang-ro"><strong>704</strong></td>
<td class="lang-ro"><strong>20</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>38</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>el</code> (92), <code>sine</code> (3), <code>un</code> (1), <code>acesta</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>1,713</strong></td>
<td class="lang-ro"><strong>12,208</strong></td>
<td class="lang-ro"><strong>319</strong></td>
<td class="lang-ro"><strong>136</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro"><strong>123</strong></td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;"><code>el</code> (1,199), <code>eu</code> (204), <code>tu</code> (178), <code>care</code> (27)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>117</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc"><strong>2</strong></td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;"><code>si</code> (71), <code>nche</code> (14), <code>bi</code> (11), <code>nde</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>328</strong></td>
<td class="lang-scn"><strong>3</strong></td>
<td class="lang-scn"><strong>1</strong></td>
<td class="lang-scn"><strong>11</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;"><code>si</code> (176), <code>ci</code> (85), <code>mi</code> (25), <code>ni</code> (22)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>299</strong></td>
<td class="lang-es"><strong>3,215</strong></td>
<td class="lang-es"><strong>2,233</strong></td>
<td class="lang-es"><strong>365</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>él</code> (285), <code>yo</code> (14)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>204</strong></td>
<td class="lang-es"><strong>5,334</strong></td>
<td class="lang-es"><strong>11</strong></td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>él</code> (197), <code>yo</code> (7)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>1</strong></td>
<td class="lang-es"><strong>3</strong></td>
<td class="lang-es"><strong>120</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;"><code>él</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es"><strong>84</strong></td>
<td class="lang-es"><strong>51</strong></td>
<td class="lang-es"><strong>5</strong></td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-107-7-s11`): Pel que fa a les seccions , se **n'** han **creat** de noves .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s10`): … falta de experiencia " y a sus cinco miembros se **les** ha **prohibido** la salida de el país , mientras son investigados judicialmente por su comportamiento …
- **`fr-ALTS`** (`1563-1569_Guern_1_1_95_1_2`): Et aprés avoir dit cela , a la mesme heure il fut pryntz de mal , en sorte que il ne **se** pouvoet **aynder** bien l' espasse de ung moes .
- **`gl-TreeGal`** (`12`): … Estado español e con a Unión Europea " e " **Galiza** , en a súa condición de nación , integra **se** libre e paccionadamente como Comunidade …
- **`it-ISDT`** (`isst_tanl-141`): **Vi** **sono** migliaia di casi di questo genere .
- **`pt-Bosque`** (`CF877-4`): As outras três pessoas que estavam em o carro conseguiram **se** **salvar** .
- **`ro-RRT`** (`dev-7`): … fie la fel cu prezentul , în care caz nu **l-** ar mai fi **ascultat** nimeni pe el , ori avea să fie altfel decât prezentul …
- **`lij-GLT`** (`bdl-c00-p005-s001`): … dî se quello comercio , sorviatutto de sti tempi , **o** pòsse **dâ** bon fruto : quella scignoa lombarda che oua a l' é à Nervi …
- **`oc-TTB`** (`Wiki_Tambornet_languedocien.conllu.s33`): La mandolina **s'** **utiliza** pas que per l' engatjament e per permetre a la pelòta d' anar pus luènh pus aisidament e per li balhar un efièch .
- **`sc-ContSar`** (`casteddu-wiki-8`): … arta arrenda a intru de is cittadis italianas , ca **si** podit **cumparai** cun cussa de cittadis comenti Torinu , Vicentza e Genua .
- **`scn-STB`** (`amarasapi_3`): Ci sautau u cori di na manera ca **si** lu **sintìa** nta la gula .
- **`fro-ALTM`** (`1314_Atir_1_1_2_1_1`): … qui prent charete por moute ou por champart et veüe **s'** en **asiet** , que la veüe ne puet estre fete , se l' en ne …
- **`frm-ALTM`** (`1425_Style_1_1_1_1_1`): **Il** **est** à noter que l' en ne plaide en aucunes festes de Nostre Dame à …
- **`pro-CronOc`** (`13th_Lagrasse_1231`): E , si Matran mo marit **se** **volia** bateiar , Narbona e tota l' autra terra li rendria ,

</details>

</details>
