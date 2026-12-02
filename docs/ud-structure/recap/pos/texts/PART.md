<!-- Editable language-specific texts for `pos/PART` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: particle* · [Open original page](/languages/fr/pos/PART)

**Definition**

The `PART` tag is not used in most French Treebanks.

The two exceptions are:
 * `UD_French-ParTUT`: the negation particle _ne_.
 * `UD_French-FTB`: a few occurrences

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:28 CET -->

## Italian (`it`)

*Shortdef: particle* · [Open original page](/languages/it/pos/PART)

The use of `PART` is limited to possessive markers, in English names: [en] ‘s: these do not occurr in Italian.

In some languages the tag includes negation particles (e.g. [en] _not;_ [de] _nicht;_ [tr] _mu_); in Italian however such instances (e.g. _non_) are tagged as a negation 
adverb. See [`ADV`](https://universaldependencies.org/languages/it/pos/ADV).

**Examples**

* Wendy 's
* McDonald 's
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:28 CET -->

## Portuguese (`pt`)

*Shortdef: particle* · [Open original page](/languages/pt/pos/PART)

In Portuguese, `PART` is used to tag prefixes that form complex words, but not compounds.  In `ex-presidente, anti-capitalista, vice-diretor, pós-graduação`, the morphemes `ex-, anti-, vice-, pós-` should be tagged as `PART`. Note that when one uses one of those prefixes alone (in a sentence as `Minha pós não acaba nunca. (My post-grad never ends.)`) "pós" still stands for "pós-graduação". This is different from compound words, such as `norte-americano, meio-campo, porta-voz`, in which there is no particle and one cannot use only the prefix to recall the entire sense of the compound. Weekday names, such as `segunda-feira`, are analysed as compound words, even if the first part is used for the whole e.g. `Essa quarta, sem falta (This Wednesday, without failing.)`. Words such as `fim-de-semana, a partir de, de novo` are `MWE`s and their elements should not be tagged as `PART`.

This means that  prefixed words should be split in the tokenization step. Note that hyphenation is still a big issue here, since many of those complex words formed by particles would not necessarily  be split by a hyphen. Hyphenation is discussed in the new Regulation of Portuguese Orthography (2009) and some specific cases are explictly ruled: vice- and ex- always come with hyphen. But not all cases are specified and many dictionaries (and old corpora) carry both forms  `anti-capitalista` and `anticapitalista`.

`Part` is also used for negative particles, as `não, nem` in predicative contexts. Note that negative adverbs, as `nunca, jamais` are still tagged as `ADV`. 

Examples:

Negative particles: não, nem 

Prefixes: anti-, ex-, pós-, vice-, primeiro-, pró-, infra-
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:28 CET -->

## Ligurian (`lij`)

*Shortdef: particle* · [Open original page](/languages/lij/pos/PART)

**Definition**

The euphonic particle _l’_, which occurs before vowel-initial finite verb forms, is annotated as a separate `PART` token with lemma `l'` and no morphological features. It attaches to the head of its clause with [`dep`](https://universaldependencies.org/languages/lij/dep/dep).

**Example**

In _l’arriva_, _l’_ and _arriva_ are separate syntactic words.

```conllu
1	a	o	DET	_	_	2	det	_	Gloss=the
2	figgiña	figgiña	NOUN	_	_	5	nsubj	_	Gloss=little-girl
3	a	o	PRON	_	_	5	expl	_	Gloss=she
4	l’	l'	PART	_	_	5	dep	_	SpaceAfter=No
5	arriva	arrivâ	VERB	_	_	0	root	_	Gloss=arrives

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:28 CET -->
