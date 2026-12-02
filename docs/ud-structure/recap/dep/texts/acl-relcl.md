<!-- Editable language-specific texts for `dep/acl:relcl` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: relative clause modifier* · [Open original page](/languages/fr/dep/acl-relcl)

The `acl:relcl` relation is used in all French corpora for relative clauses modifying
a nominal. The relation points from the head of the nominal to the
head of the relative clause.

```sdparse
J'ai vu l' homme qui t' aime \n I saw the man who loves you
acl:relcl(homme, aime)
nsubj(aime, qui)
obj(aime, t')
```

Some examples from **UD_French-Spoken**:

```sdparse
j'ai eu envie d' être un intellectuel qui marque son temps \n I wanted to be an intellectual who marks his time
acl:relcl(intellectuel, marque)
nsubj(marque, qui)
```

```sdparse
est-ce que vous avez des enseignants dont vous vous souvenez particulièrement \n do you have teachers of whom you have a strong memory
acl:relcl(enseignants,souvenez)
obl:comp(souvenez,dont)
```

N.B.: For cleft sentences, the [`advcl:cleft`](https://universaldependencies.org/languages/fr/dep/advcl-cleft) subrelation is used in most French corpora.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:10 CET -->

## Italian (`it`)

*Shortdef: relative clauses* · [Open original page](/languages/it/dep/acl-relcl)

A relative clause is an instance of <code>acl</code>, characterized by finiteness and usually omission of the modified noun in the embedded clause. The noun can be omitted or, more frequently, substituted by a relative pronoun (*il quale*, *cui*), relative conjunction (*che*), or an adverb (*dove*). 

```sdparse
L' inchiesta che coinvolge Bernard Tapie
acl:relcl(inchiesta, coinvolge)
```
```sdparse
La vita , in cui il mutamento avviene
acl:relcl(vita, avviene)
```
```sdparse
In un bar di piazza San Giovanni dove hanno fatto irruzione gli agenti
acl:relcl(bar, fatto)
```
```sdparse
Tutti gli esseri umani sanno di poter essere più di ciò che sono .
acl:relcl(ciò, sono)
```

<code>acl:relcl</code> is also used for case of partitive relative clauses, i.e. propositional phrases introduced by *tra cui*, *fra cui* where the verb of the subordinate clause can be elided.

```sdparse
Persone tra cui molti bambini .
acl:relcl(Persone, bambini)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Portuguese (`pt`)

*Shortdef: acl:relcl* · [Open original page](/languages/pt/dep/acl-relcl)

A relative clause modifier of an noun is a relative clause modifying
the noun.  The relation points from the noun that is modified to the
head of the relative clause. Relative clauses are finite.

```sdparse
A seca que atingiu as áreas produtoras de grãos não deve causar grandes estragos.
acl:relcl(seca, atingiu)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Ligurian (`lij`)

*Shortdef: relative clause* · [Open original page](/languages/lij/dep/acl-relcl)

The `acl:relcl` relation is used for a relative clause that modifies a noun. The modified noun has a role within the relative clause, usually represented by a relative word.

```conllu
1	o	o	DET	_	_	2	det	_	Gloss=the
2	libbro	libbro	NOUN	_	_	0	root	_	Gloss=book
3	ch’	che	PRON	_	_	5	obj	_	Gloss=that|SpaceAfter=No
4	ò	avei	AUX	_	_	5	aux	_	Gloss=I-have
5	accattou	accattâ	VERB	_	_	2	acl:relcl	_	Gloss=bought

```

Infinitival noun modifiers introduced by _da_ or _pe_ without an overt relative expression, and verbal participial modifiers, take plain [`acl`](https://universaldependencies.org/u/dep/acl.html). Adjectival modifiers take [`amod`](https://universaldependencies.org/u/dep/amod.html).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Occitan (`oc`)

*Shortdef: relative clause modifier* · [Open original page](/languages/oc/dep/acl-relcl)

The `acl:relcl` relation is used in the Old Gascon corpus **UD_Occitan-CorAG** for relative clauses modifying
a noun or a pronoun. The relation points from the head of the nominal to the head of the relative clause.


Some examples from **UD_Occitan-CorAG**:

```sdparse
car la pene qui l'escrivan passare lo deffenedor deu passar et prener \n because the sentence that the copyist will suffer the defender must suffer and take
acl:relcl(pene, passare)
obj(passare, qui)
```

```sdparse
car, si no, lo qui coelher ac deu sere decebut \n because, if not, the one who must gather it will be disappointed
acl:relcl(lo, deu)
nsubj(deu, qui)

```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Sicilian (`scn`)

*Shortdef: relative clauses* · [Open original page](/languages/scn/dep/acl-relcl)

A relative clause is an instance of <code>acl</code>, characterized by finiteness and usually omission of the modified noun in the embedded clause. The noun can be omitted or, more frequently, substituted by a relative pronoun, relative conjunction, or an adverb. 

```sdparse
Chisti èranu cosi ca iḍḍu avìa a risòrbiri
acl:relcl(cosi, risòrbiri)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->

## Old Occitan (`pro`)

*Shortdef: relative clause modifier* · [Open original page](/languages/pro/dep/acl-relcl)

The `acl:relcl` relation is used in the Old Gascon corpus **Old_Occitan-CorAG** for relative clauses modifying
a noun or a pronoun. The relation points from the head of the nominal to the head of the relative clause.

Some examples from **UD_Occitan-CorAG**:

```sdparse
car la pene qui l'escrivan passare lo deffenedor deu passar et prener \n because the sentence that the copyist will suffer the defender must suffer and take
acl:relcl(pene, passare)
obj(passare, qui)
```

```sdparse
car, si no, lo qui coelher ac deu sere decebut \n because, if not, the one who must gather it will be disappointed
acl:relcl(lo, deu)
nsubj(deu, qui)

```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:11 CET -->
