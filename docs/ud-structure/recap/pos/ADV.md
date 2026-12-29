# `ADV` — POS Tag Comparison

[← Back to POS Tags Recap](/ud-structure/recap/pos) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/pos/ADV.html)

## UD General Definition

**`ADV`** — *adverb* ([UD General ↗](https://universaldependencies.org/u/pos/ADV.html))

> Adverbs are words that typically modify [verbs](VERB) for such
> categories as time, place, direction or manner. They may also modify
> [adjectives](ADJ) and other adverbs, as in _<b>very briefly</b>_ or
> _<b>arguably</b> wrong_.
>
> There is a closed subclass of _pronominal adverbs_ that refer to
> circumstances in context, rather than naming them directly; similarly
> to pronouns, these can be categorized as interrogative, relative,
> demonstrative etc. Pronominal adverbs also get the `ADV`
> part-of-speech tag but they are differentiated by additional features.
>
> Note that in Germanic languages, some adverbs may also function as
> verbal particles, as in _write <b>down</b>_ or _end <b>up</b>_.  They
> are still tagged `ADV` and not `PART`.
>
> Note that there are words that may be traditionally called numerals in
> some languages (e.g. Czech) but they are treated as adverbs in our
> universal tagging scheme. In particular, _adverbial ordinal numerals_
> ([cs] _poprvé_ "for the first time") and _multiplicative numerals_
> (e.g. _once, twice_) behave syntactically as adverbs and are tagged
> `ADV`.

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance:<ul><li><a href="#/ud-structure/07-simple-clauses?id=q06-negation-polarity">06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)</a> <em>(2.2 Simple clauses)</em></li><li><a href="#/ud-structure/09-comparatives?id=q12-comparatives-and-degree">12. Comparative constructions (advcl:cmp &amp; Degree=Cmp|Sup|Abs)</a> <em>(2.4 Comparative constructions)</em></li></ul></div>

**Documented in 6/14 curated varieties**: [`ca`](/languages/ca/pos/ADV), [`es`](/languages/es/pos/ADV), [`fr`](/languages/fr/pos/ADV), [`it`](/languages/it/pos/ADV), [`pt`](/languages/pt/pos/ADV), [`fro`](/languages/fro/pos/ADV)

No dedicated `pos/ADV.md` page in: `gl`, `ro`, `lij`, `oc`, `sc`, `scn`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Catalan** | `ca` | Tier 1 | adverb | 168 | 0 | [`ca/pos/ADV`](/languages/ca/pos/ADV) |
| **Spanish** | `es` | Tier 1 | adverb | 243 | 0 | [`es/pos/ADV`](/languages/es/pos/ADV) |
| **French** | `fr` | Tier 1 | adverb | 45 | 0 | [`fr/pos/ADV`](/languages/fr/pos/ADV) |
| **Italian** | `it` | Tier 1 | adverb | 159 | 0 | [`it/pos/ADV`](/languages/it/pos/ADV) |
| **Portuguese** | `pt` | Tier 1 | adverb | 115 | 0 | [`pt/pos/ADV`](/languages/pt/pos/ADV) |
| **Old French** | `fro` | Tier 3 | adverb | 43 | 0 | [`fro/pos/ADV`](/languages/fro/pos/ADV) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/pos/texts/ADV.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/pos/texts/ADV.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box">
<summary>Compare full documentation texts (6 languages)</summary>

<details>
<summary><strong>Catalan (<code>ca</code>)</strong> — 161 words</summary>

*Shortdef: adverb* · [Open original page](/languages/ca/pos/ADV)

**Definition**

Adverbs are words that typically modify [verbs](VERB) for such categories as time, place, direction or manner. They may also modify [adjectives](ADJ) (as in _<b>clarament</b> fals_ "clearly fake"), other adverbs (as in _<b>molt breument</b>_ "very briefly") or even [nouns](NOUN) / [pronouns](PRON) (as in _<b>solament</b> tu_ "only you").

There is a closed subclass of _pronominal adverbs_ that refer to circumstances in context, rather than naming them directly; similarly to pronouns, these can be categorized as interrogative, relative, demonstrative, etc. To conform to the UD guidelines, pronominal adverbs also get the `ADV` part-of-speech tag but they are differentiated by additional features (see [pronominal type](PronType)).

**Examples**

- _molt_ "very"
- _bé_ "well"
- _exactament_ "exactly"
- _demà_ "tomorrow"
- _dalt, baix_ "up, down"
- interrogative or exclamative adverbs: _on, quan, com, per què_ "where, when, how, why
- demonstrative adverbs: _aquí, allí, ara, després_ "here, there, now, then"
- totality adverbs: _sempre_ "always"
- negative adverbs: _mai_ "never"

</details>

<details>
<summary><strong>Spanish (<code>es</code>)</strong> — 236 words</summary>

*Shortdef: adverb* · [Open original page](/languages/es/pos/ADV)

**Definition**

Adverbs are words that typically modify [verbs](VERB) for such categories as time, place, direction or manner.
They may also modify [adjectives](ADJ) (as in _<b>claramente</b> falso_ “clearly fake”), other adverbs (as in
_<b>muy brevemente</b>_ “very briefly”) or even [nouns](NOUN) / [pronouns](PRON) (as in _<b>solamente</b> tú_
“only you”).

There is a closed subclass of _pronominal adverbs_ that refer to circumstances in context, rather than naming
them directly; similarly to pronouns, these can be categorized as interrogative, relative, demonstrative, etc.
To conform to the UD guidelines, pronominal adverbs also get the `ADV` part-of-speech tag but they are
differentiated by additional features (see [pronominal type](PronType)).

**Examples**

- _muy_ “very”
- _bien_ “well”
- _exactamente_ “exactly”
- _mañana_ “tomorrow”
- _arriba, abajo_ “up, down”
- interrogative adverbs: _dónde, cuándo_ “where, when”
- relative adverbs: _donde, cuando_ “where, when” (depending on context, these can be also subordinating conjunctions)
- demonstrative adverbs: _aquí, allí, ahora, después_ “here, there, now, then”
- totality adverbs: _siempre_ “always”
- negative adverbs: _nunca_ “never”

In Spanish adverbs can be derived from adjectives using the suffix  _{-mente}_, such as _<b>lentamente</b>_ (“slowly”)
or _<b>rápidamente</b>_ (“quickly”), or without any formal modification, where many adjectives in masculine singular
form are used as adverbs, such as _hablar <b>alto</b>_ (“speak loudly”) or _trabajar <b>duro</b>_ (“work hard”).
These are still tagged as [`ADJ`](https://universaldependencies.org/es/pos/ADJ) and not `ADV`; note that their adverbial function is captured by the relation
[`advmod`](https://universaldependencies.org/es/dep/advmod).

</details>

<details>
<summary><strong>French (<code>fr</code>)</strong> — 38 words</summary>

*Shortdef: adverb* · [Open original page](/languages/fr/pos/ADV)

**Definition**

Adverbs are words that typically modify [adjectives](ADJ), [verbs](VERB) or other adverbs for such categories as time, place, direction or manner.

**Examples**
- _<b>très</b> joli_ "<b>very</b> nice"
- _fondues <b>ensemble</b>_ "melted <b>together</b>"

</details>

<details>
<summary><strong>Italian (<code>it</code>)</strong> — 109 words</summary>

*Shortdef: adverb* · [Open original page](/languages/it/pos/ADV)

**Definition**

Adverbs are words that typically modify [verbs](VERB) for such categories as time, place, direction or manner. In Italian, they may also modify [adjectives](ADJ) (as in _<b>palesemente</b> falso_ "clearly fake"), other adverbs (as in _<b>molto</b> bene_ "very well"), or even [nouns](NOUN) / [pronouns](PRON) (as in _<b>proprio</b> lui_ "exactly him").
		       
**Corresponding language-specific part-of-speech tags**

B: 	Adverb

BN:	Negation adverb

**Examples**

* _molto_
* _bene_
* _esattamente_
* _domani_
* _sù, giù_
* interrogative adverbs: _dove, quando, come, perché_
* demonstrative adverbs: _qui, là, ora, adesso, poi_
* indefinite adverbs: _talvolta_
* totality adverbs: _dovunque, sempre_
* negation adverbs: _no, mica, non, nemmeno, neanche, neppure_

</details>

<details>
<summary><strong>Portuguese (<code>pt</code>)</strong> — 108 words</summary>

*Shortdef: adverb* · [Open original page](/languages/pt/pos/ADV)

**Definition**

Adverbs are words that typically modify [verbs](VERB) for such
categories as time, place, direction or manner. They may also
modify [adjectives](ADJ) (as in _<b>claramente</b> falso_ "clearly
false"), other adverbs (as in _<b>muito brevemente</b>_ "very
briefly") or even [nouns](NOUN) / [pronouns](PRON) (as in
_<b>apenas</b> você_ "only you").


**Examples**

- _muito_ "very"
- _bem_ "well"
- _exatamente_ "exactly"
- _amanhã_ "tomorrow"
- _acima, abaixo_ "above, below"
- interrogative or exclamative adverbs: _onde, quando, como, por que_ "where, when, how, why"
- demonstrative adverbs: _aqui, ali, agora, depois_ "here, there, now, after"
- totality adverbs: _sempre_ "always"
- negative adverbs: _nunca, sem_ "never, without"

</details>

<details>
<summary><strong>Old French (<code>fro</code>)</strong> — 36 words</summary>

*Shortdef: adverb* · [Open original page](/languages/fro/pos/ADV)

**Definition**

Adverbs are words that typically modify adjectives, verbs or other adverbs for such categories as time, place, direction or manner.


**Examples**

- _ja_
- _mout/molt_ 
- _belement_
- _cortoisement_

</details>

</details>
