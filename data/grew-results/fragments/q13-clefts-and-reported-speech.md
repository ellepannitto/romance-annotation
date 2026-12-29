<details id="q13-clefts-and-reported-speech" class="ud-texts-box grew-query-box">
<summary><strong>13. Cleft sentences &amp; reported speech (<code>advcl:cleft</code>, <code>ccomp:reported</code> vs. <code>ccomp:speech</code>)</strong> — 3 patterns · 367 matches in 1/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q13-clefts-and-reported-speech.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q13-clefts-and-reported-speech.csv)

Measures French `advcl:cleft` and compares the synonymous reported-speech subtype collision (`ccomp:reported` in Italian/Sicilian vs. `ccomp:speech` in Portuguese).

### Grew Queries

#### 1. `advcl:cleft`

```text
pattern { X -[advcl:cleft]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Badvcl%3Acleft%5D-%3E%20Y%20%7D&clust1_key=Y.upos" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 2. `ccomp:reported`

```text
pattern { X -[ccomp:reported]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bccomp%3Areported%5D-%3E%20Y%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

#### 3. `ccomp:speech`

```text
pattern { X -[ccomp:speech]-> Y }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20X%20-%5Bccomp%3Aspeech%5D-%3E%20Y%20%7D&clust1_key=X.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | `advcl:cleft` | `ccomp:reported` | `ccomp:speech` | Top `Y.upos` (`advcl:cleft`) |
|---|---:|---:|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | 0 | 0 | 0 | — |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | 0 | 0 | 0 | — |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **367** | 0 | 0 | `VERB` (344), `NOUN` (11), `ADJ` (5), `PRON` (4), `PROPN` (1) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | 0 | 0 | 0 | — |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | 0 | **957** | 0 | — |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | 0 | 0 | **1,045** | — |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | 0 | 0 | 0 | — |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | 0 | 0 | 0 | — |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | 0 | 0 | 0 | — |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | 0 | 0 | 0 | — |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | 0 | **12** | 0 | — |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | 0 | 0 | 0 | — |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | 0 | 0 | 0 | — |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | 0 | 0 | 0 | — |
| **Total (51 treebanks)** | **51** | **6,696,323** | **367** | **969** | **1,045** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q13-clefts-and-reported-speech.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q13-clefts-and-reported-speech.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud"><code>advcl:cleft</code></th>
<th class="lang-ud"><code>ccomp:reported</code></th>
<th class="lang-ud"><code>ccomp:speech</code></th>
<th class="lang-ud">Top <code>Y.upos</code> (<code>advcl:cleft</code>)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca">0</td>
<td class="lang-ca" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>212</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (206), <code>NOUN</code> (5), <code>PROPN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>20</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (20)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>40</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (35), <code>PRON</code> (2), <code>SCONJ</code> (1), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>78</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (67), <code>NOUN</code> (4), <code>ADJ</code> (4), <code>PRON</code> (2)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>17</strong></td>
<td class="lang-fr">0</td>
<td class="lang-fr">0</td>
<td class="lang-fr" style="text-align:left;"><code>VERB</code> (16), <code>NOUN</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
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
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm">0</td>
<td class="lang-frm" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro">0</td>
<td class="lang-fro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl">0</td>
<td class="lang-gl" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>936</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it">0</td>
<td class="lang-it"><strong>21</strong></td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it">0</td>
<td class="lang-it" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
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
<td class="lang-oc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro">0</td>
<td class="lang-pro">0</td>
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
<td class="lang-pro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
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
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>676</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>9</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>76</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>254</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt">0</td>
<td class="lang-pt">0</td>
<td class="lang-pt"><strong>30</strong></td>
<td class="lang-pt" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro">0</td>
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
<td class="lang-ro">0</td>
<td class="lang-ro" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc">0</td>
<td class="lang-sc" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn">0</td>
<td class="lang-scn"><strong>12</strong></td>
<td class="lang-scn">0</td>
<td class="lang-scn" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es">0</td>
<td class="lang-es" style="text-align:left;">—</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (1 examples)</summary>

- **`fr-GSD`** (`fr-ud-dev_00015`): C' est sur sa **liste** qu' il sera **réélu** en 2005 et en 2009 , bénéficiant également de le soutien de le Hezbollah .

</details>

</details>
