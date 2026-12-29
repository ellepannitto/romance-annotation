<details id="q05-copula-constructions" class="ud-texts-box grew-query-box">
<summary><strong>05. Copula constructions (<code>cop</code> lemma inventory)</strong> — 1 pattern · 85,359 matches in 14/14 languages</summary>

[Raw `.grew` file on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-suite/q05-copula-constructions.grew) · [Editable 51-treebank CSV on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q05-copula-constructions.csv)

Extracts every `cop` relation and clusters by copula lemma to verify single-copula (`ESSE`) vs. dual-copula (`ESSE` + `STARE`) languages and spot any semi-copula leakage.

### Grew Queries

#### 1. All `cop` edges

```text
pattern { P -[cop]-> C }
```

<a class="grew-btn" href="https://universal.grew.fr/?request=pattern%20%7B%20P%20-%5Bcop%5D-%3E%20C%20%7D&clust1_key=C.lemma" target="_blank" rel="noopener">Run on universal.grew.fr ↗</a>

### Summary by Language (14 Curated Varieties, UD v2.19)

| Language | TBs | Words | All `cop` edges | Top `C.lemma` (All `cop` edges) |
|---|---:|---:|---:|---|
| [**Catalan**](/languages/ca/) (`ca`) | 1 | 547,262 | **4,697** | `ser` (3,898), `estar` (799) |
| [**Spanish**](/languages/es/) (`es`) | 4 | 1,023,223 | **11,580** | `ser` (10,145), `estar` (1,429), `be` (5), `sein` (1) |
| [**French**](/languages/fr/) (`fr`) | 9 | 708,485 | **10,071** | `être` (10,067), `sum` (4) |
| [**Galician**](/languages/gl/) (`gl`) | 3 | 188,180 | **2,208** | `ser` (1,880), `estar` (328) |
| [**Italian**](/languages/it/) (`it`) | 11 | 1,026,408 | **13,275** | `essere` (13,274), `esse` (1) |
| [**Portuguese**](/languages/pt/) (`pt`) | 10 | 1,684,269 | **26,393** | `ser` (21,531), `estar` (4,321), `foi` (283), `era` (91), `foram` (35) |
| [**Romanian**](/languages/ro/) (`ro`) | 3 | 936,920 | **12,139** | `fi` (12,139) |
| [**Ligurian**](/languages/lij/) (`lij`) | 1 | 6,911 | **121** | `ëse` (121) |
| [**Occitan**](/languages/oc/) (`oc`) | 1 | 25,619 | **336** | `èsser` (302), `èstre` (17), `estar` (16), `èster` (1) |
| [**Sardinian**](/languages/sc/) (`sc`) | 1 | 7,952 | **93** | `èssere` (93) |
| [**Sicilian**](/languages/scn/) (`scn`) | 1 | 11,204 | **141** | `essiri` (141) |
| [**Old French**](/languages/fro/) (`fro`) | 2 | 255,620 | **2,301** | `estre` (1,440), `est` (248), `estoit` (103), `fu` (88), `être` (82) |
| [**Middle French**](/languages/frm/) (`frm`) | 2 | 164,045 | **1,349** | `être` (821), `est` (234), `estoit` (53), `sont` (40), `fu` (36) |
| [**Old Occitan**](/languages/pro/) (`pro`) | 2 | 110,225 | **655** | `eser` (331), `es` (102), `son` (42), `sie` (30), `ere` (21) |
| **Total (51 treebanks)** | **51** | **6,696,323** | **85,359** | — |

### Results Across All 51 Treebanks

Editable CSV on GitHub: [`data/grew-results/q05-copula-constructions.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/grew-results/q05-copula-constructions.csv) *(add team notes in the `notes` column using `@NoteYourName: ...`; preserved on re-runs)*.

<div class="ud-stats-wrap">
<table class="ud-stats-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Treebank</th>
<th class="col-notes">Notes</th>
<th class="lang-ud">Words</th>
<th class="lang-ud">All <code>cop</code> edges</th>
<th class="lang-ud">Top <code>C.lemma</code> (All <code>cop</code> edges)</th>
</tr></thead><tbody>
<tr>
<td class="col-feat lang-ca"><a href="https://github.com/UniversalDependencies/UD_Catalan-AnCora" target="_blank" rel="noopener"><strong>ca-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ca">547,262</td>
<td class="lang-ca"><strong>4,697</strong></td>
<td class="lang-ca" style="text-align:left;"><code>ser</code> (3,898), <code>estar</code> (799)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-GSD" target="_blank" rel="noopener"><strong>fr-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">400,203</td>
<td class="lang-fr"><strong>5,560</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (5,560)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ALTS" target="_blank" rel="noopener"><strong>fr-ALTS</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">68,088</td>
<td class="lang-fr"><strong>495</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (491), <code>sum</code> (4)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Sequoia" target="_blank" rel="noopener"><strong>fr-Sequoia</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">70,502</td>
<td class="lang-fr"><strong>575</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (575)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParisStories" target="_blank" rel="noopener"><strong>fr-ParisStories</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">42,775</td>
<td class="lang-fr"><strong>983</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (983)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-Rhapsodie" target="_blank" rel="noopener"><strong>fr-Rhapsodie</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">44,231</td>
<td class="lang-fr"><strong>873</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (873)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-ParTUT" target="_blank" rel="noopener"><strong>fr-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">28,580</td>
<td class="lang-fr"><strong>311</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (311)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PUD" target="_blank" rel="noopener"><strong>fr-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">24,726</td>
<td class="lang-fr"><strong>226</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (226)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-FQB" target="_blank" rel="noopener"><strong>fr-FQB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">23,896</td>
<td class="lang-fr"><strong>947</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (947)</td>
</tr>
<tr>
<td class="col-feat lang-fr"><a href="https://github.com/UniversalDependencies/UD_French-PoitevinDIVITAL" target="_blank" rel="noopener"><strong>fr-PoitevinDIVITAL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fr">5,484</td>
<td class="lang-fr"><strong>101</strong></td>
<td class="lang-fr" style="text-align:left;"><code>être</code> (101)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-ALTM" target="_blank" rel="noopener"><strong>frm-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">7,084</td>
<td class="lang-frm"><strong>45</strong></td>
<td class="lang-frm" style="text-align:left;"><code>être</code> (45)</td>
</tr>
<tr>
<td class="col-feat lang-frm"><a href="https://github.com/UniversalDependencies/UD_Middle_French-PROFITEROLE" target="_blank" rel="noopener"><strong>frm-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-frm">156,961</td>
<td class="lang-frm"><strong>1,304</strong></td>
<td class="lang-frm" style="text-align:left;"><code>être</code> (776), <code>est</code> (234), <code>estoit</code> (53), <code>sont</code> (40)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-ALTM" target="_blank" rel="noopener"><strong>fro-ALTM</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">15,285</td>
<td class="lang-fro"><strong>82</strong></td>
<td class="lang-fro" style="text-align:left;"><code>être</code> (82)</td>
</tr>
<tr>
<td class="col-feat lang-fro"><a href="https://github.com/UniversalDependencies/UD_Old_French-PROFITEROLE" target="_blank" rel="noopener"><strong>fro-PROFITEROLE</strong></a></td>
<td class="col-notes"></td>
<td class="lang-fro">240,335</td>
<td class="lang-fro"><strong>2,219</strong></td>
<td class="lang-fro" style="text-align:left;"><code>estre</code> (1,440), <code>est</code> (248), <code>estoit</code> (103), <code>fu</code> (88)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-TreeGal" target="_blank" rel="noopener"><strong>gl-TreeGal</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">25,548</td>
<td class="lang-gl"><strong>392</strong></td>
<td class="lang-gl" style="text-align:left;"><code>ser</code> (335), <code>estar</code> (57)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-PUD" target="_blank" rel="noopener"><strong>gl-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">23,510</td>
<td class="lang-gl"><strong>276</strong></td>
<td class="lang-gl" style="text-align:left;"><code>ser</code> (222), <code>estar</code> (54)</td>
</tr>
<tr>
<td class="col-feat lang-gl"><a href="https://github.com/UniversalDependencies/UD_Galician-CTG" target="_blank" rel="noopener"><strong>gl-CTG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-gl">139,122</td>
<td class="lang-gl"><strong>1,540</strong></td>
<td class="lang-gl" style="text-align:left;"><code>ser</code> (1,323), <code>estar</code> (217)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ISDT" target="_blank" rel="noopener"><strong>it-ISDT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">298,338</td>
<td class="lang-it"><strong>3,432</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (3,432)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-VIT" target="_blank" rel="noopener"><strong>it-VIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">280,152</td>
<td class="lang-it"><strong>2,333</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (2,333)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Old" target="_blank" rel="noopener"><strong>it-Old</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">122,024</td>
<td class="lang-it"><strong>1,893</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (1,893)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-KIParlaForest" target="_blank" rel="noopener"><strong>it-KIParlaForest</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">24,704</td>
<td class="lang-it"><strong>491</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (490), <code>esse</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-Valico" target="_blank" rel="noopener"><strong>it-Valico</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">6,784</td>
<td class="lang-it"><strong>135</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (135)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParlaMint" target="_blank" rel="noopener"><strong>it-ParlaMint</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">20,460</td>
<td class="lang-it"><strong>259</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (259)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-ParTUT" target="_blank" rel="noopener"><strong>it-ParTUT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">55,558</td>
<td class="lang-it"><strong>585</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (585)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-TWITTIRO" target="_blank" rel="noopener"><strong>it-TWITTIRO</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">29,602</td>
<td class="lang-it"><strong>508</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (508)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PoSTWITA" target="_blank" rel="noopener"><strong>it-PoSTWITA</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">124,515</td>
<td class="lang-it"><strong>2,171</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (2,171)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-PUD" target="_blank" rel="noopener"><strong>it-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">23,783</td>
<td class="lang-it"><strong>299</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (299)</td>
</tr>
<tr>
<td class="col-feat lang-it"><a href="https://github.com/UniversalDependencies/UD_Italian-MarkIT" target="_blank" rel="noopener"><strong>it-MarkIT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-it">40,488</td>
<td class="lang-it"><strong>1,169</strong></td>
<td class="lang-it" style="text-align:left;"><code>essere</code> (1,169)</td>
</tr>
<tr>
<td class="col-feat lang-lij"><a href="https://github.com/UniversalDependencies/UD_Ligurian-GLT" target="_blank" rel="noopener"><strong>lij-GLT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-lij">6,911</td>
<td class="lang-lij"><strong>121</strong></td>
<td class="lang-lij" style="text-align:left;"><code>ëse</code> (121)</td>
</tr>
<tr>
<td class="col-feat lang-oc"><a href="https://github.com/UniversalDependencies/UD_Occitan-TTB" target="_blank" rel="noopener"><strong>oc-TTB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-oc">25,619</td>
<td class="lang-oc"><strong>336</strong></td>
<td class="lang-oc" style="text-align:left;"><code>èsser</code> (302), <code>èstre</code> (17), <code>estar</code> (16), <code>èster</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CronOc" target="_blank" rel="noopener"><strong>pro-CronOc</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">37,227</td>
<td class="lang-pro"><strong>331</strong></td>
<td class="lang-pro" style="text-align:left;"><code>eser</code> (331)</td>
</tr>
<tr>
<td class="col-feat lang-pro"><a href="https://github.com/UniversalDependencies/UD_Old_Occitan-CorAG" target="_blank" rel="noopener"><strong>pro-CorAG</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pro">72,998</td>
<td class="lang-pro"><strong>324</strong></td>
<td class="lang-pro" style="text-align:left;"><code>es</code> (102), <code>son</code> (42), <code>sie</code> (30), <code>ere</code> (21)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Bosque" target="_blank" rel="noopener"><strong>pt-Bosque</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">227,827</td>
<td class="lang-pt"><strong>2,751</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (2,246), <code>estar</code> (505)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-GSD" target="_blank" rel="noopener"><strong>pt-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">318,666</td>
<td class="lang-pt"><strong>2,196</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (1,695), <code>foi</code> (256), <code>estar</code> (83), <code>era</code> (80)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PUD" target="_blank" rel="noopener"><strong>pt-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">23,407</td>
<td class="lang-pt"><strong>316</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (163), <code>estar</code> (30), <code>foi</code> (27), <code>era</code> (11)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-CINTIL" target="_blank" rel="noopener"><strong>pt-CINTIL</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">475,860</td>
<td class="lang-pt"><strong>13,619</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (11,127), <code>estar</code> (2,492)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PetroGold" target="_blank" rel="noopener"><strong>pt-PetroGold</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">250,605</td>
<td class="lang-pt"><strong>2,490</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (2,246), <code>estar</code> (244)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Porttinari" target="_blank" rel="noopener"><strong>pt-Porttinari</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">168,080</td>
<td class="lang-pt"><strong>2,876</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (2,369), <code>estar</code> (507)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PortJur" target="_blank" rel="noopener"><strong>pt-PortJur</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">101,298</td>
<td class="lang-pt"><strong>609</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (511), <code>estar</code> (98)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-Alienista" target="_blank" rel="noopener"><strong>pt-Alienista</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">20,728</td>
<td class="lang-pt"><strong>344</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (285), <code>estar</code> (59)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-PPrincipe" target="_blank" rel="noopener"><strong>pt-PPrincipe</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">16,800</td>
<td class="lang-pt"><strong>468</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (392), <code>estar</code> (76)</td>
</tr>
<tr>
<td class="col-feat lang-pt"><a href="https://github.com/UniversalDependencies/UD_Portuguese-DANTEStocks" target="_blank" rel="noopener"><strong>pt-DANTEStocks</strong></a></td>
<td class="col-notes"></td>
<td class="lang-pt">80,998</td>
<td class="lang-pt"><strong>724</strong></td>
<td class="lang-pt" style="text-align:left;"><code>ser</code> (497), <code>estar</code> (227)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-RRT" target="_blank" rel="noopener"><strong>ro-RRT</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">218,464</td>
<td class="lang-ro"><strong>2,135</strong></td>
<td class="lang-ro" style="text-align:left;"><code>fi</code> (2,135)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-SiMoNERo" target="_blank" rel="noopener"><strong>ro-SiMoNERo</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">146,020</td>
<td class="lang-ro"><strong>1,849</strong></td>
<td class="lang-ro" style="text-align:left;"><code>fi</code> (1,849)</td>
</tr>
<tr>
<td class="col-feat lang-ro"><a href="https://github.com/UniversalDependencies/UD_Romanian-Nonstandard" target="_blank" rel="noopener"><strong>ro-Nonstandard</strong></a></td>
<td class="col-notes"></td>
<td class="lang-ro">572,436</td>
<td class="lang-ro"><strong>8,155</strong></td>
<td class="lang-ro" style="text-align:left;"><code>fi</code> (8,155)</td>
</tr>
<tr>
<td class="col-feat lang-sc"><a href="https://github.com/UniversalDependencies/UD_Sardinian-ContSar" target="_blank" rel="noopener"><strong>sc-ContSar</strong></a></td>
<td class="col-notes"></td>
<td class="lang-sc">7,952</td>
<td class="lang-sc"><strong>93</strong></td>
<td class="lang-sc" style="text-align:left;"><code>èssere</code> (93)</td>
</tr>
<tr>
<td class="col-feat lang-scn"><a href="https://github.com/UniversalDependencies/UD_Sicilian-STB" target="_blank" rel="noopener"><strong>scn-STB</strong></a></td>
<td class="col-notes"></td>
<td class="lang-scn">11,204</td>
<td class="lang-scn"><strong>141</strong></td>
<td class="lang-scn" style="text-align:left;"><code>essiri</code> (141)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-AnCora" target="_blank" rel="noopener"><strong>es-AnCora</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">560,138</td>
<td class="lang-es"><strong>5,615</strong></td>
<td class="lang-es" style="text-align:left;"><code>ser</code> (4,597), <code>estar</code> (1,018)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-GSD" target="_blank" rel="noopener"><strong>es-GSD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">431,729</td>
<td class="lang-es"><strong>5,605</strong></td>
<td class="lang-es" style="text-align:left;"><code>ser</code> (5,219), <code>estar</code> (380), <code>be</code> (5), <code>sein</code> (1)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-PUD" target="_blank" rel="noopener"><strong>es-PUD</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">23,283</td>
<td class="lang-es"><strong>240</strong></td>
<td class="lang-es" style="text-align:left;"><code>ser</code> (220), <code>estar</code> (20)</td>
</tr>
<tr>
<td class="col-feat lang-es"><a href="https://github.com/UniversalDependencies/UD_Spanish-COSER" target="_blank" rel="noopener"><strong>es-COSER</strong></a></td>
<td class="col-notes"></td>
<td class="lang-es">8,073</td>
<td class="lang-es"><strong>120</strong></td>
<td class="lang-es" style="text-align:left;"><code>ser</code> (109), <code>estar</code> (11)</td>
</tr>
</tbody></table></div>

### Sample Matched Sentences (Primary Pattern)

<details>
<summary>Show sample matches across languages (14 examples)</summary>

- **`ca-AnCora`** (`3LB-CAT-06010100-17-s4`): Segons Fira de Manresa , les estadístiques constaten que el Palau **és** un **equipament** ' viu ' .
- **`es-AnCora`** (`3LB-CAST-111_C-2-s4`): Nadie sabe cuál **es** la nueva **fecha** que propone para las votaciones , ni si las quiere juntas o separadas , ni cuando va a reanudar la campaña .
- **`fr-GSD`** (`fr-ud-dev_00004`): … règne l' obscurité totale et une pression hydrostatique importante , **est** **riche** et varié : les chercheurs y découvrent de nouvelles espèces de bivalves , de …
- **`gl-TreeGal`** (`7`): … de todas as persoas e pobos a vivir en liberdade **é** **irrenunciábel** , e convencidos de que o dereito a o autogoberno é de natureza fundamental …
- **`it-ISDT`** (`isst_tanl-124`): Tutti gli esseri umani sanno di poter **essere** **più** di ciò che sono .
- **`pt-Bosque`** (`CF876-1`): Pequenos **são** **agentes** de as transformações
- **`ro-RRT`** (`dev-2`): Textul de dedesubt suna : FRATELE CEL MARE **ESTE** CU **OCHII** PE TINE .
- **`lij-GLT`** (`bdl-c00-p004-s001`): … che tegnî à Zena , me despiaxe de no poei **ëse** ve de nisciun **aggiutto** e de no poei ve dâ e informaçioin che ve servan …
- **`oc-TTB`** (`Kipling_Mowgli_2_languedocien.conllu.s19`): Furgaràn la Sèlva per lo cercar ... el **serà** **luènh** , mas nosautres e nòstres pichons , nos caldrà córrer , quand botaràn fuòc a la bauca .
- **`sc-ContSar`** (`casteddu-wiki-1`): Casteddu de Càlaris ( o a sa lestra Casteddu in sardu ) , **est** unu **comunu** italianu , cittadi cabu de s' isula de Sardinnia , Regioni Autonoma de s' Italia .
- **`scn-STB`** (`amarasapi_5`): Nuḍḍu di li dui si la fidava a parrari , l' ùnici scrusci **èranu** i so **ciati** allintati e u ticchi-tacchi di lu muturi ca si stava rifriddannu .
- **`fro-ALTM`** (`1314_Atir_1_1_1_1_1`): … n' en porroit donner que le tiers que ce ne **fust** **don** desavenant .
- **`frm-ALTM`** (`1425_Style_1_2_1_1_9`): D' iceulx adjournemens **est** ung **général** à respondre à aucun contre autre à tout ce qu' il lui vouldroit demander et contre lui requerre :
- **`pro-CronOc`** (`13th_Lagrasse_1233`): … per cert que 'l poder ni la deitat de Mahomet **res** no **es** , em per amor d' aysso yeu me farey bateiar , e la …

</details>

</details>
