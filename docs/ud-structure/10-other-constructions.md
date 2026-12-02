# 2.5. Other constructions

[← Back to Official UD Structure Index](/ud-structure/) · **UD Group:** Annotation guidelines · [UD General Guideline ↗](https://universaldependencies.org/u/overview/specific-syntax.html)

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>Inspect local corpus counts, language breakdowns, and matched sentences for the traits in this section (<a href="#/grew-results/">view all 18 suites</a>):<ul><li><a href="#/grew-results/q13-clefts-and-reported-speech">13. Cleft sentences &amp; reported speech (advcl:cleft, ccomp:reported vs. ccomp:speech)</a></li></ul></div>


## 1. UD General Reference

> UD's `specific-syntax.html` covers cross-linguistic constructions not fitting basic clause templates: cleft sentences, causatives, ellipsis (`orphan`), multiword expressions (`fixed`, `flat`, `compound`), dislocation (`dislocated`), light-verb constructions (`obj:lvc`), interrogatives, lists (`list`), and vocatives.

Official UD page: [https://universaldependencies.org/u/overview/specific-syntax.html](https://universaldependencies.org/u/overview/specific-syntax.html)

## 2. Which Romance Languages Specify This Section?

**Documented in 9/14 curated varieties** · Silent in: `ca`, `gl`, `sc`, `scn`, `frm`

| Language | Code | Tier | `index.md` Section(s) | Extra File(s) | Related Subpages | Words | Link |
|---|---|---|---|---|---|---:|---|
| - **Catalan** | `ca` | Tier 1 | — | — | — | 0 | [Docs](/languages/ca/) |
| ✓ **Spanish** | `es` | Tier 1 | — | — | [2 `dep/`](/languages/es/dep/) | 0 | [Docs](/languages/es/) |
| ✓ **French** | `fr` | Tier 1 | — | [`specific-syntax.md`](/languages/fr/specific-syntax) | [14 `dep/`](/languages/fr/dep/) | 1,422 | [Docs](/languages/fr/) |
| - **Galician** | `gl` | Tier 1 | — | — | — | 0 | [Docs](/languages/gl/) |
| ✓ **Italian** | `it` | Tier 1 | — | — | [7 `dep/`](/languages/it/dep/) | 0 | [Docs](/languages/it/) |
| ✓ **Portuguese** | `pt` | Tier 1 | — | — | [5 `dep/`](/languages/pt/dep/) | 0 | [Docs](/languages/pt/) |
| ✓ **Romanian** | `ro` | Tier 1 | — | — | [2 `dep/`](/languages/ro/dep/) | 0 | [Docs](/languages/ro/) |
| ✓ **Ligurian** | `lij` | Tier 2 | — | — | [1 `dep/`](/languages/lij/dep/) | 0 | [Docs](/languages/lij/) |
| ✓ **Occitan** | `oc` | Tier 2 | — | — | [1 `dep/`](/languages/oc/dep/) | 0 | [Docs](/languages/oc/) |
| - **Sardinian** | `sc` | Tier 2 | — | — | — | 0 | [Docs](/languages/sc/) |
| - **Sicilian** | `scn` | Tier 2 | — | — | — | 0 | [Docs](/languages/scn/) |
| ✓ **Old French** | `fro` | Tier 3 | — | — | [3 `dep/`](/languages/fro/dep/) | 0 | [Docs](/languages/fro/) |
| - **Middle French** | `frm` | Tier 3 | — | — | — | 0 | [Docs](/languages/frm/) |
| ✓ **Old Occitan** | `pro` | Tier 3 | — | — | [1 `dep/`](/languages/pro/dep/) | 0 | [Docs](/languages/pro/) |

## 3. Language-Specific Texts Compared

Editable source on GitHub: [`docs/ud-structure/texts/10-other-constructions.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/texts/10-other-constructions.md) — add inline comments on their own line as `@NoteYourName: ...` (e.g. `@NoteLudovica: ...`), then re-run `python3 scripts/build_ud_structure.py` (or add `@NoteYourName:` directly on any page!).

<details class="ud-texts-box">
<summary>Expand all language-specific texts (9 languages)</summary>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 6 words</summary>

**Dedicated `dep/` pages (2)**: [`dislocated`](/languages/es/dep/dislocated), [`vocative`](/languages/es/dep/vocative)

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 1,426 words</summary>

**Source: `specific-syntax.md`** ([open full French docs](/languages/fr/))

****
Specific constructions

The specific syntactic constructions detailed here are:

* ["Qu'est-ce-que…?"](/languages/fr/specific-syntax#quest-ce-que)
* ["Est-ce-que…?"](/languages/fr/specific-syntax#est-ce-que)
* [Causative constructions](/languages/fr/specific-syntax#causative)
* [Superlatives](/languages/fr/specific-syntax#superlatives)
* [Comparatives](/languages/fr/specific-syntax#comparatives)
* [Cleft sentences](/languages/fr/specific-syntax#cleft-sentences)
* [Pseudo-cleft sentences](/languages/fr/specific-syntax#pseudo-cleft-sentences)


****
Qu'est-ce que…

_qu'est-ce que…_ is analysed as a cleft construction:

 * The head of the clefted element is the second _que_ when it introduces a noun:

```sdparse
Qu'/PRON est -ce que/PRON le platine ? \n What is platinum ?
root(ROOT-0,Qu')
cop(Qu',est)
nsubj(Qu',-ce)
advcl:cleft(Qu',que)
nsubj(que,platine)
```


 * When it introduces a verbal phrase, the head of the clefted element is the verb.
For example the sentence _Qu'est-ce que tu lis&nbsp;?_ (_What are you reading?_) corresponds to the sentence _C'est quoi que tu lis ?_.
In the second sentence the cleft construction clearly appears: _quoi_ is the clefted element and _que tu lis_ the clause attached to it.
_Qu'est-ce que ..._ is thus analyzed as a cleft sentence.
The first _qu'_ (i.e. the clefted element) is the head of the whole sentence and governs the right part with an `fr-dep/advcl:cleft` link.
Annotations are similar for _qu'est-ce qui…_ or _qui est-ce qui…_

```sdparse
Qu'/PRON est/AUX -ce que/PRON tu lis ? \n What are you reading ?
root(ROOT-0,Qu')
cop(Qu',est)
nsubj(Qu',-ce)
advcl:cleft(Qu',lis)
obj(lis,que)
```

```sdparse
Qu'/PRON est/AUX -ce qui/PRON cause le hocquet ? \n What causes hiccups ?
root(ROOT-0,Qu')
cop(Qu',est)
nsubj(Qu',-ce)
advcl:cleft(Qu',cause)
nsubj(cause,qui)
```

```sdparse
Qui/PRON est/AUX -ce qui/PRON vient aujourd'hui ? \n Who comes today ?
root(ROOT-0,Qui)
cop(Qui,est)
nsubj(Qui,-ce)
advcl:cleft(Qui,vient)
nsubj(vient,qui)
```

Note that when the last _que_ does not play the role of an object, it becomes a SCONJ:

```sdparse
À qui/PRON est/AUX -ce que/SCONJ tu parles ? \n Who do you talk to ?
case(qui,À)
root(ROOT-0,qui-1)
cop(qui,est)
nsubj(qui,-ce)
advcl:cleft(qui,parles)
nsubj(parles,tu)
mark(parles,que)
```

**NOTE**: In **UD_French-Spoken**, the tokenisation is different and the token _-ce_ is split into two parts _-_ and _ce_. This will be changed in the next release)

**NOTE**: In **UD_French-Sequoia** and **UD_French-FQB**, the first example _Qu'est-ce que le platine ?_ construction is analysed as a disclocation (this will be change in the next release).

****
Est-ce que…

In sentence like _Est-ce que tu viens&nbsp;?_ (_Do you come?_), the verb _être_ introduces a verbal complement and it is not considered as an auxiliary but as a plain verb.

```sdparse
Est/VERB -ce que/SCONJ tu viens ? \n Do you come ?
root(ROOT-0,Est)
nsubj(Est,-ce)
mark(viens,que)
ccomp(Est,viens)
```


****
Causative

In French causatives are typically constructed with the verb _faire_.
The new argument, the causer, which is the subject of the construction is annotated [`nsubj:caus`](https://universaldependencies.org/languages/fr/dep/nsubj-caus), while the initial subject/agent of the verb is demoted and becomes either an object, an indirect object or an oblique complement of the causative construction.
The head of a causative construction is the infinitive verb, which governs _faire_ with a `fr-dep/aux:caus` link. The syntactical subject of the sentence (i.e. the causer) is annotated with `fr-dep/nsubj:caus`. The true agent of the action described by the causative will be linked to the infinitive verb by an `fr-dep/obj:agent`, an `fr-dep/iobj:agent` or an `fr-dep/obl:agent` relation, depending on the syntactical function it has in the sentence.

```sdparse
J' ai fait changer les roues de la voiture par le garagiste . \n I made the mechanic change the car's wheels .
aux:caus(changer,fait)
nsubj:caus(changer,J')
obj(changer,roues)
obl:agent(changer,garagiste)
```

```sdparse
Ce magicien fait vraiment rêver les enfants . \n This magician really makes the kids dream .
aux:caus(rêver,fait)
nsubj:caus(rêver,magicien)
obj:agent(rêver,enfants)
```

```sdparse
Jean-Jacques n'était jamais venu donc je lui ai fait visiter toute ma maison . \n Jean-Jacques had never been to my place before so I showed him around .
aux:caus(visiter,fait)
nsubj:caus(visiter,je)
iobj:agent(visiter,lui)
obj(visiter,maison)
```

N.B.: For more details about the analysis of causatives, see [this discussion](https://gitlab.inria.fr/sequoia/deep-sequoia/issues/153#) (which is partly in English and partly in French).

****
Superlatives

Superlative constructions, _le/la/les plus ADJ_, are annotated as follows:
The head of the construction is the noun. It governs the adjective with the usual `fr-dep/amod` link and the determiner with a `fr-dep/det` link. The _plus_ is annotated with an `fr-dep/advmod` and is a dependant of the adjective.
The noun modifier introduced by the preposition _de_ is attached to the noun even though the noun modifier seems more attached to the superlative: _la plus haute tour du château_ can easily become _la tour la plus haute du château_.

```sdparse
Dans ce rayon se trouvent les plus beaux livres de la bibliothèque . \n On this shelf one can find the most beautiful books in the whole library.
det(livres,les)
amod(livres,beaux)
advmod(beaux,plus)
nmod(livres,bibliothèque)
case(bibliothèque,de)
```

When the superlative is post-posed, the determiner is a dependant of the adjective:

```sdparse
Il aime manger dans les restaurants les plus réputés. \n He likes to eat in the most renowned restaurants.
det(restaurants-6,les-5)
amod(restaurants-6,réputés.-9)
advmod(réputés.-9,plus-8)
det(réputés.-9,les-7)
```

When the superlative is in a `fr-dep/cop` relation (and the noun is not present in the superlative construction), the head of the superlative construction is the adjective:

```sdparse
Ces produits sont les plus vendus. \n These products are best-sellers
det(vendus.,les)
cop(vendus.,sont)
nsubj(vendus.,produits)
```

****
Comparatives

In comparative constructions, the adjective is the head. It governs the comparative adverb (_plus_, _moins_, _aussi_ etc.) with an `fr-dep/advmod` link. The comparison element introduced by _que_ is analyzed with [fr-dep/advcl] and is a dependent of the adjective. _que_ is analyzed with `fr-dep/mark`.
N.B.: Here is the [universal page](https://universaldependencies.org/u/overview/comparatives.html) for the analysis of comparatives

```sdparse
Mathilde est plus gentille que tu ne le penses. \n Mathilde is kinder than you think.
nsubj(gentille,Mathilde)
cop(gentille,est)
advmod(gentille,plus)
advcl(gentille,penses.)
mark(penses.,que)
```

```sdparse
Patrick est aussi courageux que Pierre . \n Patrick is as brave as Pierre.
nsubj(courageux-4,Patrick-1)
cop(courageux-4,est-2)
advmod(courageux-4,aussi-3)
advcl(courageux-4,Pierre-6)
mark(Pierre-6,que-5)
```

****
Cleft sentences

**WARNING**: This section is outdated.

FrenchSpoken analyzes cleft sentences with `fr-dep/acl:cleft` when the clefted element is a nominal subject or object. All other clefted elements are analyzed with `fr-dep/ccomp:cleft`.
For cleft sentences constructed with a _c'est_ (or _ce sont_, _c'était_ etc.), the clefted element is the head of the whole cleft sentence and the syntactical subject _c'_ receives a `fr-dep/nsubj:expl` link.

```sdparse
Notre jardin est vraiment magnifique. C' est notre jardinier qui a tout fait seul ! \n Our garden is truly beautiful. It's our gardener who did everything on his own!
nsubj:expl(jardinier,C')
acl:cleft(jardinier,fait)
nsubj(fait,qui)
```

```sdparse
Les temps sont durs. C' est en faisant des compromis qu' on s'en sortira. \n Times are tough. That's by making compromises that we will be able to find a way out of misery.
nusbj:expl(faisant,C')
cop(faisant,est)
ccomp:cleft(faisant,sortira.)
advcl(sortira.,qu')
```

```sdparse
Je n'entends pas la télévision. Il y a mon père qui passe l'aspirateur. \n I can't hear the television. My father is vaccuuming the room.
nsubj:expl(a,Il)
advmod(a,y)
obj(a,père)
acl:cleft(père,passe)
nsubj(passe,qui)
```

N.B.: Presentative constructions must not be mistaken for cleft sentences. FrenchSpoken annotates those two constructions differently.
In a presentative construction the pronoun _c'_ has an antecedent whereas the _c'_ in a cleft sentence does not have one. The _c'_ of a presentative will thus be annotated with a standard `fr-dep/nsubj` relation and the _c'_ of a cleft sentence will be annotated with the `nsubj:expl` subrelation (see above).
In the following example, _C'_ has an obvious antecedent: _notre jardinier_. The relative clause of the presentative construction is governed by _lui_ with a `fr-dep/acl:relcl` relation (and not an `acl:cleft` relation).

```sdparse
Notre jardin est vraiment magnifique. C' est un endroit où j' aime venir lire. \n Our garden is truly beautiful. It's a place where I like to come reading.
nsubj(endroit,C')
acl:relcl(endroit,aime)
obl:mod(aime,où)
```

****
Pseudo-cleft sentences

**WARNING**: This section is outdated.

To stay consistent with the analysis made for the cleft sentences, and thus to show the similarities between the two types of constructions, the head of a pseudo-cleft sentence is the element that follows the _c'est_ (or _c'était_ etc.).
This head governs the left part of the pseudo-cleft construction with a `fr-dep/dislocated:cleft` link.
However the pronoun _c'_ is not annotated with `fr-dep/nsubj:expl` (like it is done for clefts). In the case of a pseudo-cleft sentence, it may be considered that _c'_ stands for dislocated complement (i.e. that _c'_ has an antecedent and is not an expletiv), this pronoun is thus annotated with the standard `fr-dep/nsubj`.
The pronoun _ce_ is the head of the left part of the pseudo-cleft and governs the relative clause with a standard `fr-dep/acl:relcl` link.

```sdparse
Ce que j' aime , c' est le chocolat. \n Chocolate is what I like.
cop(chocolat.,est)
nsubj(chocolat.,c')
dislocated:cleft(chocolat.,Ce)
acl:relcl(Ce,aime)
```

```sdparse
Ce qui me fait peur, c' est que tu te casses une jambe. \n What scares me is that you break your leg.
mark(casses,que)
cop(casses,est)
nsubj(casses,c')
dislocated:cleft(casses,Ce)
acl:relcl(Ce,fait)
```

**Dedicated `dep/` pages (14)**: [`advcl:cleft`](/languages/fr/dep/advcl-cleft), [`aux:caus`](/languages/fr/dep/aux-caus), [`dislocated:mod`](/languages/fr/dep/dislocated-mod), [`dislocated:obj`](/languages/fr/dep/dislocated-obj), [`dislocated:obl`](/languages/fr/dep/dislocated-obl), [`dislocated:subj`](/languages/fr/dep/dislocated-subj), [`dislocated`](/languages/fr/dep/dislocated), [`fixed`](/languages/fr/dep/fixed), [`iobj:agent`](/languages/fr/dep/iobj-agent), [`nsubj:caus`](/languages/fr/dep/nsubj-caus), [`obj:agent`](/languages/fr/dep/obj-agent), [`obj:lvc`](/languages/fr/dep/obj-lvc), [`orphan`](/languages/fr/dep/orphan), [`vocative`](/languages/fr/dep/vocative)

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 11 words</summary>

**Dedicated `dep/` pages (7)**: [`dislocated`](/languages/it/dep/dislocated), [`fixed`](/languages/it/dep/fixed), [`flat:redup`](/languages/it/dep/flat-redup), [`list`](/languages/it/dep/list), [`orphan`](/languages/it/dep/orphan), [`vocative:mention`](/languages/it/dep/vocative-mention), [`vocative`](/languages/it/dep/vocative)

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 9 words</summary>

**Dedicated `dep/` pages (5)**: [`dislocated`](/languages/pt/dep/dislocated), [`fixed`](/languages/pt/dep/fixed), [`list`](/languages/pt/dep/list), [`orphan`](/languages/pt/dep/orphan), [`vocative`](/languages/pt/dep/vocative)

</details>

<details>
<summary><strong>Romanian (<code>ro</code>)</strong> — 6 words</summary>

**Dedicated `dep/` pages (2)**: [`orphan`](/languages/ro/dep/orphan), [`vocative:mention`](/languages/ro/dep/vocative-mention)

</details>

<details>
<summary><strong>Ligurian (<code>lij</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`fixed`](/languages/lij/dep/fixed)

</details>

<details>
<summary><strong>Occitan (<code>oc</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`discourse:enunc`](/languages/oc/dep/discourse-enunc)

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 7 words</summary>

**Dedicated `dep/` pages (3)**: [`dislocated`](/languages/fro/dep/dislocated), [`orphan`](/languages/fro/dep/orphan), [`vocative`](/languages/fro/dep/vocative)

</details>

<details>
<summary><strong>Old Occitan (<code>pro</code>)</strong> — 5 words</summary>

**Dedicated `dep/` pages (1)**: [`discourse:enunc`](/languages/pro/dep/discourse-enunc)

</details>

</details>

## 4. Cross-Language & UD General Comparison Matrix

Editable CSV source on GitHub: [`data/ud-structure/10-other-constructions.csv`](https://github.com/ellepannitto/romance-annotation/blob/main/data/ud-structure/10-other-constructions.csv) — **rows = comparison items** (add/remove rows or edit `notes`), **columns = UD General + 14 Romance varieties**. After editing the CSV, run `python3 scripts/build_ud_structure.py`.

<div class="ud-stats-wrap">
<table class="ud-stats-table ud-matrix-table">
<thead>
<tr class="lang-row">
<th class="col-feat">Item</th>
<th class="col-notes">Notes</th>
<th class="lang-ud lang-sep">UD General</th>
<th class="lang-ca lang-sep">Catalan (<code>ca</code>)</th>
<th class="lang-es">Spanish (<code>es</code>)</th>
<th class="lang-fr">French (<code>fr</code>)</th>
<th class="lang-gl">Galician (<code>gl</code>)</th>
<th class="lang-it">Italian (<code>it</code>)</th>
<th class="lang-pt">Portuguese (<code>pt</code>)</th>
<th class="lang-ro">Romanian (<code>ro</code>)</th>
<th class="lang-lij">Ligurian (<code>lij</code>)</th>
<th class="lang-oc">Occitan (<code>oc</code>)</th>
<th class="lang-sc">Sardinian (<code>sc</code>)</th>
<th class="lang-scn">Sicilian (<code>scn</code>)</th>
<th class="lang-fro">Old French (<code>fro</code>)</th>
<th class="lang-frm">Middle French (<code>frm</code>)</th>
<th class="lang-pro">Old Occitan (<code>pro</code>)</th>
</tr>
</thead>
<tbody>
<tr>
<td class="col-feat">Dedicated <code>specific-syntax.md</code> page</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>u/overview/specific-syntax.html</code></td>
<td class="lang-ca lang-sep">No</td>
<td class="lang-es">No</td>
<td class="lang-fr">Yes (<code>qu&#x27;est-ce que</code>, <code>est-ce que</code>, causatives, superlatives, comparatives, clefts)</td>
<td class="lang-gl">No</td>
<td class="lang-it">No</td>
<td class="lang-pt">No</td>
<td class="lang-ro">No</td>
<td class="lang-lij">No</td>
<td class="lang-oc">No</td>
<td class="lang-sc">No</td>
<td class="lang-scn">No</td>
<td class="lang-fro">No</td>
<td class="lang-frm">No</td>
<td class="lang-pro">No</td>
</tr>
<tr>
<td class="col-feat">Cleft &amp; pseudo-cleft sentences</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Copular cleft analysis</td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es">Undocumented</td>
<td class="lang-fr">Documented (<code>advcl:cleft</code> in <code>specific-syntax.md</code>)</td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Undocumented</td>
<td class="lang-pt">Undocumented</td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Causative constructions</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>VERB</code> (<code>faire</code>/<code>hacer</code>) + <code>xcomp</code></td>
<td class="lang-ca lang-sep">Undocumented</td>
<td class="lang-es">Undocumented</td>
<td class="lang-fr"><code>aux:caus</code> + <code>nsubj:caus</code> + <code>iobj:agent</code>/<code>obj:agent</code></td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Undocumented</td>
<td class="lang-pt">Undocumented</td>
<td class="lang-ro">Undocumented</td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Fixed MWEs (<code>fixed</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Head-initial flat <code>fixed</code> for function MWEs</td>
<td class="lang-ca lang-sep">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-es">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-fr">Dedicated <code>dep/fixed.md</code></td>
<td class="lang-gl">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-it">Dedicated <code>dep/fixed.md</code></td>
<td class="lang-pt">Dedicated <code>dep/fixed.md</code></td>
<td class="lang-ro">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-lij">Dedicated <code>dep/fixed.md</code> (new in v2.19)</td>
<td class="lang-oc">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-sc">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-scn">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-fro">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-frm">Undocumented (yet used in all 14 TBs!)</td>
<td class="lang-pro">Undocumented (yet used in all 14 TBs!)</td>
</tr>
<tr>
<td class="col-feat">Dislocation (<code>dislocated</code>)</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep"><code>dislocated</code> for topicalized/right-dislocated NPs</td>
<td class="lang-ca lang-sep">Explicitly unused</td>
<td class="lang-es">Explicitly unused</td>
<td class="lang-fr">Subtyped: <code>dislocated:subj/obj/obl/mod</code></td>
<td class="lang-gl">Undocumented</td>
<td class="lang-it">Bare <code>dislocated</code></td>
<td class="lang-pt">Bare <code>dislocated</code></td>
<td class="lang-ro">Bare <code>dislocated</code></td>
<td class="lang-lij">Undocumented</td>
<td class="lang-oc">Undocumented</td>
<td class="lang-sc">Undocumented</td>
<td class="lang-scn">Undocumented</td>
<td class="lang-fro">Undocumented</td>
<td class="lang-frm">Undocumented</td>
<td class="lang-pro">Undocumented</td>
</tr>
<tr>
<td class="col-feat">Enunciatives, reduplication &amp; light verbs</td>
<td class="col-notes"></td>
<td class="lang-ud lang-sep">Language-specific extensions</td>
<td class="lang-ca lang-sep">-</td>
<td class="lang-es">-</td>
<td class="lang-fr"><code>obj:lvc</code> (light verbs)</td>
<td class="lang-gl">-</td>
<td class="lang-it"><code>flat:redup</code>, <code>vocative:mention</code></td>
<td class="lang-pt">-</td>
<td class="lang-ro"><code>vocative:mention</code></td>
<td class="lang-lij">-</td>
<td class="lang-oc"><code>discourse:enunc</code> (Gascon)</td>
<td class="lang-sc">-</td>
<td class="lang-scn">Reduplication flagged in <code>index.md</code></td>
<td class="lang-fro">-</td>
<td class="lang-frm">-</td>
<td class="lang-pro"><code>discourse:enunc</code> (Old Gascon)</td>
</tr>
</tbody>
</table>
</div>
