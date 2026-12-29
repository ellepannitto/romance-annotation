# 1.1. Piano d'azione sugli MWT — Letteratura, inconsistenze e interventi passo-passo

[← Back to 1.1 Tokenization Docs](/ud-structure/01-tokenization) · [Empirical Audit (51 TBs)](/ud-structure/audits/01-tokenization) · [Incubator Draft](/incubator/01-tokenization) · [Source on GitHub ↗](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/mwt-action-plan.md)

> Basato sull'audit empirico dei **51 treebank romanzi UD v2.19** (14 varietà, 296.667 frasi, 6.696.323 parole, 258.070 MWT) e sulla letteratura comparativa romanza (*The Oxford Guide to the Romance Languages*, Ledgeway & Maiden 2016).
>
> **Risorse collegate nel sito:**
> - Audit empirico completo (51 treebank): [1.1 Tokenization Empirical Audit](/ud-structure/audits/01-tokenization)
> - Linee guida condivise (bozza): [Incubator — 1.1 Tokenization](/incubator/01-tokenization)
> - Letteratura *Oxford Guide*: [Pronouns & Clitics](/oxford-romance/phenomena/03-pronouns-and-clitics) · [Nominal Group, Case & Gender](/oxford-romance/phenomena/02-nominal-group-case-gender) · [Morphology & Compounding](/oxford-romance/phenomena/01-morphology-and-lexicon) · [Galician & Portuguese (Ch. 23)](/oxford-romance/languages/23-galician-portuguese) · [Romanian (Ch. 8)](/oxford-romance/languages/08-romanian) · [French (Ch. 18)](/oxford-romance/languages/18-french) · [Catalan (Ch. 21)](/oxford-romance/languages/21-catalan) · [Sardinian (Ch. 17)](/oxford-romance/languages/17-sardinian)
> - Export grezzi su GitHub: [`mwt_full_vocabulary_by_lang.tsv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/mwt_full_vocabulary_by_lang.tsv) · [`mwt_full_vocabulary_by_tb.tsv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/mwt_full_vocabulary_by_tb.tsv) · [`mwt_adp_combinations.tsv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/mwt_adp_combinations.tsv) · [`github-issue-draft.md`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/github-issue-draft.md)

---

## Parte 0 — Cosa sappiamo dalla letteratura (*Oxford Guide to the Romance Languages*, Ledgeway & Maiden 2016)

Prima di decidere cosa armonizzare e cosa invece trattare come eccezione tipologicamente motivata, la letteratura romanza chiarisce **perché** gli MWT si distribuiscono in modo così asimmetrico tra le 14 varietà.

### 0.1 Articoli, preposizioni articolate, partitivi e cliticizzazione dell'articolo
- **Articolo prenominale (`ILLE`/`IPSE`) vs articolo enclitico (`ro`)** *(Giusti, Ch. 30 §30.3; Dragomirescu & Nicolae, Ch. 56 §56.2.1.3; [Romanian, Ch. 8](/oxford-romance/languages/08-romanian))*:
  - In tutta la Romània occidentale e italo-romanza l'articolo determinativo è proclitico prenominale (`ILLE`, oppure `IPSE` nel [sardo](/oxford-romance/languages/17-sardinian) `su/sa` e nel [catalano](/oxford-romance/languages/21-catalan) *salat* balearico `es/sa`), il che favorisce la fusione fonosintattica con le preposizioni adiacenti (`ADP+DET`).
  - In **romeno**, al contrario, l'articolo determinativo è un **affisso enclitico** sul nome o sull'aggettivo prenominale (*drumul*, *băiatului*, *lungul drum*), e inoltre le preposizioni (eccetto `cu` e quelle che reggono il caso adnominale) bloccano la realizzazione dell'articolo determinativo sul nome non modificato. L'assenza totale di MWT in `ro` (0/3 treebank) è quindi **tipologicamente motivata**.
- **Contrazioni preposizionali estese in galiziano-portoghese (`pt`/`gl`)** *(Dubert & Galves, [Ch. 23 §23.3.3.1](/oxford-romance/languages/23-galician-portuguese))*:
  - La letteratura descrive per `pt` e `gl` un inventario di contrazioni obbligatorie molto più ampio di `es`/`ca`: oltre a `ADP+DET` (`ao/à`, `do/da`, `no/na`, `pelo/pela`; `gl` `ó/á`, `polo/pola`, `co/coa`, `có/cá`), coinvolge stabilmente l'**articolo indeterminativo** (`dum/duma`, `num/numa`, `gl` `cun/cunha`) e i **dimostrativi** (`deste/neste/àquele`, `estoutro`). Ciò giustifica la presenza strutturale di MWT oltre `ADP+DET` in `pt`/`gl` (e richiama l'attenzione sul fatto che `dum/num` siano articoli `DET`, non `NUM`).
- **La «seconda forma dell'articolo» in galiziano (`VERB+DET`, `DET+DET`)** *(Dubert & Galves, [Ch. 23 §23.3.3.1](/oxford-romance/languages/23-galician-portuguese); Roberts, [Ch. 48 §48.5](/oxford-romance/phenomena/03-pronouns-and-clitics), citando Uriagereka 1988, 1995a: `Comemo-lo caldo`)*:
  - In galiziano l'articolo determinativo `o/a/os/as` possiede l'allomorfo `lo/la/los/las` che si **cliticizza fonologicamente** sulla parola precedente terminante in `-r` o `-s` — inclusi **verbi** (`desenvolve-lo previsto`, `resolve-los seus problemas`, `ve-lo cadro`, `se-lo`) e **quantificatori** (`tódolos = todos + os`, `ámbolos = ambos + os`).
  - **Implicazione diretta per l'audit:** i **215 `VERB+DET`**, **5 `AUX+DET`** e **60 `DET+DET`** in `gl-CTG` **non sono un errore di POS-tagging**, bensì l'annotazione corretta di un tratto morfosintattico specifico del galiziano (da distinguere dai veri pronomi enclitici `VERB+PRON`, come `exportalos → exportar + os`).
- **Articolo partitivo (`de + art.`)** *(Giusti, [Ch. 30 §30.3](/oxford-romance/phenomena/02-nominal-group-case-gender); Smith, [Ch. 18 §18.4.2.1.3](/oxford-romance/languages/18-french); [Ch. 13 §13.3.5](/oxford-romance/languages/13-northern-italian); [Ch. 14 §14.3.1.2](/oxford-romance/languages/14-italian-tuscan-corsican); [Ch. 19](/oxford-romance/languages/19-occitan))*:
  - Il partitivo grammaticalizzato da `de + articolo` è vitale in **gallo-romanzo** (dove in francese *du/de la/des* è obbligatorio per gli indefiniti massa/plurali e blocca i nomi nudi argomentali) e in **italo-romanzo centro-settentrionale** (spesso ridotto a `d`/`de` nei contesti negativi in ligure/piemontese; presente in italiano standard come `del/degli/delle`), mentre è assente in ibero-romanzo, sardo, italo-romanzo meridionale e romeno (che usa `niște` o `din/dintre`).
  - Questa differenza di grado di grammaticalizzazione spiega la divergenza in UD tra il **francese** (split MWT condizionale di `du`/`des`: unito come `DET` se partitivo/indefinito, splittato `ADP+DET` se preposizione + articolo) e l'**italiano** (dove `del/degli/delle` è quasi sempre splittato via MWT anche in uso partitivo).

### 0.2 Clitici pronominali: prosodia, enclisi/mesoclisi, statuto affissale e cluster opachi
- **Prosodia dei clitici e *mismatch* sintassi–prosodia** *(Pescarini, [Ch. 45 §45.3](/oxford-romance/phenomena/03-pronouns-and-clitics); Peperkamp 1995, 1996; Pescarini 2011, 2013)*:
  - I clitici si integrano in una parola prosodica ricorsiva `[[host]PrW clitic]PrW` con effetti d'accento diversi tra lingue: extrametrici in `it`, `es`, `pt` (`fàbbricamicelo`, `pásamelo`), spostamento d'accento sull'enclitico in `fr` (`donne-le-moi`), `ro` (`spúneți > spunéți-l`), `sc` (`nara·mì!`, [Ch. 17 §17.2.4](/oxford-romance/languages/17-sardinian)) e `ca` balearico (`visitar-los`, [Ch. 21 §21.5.1](/oxford-romance/languages/21-catalan)), doppio accento in napoletano (`pɔrta=ˈti=llə`).
  - In **catalano**, Alsina (Ch. 21 §21.5.1) mostra lo **statuto affissale** dei clitici verbali (inseparabilità dal verbo, blocco della caduta di `-r` in *fer-ho*, ricca allomorfia `em/me/m'/'m`). In **romeno** (Ch. 8 §8.4.4.2; Ch. 45 §45.3.2–§45.3.3), l'assenza di protesi provoca un *mismatch* sintassi–prosodia per cui clitici ridotti si appoggiano fonologicamente (e ortograficamente con `-`) alla parola funzionale precedente (`nu-l`, `să-i`, `că-l`) o seguente (`s-a`, `l-am`).
  - **Implicazione per UD:** le ortografie romanze riflettono l'attacco *prosodico* (trattino, apostrofo, fusione grafica), mentre la segmentazione MWT di UD deve preservare la comparabilità **sintattica** tra proclisi ed enclisi (Roberts, Ch. 48; [Pronouns & Clitics](/oxford-romance/phenomena/03-pronouns-and-clitics) §6.1).
- **Distribuzione tipologica di enclisi, proclisi e mesoclisi** *(Roberts, [Ch. 48 §48.2–§48.3](/oxford-romance/phenomena/03-pronouns-and-clitics); Poletto & Tortora, Ch. 47 §47.4.2; Dubert & Galves, [Ch. 23 §23.3.5.4, §23.4.7](/oxford-romance/languages/23-galician-portuguese))*:
  - *Verbi finiti:* proclisi maggioritaria (`fr`, `it`, `es`, `ca`, `ro`, `sc`, `BrPt`), ma **enclisi obbligatoria** nelle dichiarative principali affermative in **portoghese europeo** e **galiziano** (e asturiano), enclisi obbligatoria del solo `o` (3F.SG) sul participio in **romeno** (*a văzut-o*, Ch. 8 §8.4.4.2, Ch. 45 §45.4.5), **enclisi interrogativa dei clitici soggetto** in francese (*vient-il?*, particelle `-ti/-tu`, Ch. 18 §18.4.3.3.1) e dialetti italiani settentrionali (*invitarè-to?*, Ch. 13, Ch. 47 §47.4.2), ed enclisi regolata dalla **Legge Tobler-Mussafia** in tutte le varietà medievali (`fro`, `frm`, `pro`, `it-Old`).
  - *Modi non finiti:* enclisi su infiniti e gerundi in `it`, `es`, `ca`, `EuPt`, `gl`, `ro` (gerundio *cumpărându-ți-le*); **proclisi** su infiniti in **francese** (*le manger*), **BrPt** e **sardo** (*pro la bier*, Ch. 17 §17.4.3.1 — il che spiega perché `sc-ContSar` abbia solo 8 MWT, tutti su gerundi/imperativi!).
  - *Mesoclisi* (`escrevê-lo-ei`, `amar-te-ei`): analizzabile come doppia enclisi (clitico + ausiliare enclitico del futuro/condizionale, Roberts §48.3.1); pan-romanza nel Medioevo (eccetto `fro`), oggi viva solo nel **portoghese europeo** letterario (assente in `gl` e `BrPt`, Ch. 23 §23.3.5.4). È un caso MWT critico perché il clitico interrompe morfologicamente il verbo.
- **Cluster opachi, pro-PP locativi/partitivi e confine `PRON` vs `ADV`** *(Pescarini, [Ch. 45 §45.2.1, §45.4.3–§45.4.5](/oxford-romance/phenomena/03-pronouns-and-clitics); Alsina, [Ch. 21 §21.5.1](/oxford-romance/languages/21-catalan))*:
  - Le fusioni bi-pronominali opache (It. `glielo`, Pt. `lho`, Glc. `mo/cho`, Sic. `tû/mâ`, Occ. `n'ien`, Cat. `l'hi`/`els hi`, Sp./Cpd. *spurious `se`*) mettono alla prova il confine tra MWT trasparente e forma portmanteau.
  - I clitici **locativi e partitivi** (`ci/vi/ne`, `y/en`, `hi/en`, `bi/nde/nci`, `ghe`, presenti secondo la gerarchia implicazionale di Benincà & Poletto 2005 e assenti in `es`/`pt`/`ro` salvo il fossile `hay`) derivano da avverbi latini (`IBI`, `INDE`, `ECCE-HIC`) ma svolgono sistematicamente funzioni argomentali pronominali (incluso il sincretismo dativo/locativo con referenti inanimati, Rigau 1982). Questo spiega l'oscillazione `PRON` vs `ADV` osservata nei treebank (`it-Old` `sen`, `it-ISDT` `immettervi`, `sc-ContSar` `intrendinci`).
- **Comitativi (`MECUM`) e possessivi enclitici** *(Cappellaro, Ch. 44 §44.3.4–§44.3.5; Giusti, Ch. 30 §30.1.4; Pescarini, Ch. 45 §45.2.3; Dragomirescu & Nicolae, [Ch. 56 §56.2.2](/oxford-romance/phenomena/02-nominal-group-case-gender))*:
  - I riflessi di `MECUM/TECUM/SECUM` si collocano sul confine tra MWT e parola lessicalizzata: forme autonome `PRON+ADP` nell'italiano antico (`meco/seco/teco`, splittate via MWT in `it-Old`) vs forme **rinforzate con `CUM`** (`es` `conmigo`, `pt` `comigo`, `sc` `cun megus`, nap. `co mmico`) che funzionano come singole forme pronominali oblique.
  - **Possessivi enclitici** sui nomi di parentela in italo-romanzo centro-meridionale (`sorema`, `babbeto`, `màmmata`, [Ch. 16 §16.3.1.4](/oxford-romance/languages/16-southern-italian)) e **romeno** (`maică-ta`, `frate-meu`, `stilou-mi`, fino all'incorporazione flessiva di caso `soră-sii`, Ch. 30 §30.1.4): caso chiave per decidere se il trattino in `ro` debba o meno generare MWT.

### 0.3 Composizione e principio lessicalista
- **Natura morfologica dei composti romanzi** *(Forza & Scalise, [Ch. 29 §29.1–§29.3](/oxford-romance/phenomena/01-morphology-and-lexicon); Rainer, Ch. 28 §28.2)*:
  - I composti romanzi — tipicamente a **testa a sinistra** (`[NN]`, `[NA]`, es. `turma-piloto`, `timbre-poste`, `batata-doce`), **esocentrici `[VN]`** (`abre-latas`, `coupe-papier`, `portalettere`, `mata-fuego`), subordinati `[N-i-A]` (`pelirrojo`, sardo `konk-i-mannu`) o `[N-P-N]` (`caminho-de-ferro`, `arc-en-ciel`) — sono **unità lessicali formate morfologicamente**, spesso con flessione interna o lessicalizzata, indipendentemente dalla presenza grafica del trattino (`sexta-feira`, `primeiro-ministro`, `peut-être`).
  - Ciò fornisce una giustificazione teorica solida al principio lessicalista di UD e alla decisione **B5**: i composti lessicali con trattino vanno mantenuti come **singoli token** e non splittati via MWT.

---

## Parte A — Bug di rappresentazione e rumore nei treebank (interventi tecnici diretti)

Anomalie di formato o errori di conversione da segnalare ai maintainer dei singoli treebank e vietare esplicitamente nelle linee guida pan-romanze.

### A1. Underscore spurio e trattino residuo in `pt-CINTIL`
- **Inconsistenza:**
  - `pt-CINTIL` appende un underscore finale artificiale a **32.116** subtoken `ADP` (`do → de_ + o`, `no → em_ + o`, `daí → de_ + aí`, `noutros → em_ + outros`), in contrasto con tutti gli altri **9 treebank portoghesi** (`de + o`, `em + o`).
  - `pt-CINTIL` conserva il trattino sul clitico dentro gli MWT (**1.752** occorrenze: `Trata-se → Trata + -se`), mentre gli altri 9 treebank `pt` lo rimuovono (`pode-se → pode + se`, 3.574).
- **Cosa fare:**
  - [ ] Stabilire nella linea guida pan-romanza il **principio di forma canonica pulita** (nessun carattere artificiale come `_` nei subtoken MWT).
  - [ ] Preparare segnalazione a `UD_Portuguese-CINTIL` per rimuovere `_` dai subtoken `ADP` e allineare il trattamento del trattino negli enclitici agli altri 9 treebank `pt`.

### A2. Trattini sintetici in `pro-CorAG`
- **Inconsistenza:** `pro-CorAG` inserisce trattini artificiali su entrambi i subtoken in **1.597** MWT che **non** hanno alcun trattino nella forma di superficie (`deu → de- + -lo`, `au → a- + -lo`, `deus → de- + -los`, `no-s → no- + -s`), in contrasto con `pro-CronOc` (`del → de + lo`) e con tutto il resto delle lingue romanze.
- **Cosa fare:**
  - [ ] Vietare nelle linee guida i trattini sintetici nei subtoken MWT quando assenti nell'ortografia di superficie.
  - [ ] Segnalare l'incongruenza ai maintainer di `UD_Old_Occitan-CorAG` per allineare la rappresentazione a `pro-CronOc`.

### A3. MWT usati per staccare punteggiatura in `gl-TreeGal`
- **Inconsistenza:** `gl-TreeGal` usa **22** MWT contenenti `PUNCT` per separare virgolette, parentesi, punti esclamativi o trattini (`'garcía → ' + garcía`, `barros' → barros' + '`, `deus! → deus + !`, `(...) → ( + ... + )`, `coruña-ferrol → coruña + - + ferrol`), dove la punteggiatura andrebbe tokenizzata direttamente con `SpaceAfter=No` senza righe `i-j`.
- **Cosa fare:**
  - [ ] Esplicitare nelle linee guida che gli MWT non servono a separare punteggiatura adiacente (da gestire come token `PUNCT` indipendenti + `SpaceAfter=No`).
  - [ ] Segnalare i 22 casi ai maintainer di `UD_Galician-TreeGal`.

### A4. Falsi MWT da splitting automatico eccessivo (`pt-PetroGold` e casi isolati in `it`, `pt`)
- **Inconsistenza:**
  - In `pt-PetroGold` uno splitter automatico su `n-`/`d-` ha spezzato parole non contratte (`nula → em + ula` ×2, `nulo → em + ulo` ×2, `delta → de + elta`, `densa → de + ensa`, `diques → de + iques`).
  - Casi spuri isolati: in `pt` (`potiguar-ceará → potiguar + lhe`, `líquido-gás → laquido + ís`), in `it` (`nei → il + in` invertito, `dal → il + traffico`).
- **Cosa fare:**
  - [ ] Estrarre gli ID di frase esatti dei falsi MWT e segnalarli ai maintainer di `UD_Portuguese-PetroGold` (e dei rispettivi treebank `pt`/`it`).
  - [ ] Aggiungere nei test di validazione/audit un controllo automatico su pattern MWT rari/anomali (`ADP+NOUN`, `DET+ADP`, `DET+NOUN`).

### A5. Oscillazione interna del trattino nei clitici di `ro-Nonstandard`
- **Inconsistenza:** pur non usando MWT, `ro-Nonstandard` alterna incoerentemente la posizione del trattino sulla stessa sequenza: `s- + au` (**1.082**) vs `s + -au` (**707**).
- **Cosa fare:**
  - [ ] Segnalare l'alternanza a `UD_Romanian-Nonstandard` per uniformare il lato di attacco del trattino al criterio fonologico (attaccato all'elemento ridotto/legato).

---

## Parte B — Decisioni pan-romanze di linee guida (da discutere e concordare con il team)

Scelte linguistiche o progettuali divergenti tra lingue/treebank: vanno discusse (via GitHub issue) e codificate nell'[Incubator 1.1](/incubator/01-tokenization).

### B1. Contrazioni `ADP+DET` di base e casi speciali (`sc`, `ro`, `fr` partitivo)
- **Inconsistenza:**
  - **12/14 varietà** splittano `ADP+DET` via MWT (238.371 occorrenze).
  - **`ro`** ha 0 MWT (eccezione tipologicamente motivata: articolo enclitico, vedi §0.1).
  - **`sc` (`sc-ContSar`)** ha **0 `ADP+DET` MWT** (usa MWT solo su 8 forme verbali con clitico su gerundi/imperativi).
  - **`fr` / `fro` / `frm`** applicano uno split **condizionale** su `du` / `des` (splittati se preposizione + articolo, tenuti uniti come `DET` se articolo partitivo/indefinito), mentre **`it`** splitta quasi sempre `del`/`degli`/`delle` anche in uso partitivo.
- **Cosa fare:**
  - [ ] Confermare `ADP+DET` via MWT come regola pan-romanza generale, documentando `ro` come eccezione tipologica.
  - [ ] Verificare su `sc-ContSar` se l'assenza di `ADP+DET` è dovuta alla mancanza di preposizioni articolate nel corpus o a mancata segmentazione.
  - [ ] Allineare la politica sul **partitivo `de + art.`** tra `fr`, `it`, `lij`, `oc` (mantenere split condizionale in `fr` vs sempre split in `it`, oppure unificare il criterio?).

### B2. Scope delle contrazioni oltre `ADP+DET` (incluse contrazioni galiziane e storiche)
- **Inconsistenza:** forte divergenza su cosa oltre `ADP+DET` generi un MWT:
  - **Solo `ADP+DET`**: `ca`, `es`, `lij`, `oc`.
  - **`ADP+PRON`**: `pt` (2.067: `dele`, `disso`), `gl` (170: `deles`, `nel`), `pro` (107: `dequeres`, `auquoal`), `fr`/`frm`/`fro` (111: `auquel`, `duquel`, `desquieulx`), `scn` (1: `pircui`).
  - **`ADP+ADV`**: `pt` (155: `daí`, `daqui`, `dali`, `donde`), `pro` (5: `en-la`, `dequi`), `scn` (2: `dunni`).
  - **`ADP+indefinito`**: `pt` (`dum/duma`, `num/numa`), `scn` (`ôn = a + nu`) — contrazioni standard in `pt`/`gl` (Ch. 23 §23.3.3.1).
  - **`ADP+ADJ` / `ADP+ADP` / `ADP+NOUN`**: `pt` (`noutros` 41 solo in `CINTIL`; `dentre` 17; `d'água` 2), `scn` (`'ncapu`), `it-Old` (`dallato = da + il + lato`).
  - **Galiziano — seconda forma dell'articolo cliticizzata** *(Ch. 23 §23.3.3.1; Ch. 48 §48.5)*: `gl-CTG` splitta `VERB+DET` (**215**: `desenvolve-lo previsto → desenvolver + o`), `AUX+DET` (**5**: `se-lo → ser + o`), `DET+DET` (**60**: `tódolos → todos + os`, `ámbolos → ambos + os`), `SCONJ+DET` (**14**: `có → ca + o`).
  - **Altre contrazioni pronominali/comitative**: `it-Old` `PRON+ADP` (`meco`, `seco`, `teco`, 59 — contro `es` `conmigo` / `pt` `comigo` non splittati), `it` `ADV+PRON` (`eccolo`, `nol`), cluster fusi `PRON+PRON` (`it` `glielo`, `scn` `tû`, `gl` `mas`, `pro` `lo-n`).
- **Cosa fare:**
  - [ ] Definire un **criterio pan-romanzo a due livelli**:
    1. *fusione morfosintattica produttiva/trasparente* → **sempre MWT** (`ADP+DET`, `ADP+PRON` come `auquel`/`dele`, `ADP+indefinito` come `dum`/`ôn`, cluster pronominali fusi `glielo`/`lho`/`tû`, e — come estensione motivata per `gl` — la seconda forma dell'articolo `desenvolve-lo`/`tódolos`);
    2. *forme lessicalizzate/avverbiali o comitativi opachi* (`daí`, `donde`, `dentre`, `dallato`, `conmigo`/`comigo` vs `meco`) → definire una policy esplicita (singola parola vs lista chiusa per varietà storiche).
  - [ ] Eliminare le asimmetrie intra-lingua (`noutros` splittato solo in `pt-CINTIL`; verificare coerenza della seconda forma dell'articolo tra `gl-CTG`, `gl-TreeGal` e `gl-PUD`).

### B3. Clitici con trattino (`pode-se`, `fer-ho`, `daisha-me`, `est-ce`, `s-a`, `să-i`) e mesoclisi
- **Inconsistenza:** 4 pratiche diverse tra lingue (più la sfida della **mesoclisi** in `EuPt` `escrevê-lo-ei` e dei **possessivi enclitici** in `ro` `maică-ta`):
  1. **MWT con rimozione del trattino** (`X-Y → X + Y`): `ca` (1.138), `gl-CTG` (221), `lij` (120: `a-o → à + o`), 9/10 `pt` (3.574).
  2. **MWT con trattino a destra** (`X-Y → X + -Y`): solo `pt-CINTIL` (1.752).
  3. **Nessun MWT, trattino a destra con `SpaceAfter=No`** (`X` + `-Y`): `fr` (1.262: `est + -ce`, `a + -t-il`), `oc` (46: `daisha + -me`), `ro` (17.742: `să + -i`, `văzut + -o`).
  4. **Nessun MWT, trattino a sinistra con `SpaceAfter=No`** (`X-` + `Y`): `ro` (16.863: `s- + a`, `într- + o`).
- **Cosa fare:**
  - [ ] Discutere e scegliere nel team tra:
    - **Opzione A (MWT senza trattino):** `X-Y → X + Y` per tutti i clitici con trattino, massimizzando il parallelismo sintattico con gli enclitici senza trattino (`es`/`it`/`gl`/`sc`/`scn`: `hacerlo`, `mangiarlo`) — gestendo esplicitamente `fr` (`-t-il`), `ro` (`s-a`/`într-o`/`maică-ta`) e la mesoclisi `pt` (`escrevê-lo-ei`).
    - **Opzione B (No MWT, trattino sul clitico):** `X + -Y` o `X- + Y` con `SpaceAfter=No` dove non c'è alterazione ortografica/morfologica, riservando gli MWT ai soli casi con allomorfia o fusione (`fi-lo → fiz + o`, `desenvolve-lo → desenvolver + o`, `a-o → à + o`, mesoclisi `escrevê-lo-ei`).
  - [ ] Armonizzare in ogni caso le incoerenze *intra-lingua* (`pt-CINTIL`, `ro-Nonstandard`).

### B4. Apostrofo dentro gli MWT (`dell'`, `veure's`, `d'água`, `d''u`)
- **Inconsistenza:**
  - `it` moderno mantiene `'` sul secondo subtoken (`dell' → di + l'`, 6.932), mentre `it-Old` lo elide ricostruendo la forma piena (`a' → a + il`, `de' → di + il`, 189) o lo isola come token (`de' → de + '`, 7).
  - `ca-AnCora` di solito elide `'` (`anar-se'n → anar + se + ne`, 59), ma 3 volte lo mantiene (`interrompre's → interrompre + 's`).
  - `pt` tratta `d'água` in 3 modi (intero `d’água` 14, split `d' + água` 4, MWT `de + água` 2).
  - `scn-STB` elide il doppio apostrofo in MWT (`d''u → di + lu`), ma in 2 casi lascia `d' + 'u` come due token non-MWT.
- **Cosa fare:**
  - [ ] Decidere una convenzione unica per `'` dentro gli MWT: conservare l'apostrofo sul subtoken che subisce elisione/aferesi (`dell' → di + l'`, coerente con la regola fonologica pan-romanza su `l' + uomo` / `'na`), oppure documentare esplicitamente la ricostruzione della forma piena per i soli testi storici (`it-Old`).
  - [ ] Vietare l'emissione di `'` come token `PUNCT` isolato dentro un MWT (fix `it-Old`).
  - [ ] Armonizzare i casi isolati di `ca-AnCora` (3 occorrenze) e `pt` (`d'água`).

### B5. Composti lessicali con trattino (`sexta-feira`, `homen-aranha`, `nord-americana`, `e-mail`)
- **Inconsistenza:** `pt/index.md` prescrive di splittare i composti con trattino via MWT (`homen-aranha → homen + aranha`), ma nei dati **nessuna delle 14 lingue** lo fa — nemmeno il portoghese (5.600 tenuti come singolo token contro ~10 MWT reali su 1,68M parole), in piena coerenza con la letteratura morfologica (Forza & Scalise, Ch. 29; vedi §0.3).
- **Cosa fare:**
  - [ ] Sancire nelle linee guida pan-romanze: **composti lessicali e prefissati con trattino = singolo token** (`sexta-feira`, `pré-histórico`, `vice-président`, `nord-americana`, `e-mail`).
  - [ ] Ammettere lo split con trattino standalone `PUNCT` solo per coordinazioni/intervalli/rotte non lessicalizzati (`2000 - 2006`, `Paris - Lyon`, `costi - efficacia`) — **mai** via MWT.
  - [ ] Aggiornare `pt/index.md` (vedi C5).

### B6. Coerenza dei tag UPOS *dentro* i subtoken MWT
- **Inconsistenza:** stessi fenomeni dentro gli MWT ricevono UPOS incompatibili tra (e dentro) i treebank:
  - **`pt-GSD` (`VERB+PART`, 125):** il clitico `se` in `estende-se`, `encontra-se`, `trata-se` è taggato `PART` invece di `PRON` (tutti gli altri `pt` usano `PRON`).
  - **`pt` (`ADP+NUM`, 62 vs `ADP+DET`):** `dum`/`duma`/`num`/`numa` sono taggati `ADP+NUM` in `pt-GSD` (45), `pt-Bosque` (7), `pt-PPrincipe` (5), `pt-Porttinari` (3), `pt-DANTEStocks` (2), invece di distinguere articolo indeterminativo (`ADP+DET`, Ch. 23 §23.3.3.1) da numerale (`ADP+NUM`).
  - **`pt-Bosque` / `pt-GSD` / `pt-PetroGold` (`SCONJ+DET`, 123; `SCONJ+PRON`, 28):** preposizioni contratte `ao`, `do`, `no` davanti a frase/infinito vengono taggate `SCONJ` invece di `ADP`.
  - **`it-ISDT` / `it-Old` / `sc-ContSar` (clitici locativi/partitivi `vi`/`ne`/`nci`):** oscillazione `PRON` vs `ADV` — dentro lo stesso `it-Old` la stessa forma `sen → se + ne` è `PRON+PRON` (26) e `PRON+ADV` (19); in `it-ISDT` `immettervi`/`farvi` sono `VERB+ADV` (15); in `sc-ContSar` `intrendinci → intrendi + nci` è `VERB+ADV` (1) (vedi origine pro-PP in §0.2).
  - *(Nota: `gl-CTG` `VERB+DET` 215 / `AUX+DET` 5 / `DET+DET` 60 **non** è un bug UPOS — vedi §0.1 e B2.)*
- **Cosa fare:**
  - [ ] Aggiungere il punto UPOS nei subtoken MWT alla GitHub issue / discussione con il team.
  - [ ] Fissare le regole di allineamento UPOS (in raccordo con [3.1 POS tags](/ud-structure/11-pos-tags)):
    - clitico `se` in `pt-GSD` → sempre `PRON`;
    - `dum`/`num` articolo indeterminativo → `ADP+DET` (`ADP+NUM` solo se numerale cardinale);
    - clitici locativi/partitivi (`ci`, `vi`, `ne`, `hi`, `en`, `y`, `bi`, `nci`) → fissare un criterio unico pan-romanzo (`PRON` vs `ADV`);
    - `ao`/`do` davanti a clausole in `pt` → coordinare con la scelta pan-romanza `ADP` vs `SCONJ`.

---

## Parte C — Documentazione UD ufficiale obsoleta o contraddittoria

| # | File UD ufficiale | Cosa dice oggi (errato/obsoleto) | Realtà empirica in UD v2.19 | Cosa fare |
|---|---|---|---|---|
| **C1** | `gl/tokenization.md` | *"The Galician UD treebank does not contain multiword tokens."* (contraddice `gl/index.md`) | **16.766 MWT** in 3/3 treebank `gl` | [ ] Proporre PR/issue per aggiornare `gl/tokenization.md` (documentando anche la seconda forma dell'articolo) |
| **C2** | `it/tokenization.md` | Afferma ancora assenza di MWT / contrazioni non splittate | **59.841 MWT** in 11/11 treebank `it` | [ ] Proporre PR/issue per aggiornare `it/tokenization.md` |
| **C3** | `fro/index.md` | Riporta contrazioni non splittate | **2.794 MWT** in 2/2 treebank `fro` | [ ] Proporre PR/issue per aggiornare `fro/index.md` |
| **C4** | `ro/index.md` | Afferma che `-` in `ne-am`, `v-ați` è un token `PUNCT` separato | **0%** trattini standalone sui clitici; `-` è sempre attaccato (`s- + a` 16.863, `să + -i` 17.742) | [ ] Proporre PR/issue per correggere `ro/index.md` |
| **C5** | `pt/index.md` | Prescrive MWT senza trattino per i composti (`homen-aranha → homen + aranha`) | **5.600** composti tenuti interi vs ~10 MWT su 1,68M parole | [ ] Proporre PR/issue per allineare `pt/index.md` alla pratica reale |

---

## Parte D — Sintesi rapida: su quali treebank/lingue agire

| Lingua | Treebank / Doc coinvolti | Priorità / Tipo di intervento |
|---|---|---|
| **`pt`** | `pt-CINTIL`, `pt-GSD`, `pt-PetroGold`, `pt-Bosque`, `pt/index.md` | **Alta** — fix `de_` e `-se` (`CINTIL`), `VERB+PART` (`GSD`), falsi split (`PetroGold`), `ADP+NUM`/`SCONJ+DET`, doc composti, mesoclisi |
| **`pro`** | `pro-CorAG` | **Alta** — rimuovere trattini sintetici (`de- + -lo`) |
| **`gl`** | `gl-TreeGal`, `gl-CTG`, `gl-PUD`, `gl/tokenization.md` | **Alta** — fix MWT con `PUNCT` (`TreeGal`), aggiornare doc obsoleta, documentare formalmente la seconda forma dell'articolo (`VERB+DET`/`DET+DET`) e verificarla su `TreeGal`/`PUD` |
| **`it`** | `it-Old`, `it-ISDT`, `it/tokenization.md` | **Media** — apostrofi in MWT (`it-Old`), `vi`/`ne` `PRON` vs `ADV`, partitivo `del/degli`, doc obsoleta |
| **`ro`** | `ro-Nonstandard`, `ro/index.md` | **Media** — uniformare `s- + au` vs `s + -au`, correggere doc sul trattino, documentare 0 MWT + possessivi enclitici (`maică-ta`) |
| **`fr` / `fro` / `frm`** | `fro/index.md`, tutti i `fr` | **Media** — doc `fro` obsoleta; documentare regola partitivo `du`/`des` e scelta clitici con `-` (`est-ce`, `a-t-il`) |
| **`ca`** | `ca-AnCora` | **Bassa** — 3 eccezioni di apostrofo in MWT (`interrompre's`), decisione generale clitici con `-` |
| **`sc`** | `sc-ContSar` | **Bassa** — verificare 0 `ADP+DET` e `VERB+ADV` su `intrendinci` |
| **`scn` / `oc` / `lij` / `es`** | `scn-STB`, `oc-TTB`, `lij-GLT`, `es-*` | **Bassa** — allineamento a decisioni pan-romanze (scope `ADP`, clitici con `-`, apostrofi `scn`) |

---

## Parte E — Ordine operativo consigliato (passo per passo)

1. [ ] **Integrare [`github-issue-draft.md`](https://github.com/ellepannitto/romance-annotation/blob/main/data/tokenization-audit/github-issue-draft.md)** aggiungendo il punto **B6 (UPOS incoerenti nei subtoken MWT)**, la distinzione galiziana sulla seconda forma dell'articolo e i dettagli di `pt-PetroGold` / `gl-TreeGal`.
2. [ ] **Aprire la GitHub issue** sul repo per raccogliere il consenso del team sui 6 punti della **Parte B**.
3. [ ] **Trascrivere le proposte preliminari in [Incubator 1.1](/incubator/01-tokenization)** sostituendo i `*TBD*` nelle sezioni 2.1–2.5 e aggiornando il Decision Log man mano che arrivano le decisioni.
4. [ ] **Preparare i micro-report per maintainer** (uno per lingua/treebank ad alta priorità: `pt`, `pro`, `gl`, `it`, `ro`) con gli ID di frase esatti per i bug della **Parte A** e gli aggiornamenti della **Parte C**.
