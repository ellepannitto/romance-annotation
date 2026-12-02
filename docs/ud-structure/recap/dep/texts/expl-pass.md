<!-- Editable language-specific texts for `dep/expl:pass` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: expletive* · [Open original page](/languages/fr/dep/expl-pass)

The `expl:pass` relation is used in **UD_French-GSD** and **UD_French-Sequoia** for passive reflexive constructions (the lemma of the dependent of the relation is always *se*)

```sdparse
La terreur s' installe \n The terror sets in
expl:pass(installe,s')
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:45 CET -->

## Italian (`it`)

*Shortdef: expletive passive* · [Open original page](/languages/it/dep/expl-pass)

The relation <code>expl:pass</code> is a sub-class of <code>expl</code>, specific for the passivizing use of the clitic *si*. We can have this construction only for transitive verbs at the 3° singular or plural person form. The verb comes with the clitic pronoun, which does not cover any syntactic or semantic role of the verb. The role of subject is played by the syntactic object, which becomes a passive subject ([`nsubj:pass`](https://universaldependencies.org/languages/it/dep/nsubj-pass)).

```sdparse
Fra quattro giorni si aprirà il Salone internazionale di l' automobile
expl:pass(aprirà, si)
nsubj:pass(aprirà, Salone)
```
```sdparse
Si puniscano i praticanti stregnoni .
expl:pass(puniscano, Si)
nsubj:pass(puniscano, praticanti)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:45 CET -->

## Portuguese (`pt`)

*Shortdef: expletive passive* · [Open original page](/languages/pt/dep/expl-pass)

This relation is used for reflexive clitics attached to transitive
verbs and acting as a voice marker (passive).

```sdparse
Deveria se dotar de medidas que permitam o perdão judicial.
expl(dotar, se)
```

Some languages, as Portuguese, do not have expletives of the English sort, including most languages
with free pro-drop (the ability to use zero anaphora rather than overt pronouns). In languages with
expletives of this sort, they can be positioned where normally a core argument appears: the subject
and direct object (and even indirect object) slots, as in the examples below.

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:45 CET -->

## Ligurian (`lij`)

*Shortdef: reflexive passive marker* · [Open original page](/languages/lij/dep/expl-pass)

The `expl:pass` relation is used for _se_ when it functions as a passivising clitic in a reflexive passive or mediopassive construction. The clause has a passive subject, annotated [`nsubj:pass`](https://universaldependencies.org/languages/lij/dep/nsubj-pass) or [`csubj:pass`](https://universaldependencies.org/languages/lij/dep/csubj-pass).

```conllu
1	i	o	DET	_	_	2	det	_	Gloss=the
2	prexi	prexo	NOUN	_	Number=Plur	6	nsubj:pass	_	Gloss=prices
3	no	no	ADV	_	_	6	advmod	_	Gloss=not
4	se	se	PRON	_	_	6	expl:pass	_	Gloss=PASS
5	peuan	poei	AUX	_	Number=Plur|Person=3	6	aux	_	Gloss=can
6	stimmâ	stimmâ	VERB	_	_	0	root	_	Gloss=estimate

```

Impersonal _se_ takes [`expl:impers`](https://universaldependencies.org/languages/lij/dep/expl-impers). An inherently reflexive clitic takes [`expl:pv`](https://universaldependencies.org/languages/lij/dep/expl-pv), while a reflexive clitic that realises an argument takes [`obj`](https://universaldependencies.org/u/dep/obj.html) or [`iobj`](https://universaldependencies.org/languages/lij/dep/iobj).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:45 CET -->
