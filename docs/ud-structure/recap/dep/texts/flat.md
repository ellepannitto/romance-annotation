<!-- Editable language-specific texts for `dep/flat` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: name* · [Open original page](/languages/fr/dep/flat)

The `flat` relation is one of the three relations for MWE in UD (together with [`compound`](https://universaldependencies.org/languages/fr/dep/compound) and [`fixed`](https://universaldependencies.org/languages/fr/dep/fixed)).
It is used for proper nouns constituted of multiple nominal elements.
For example, `flat` would be used between the words of _Hillary Rodham Clinton, New York,_ or _Carl XVI Gustaf_ but not to replace the usual relations in a phrasal or clausal name like _The king of Belgium_ or the novels _The Lord of the Rings_ and _Captured By Aliens_.

Words joined by `flat` should all be part of a minimal noun phrase;
otherwise regular syntactic relations should be used.
This is basically similar to the treatment of noun compounds with [`compound`](https://universaldependencies.org/languages/fr/dep/compound), except that in many cases parts of the name may be another nominal element such as an adjective _(United Airlines)_.

In general, names are annotated in a flat, head-initial structure, in which all words in the name modify the head using the `flat` label.

```sdparse
Cervélo Test Team
name(Team, Cervélo)
name(Team, Test)
```

For names with a clear syntactic modification structure, the dependencies should instead reflect the syntactic modification structure using regular syntactic relations, as in:

```sdparse
<< La Belle et la Bête >> \n The Beauty and the Beast
conj(Belle, Bête)
cc(Belle, et)
det(Belle, La)
det(Bête, la)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:46 CET -->

## Italian (`it`)

*Shortdef: flat multiword expression* · [Open original page](/languages/it/dep/flat)

The `flat` relation is one of three relations for multiword expressions multiword expressions (MWEs) in UD 
(the other two being [`fixed`](https://universaldependencies.org/languages/it/dep/fixed) and [`compound`](https://universaldependencies.org/languages/it/dep/compound)). It used for names and dates.

 It is not used to replace the usual relations in a phrasal or clausal name, like titles of books, where the actual dependencies should be preserved. 
 An exception is for foreign phrases which cannot be given a compositional analysis. 
 
```sdparse
1 dicembre 2016
flat(1, dicembre)
flat(1, 2016)
```

The following specialisations of `flat` are used in Italian:
* [flat:name](flat-name) for names.
* [`flat:foreign`](https://universaldependencies.org/languages/it/dep/flat-foreign) for foreign phrases.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:46 CET -->

## Portuguese (`pt`)

*Shortdef: flat nominal structure* · [Open original page](/languages/pt/dep/flat)

`flat` is one of the three relations for compounding in UD (together
with [`compound`](https://universaldependencies.org/languages/pt/dep/compound) and [`fixed`](https://universaldependencies.org/languages/pt/dep/fixed)).
It is used for proper nouns constituted of multiple nominal
elements. For example, `flat` would be used between the words of
_Hillary Clinton, Rio de Janeiro,_ or _Dom Pedro I_ but not to
replace the usual relations in a phrasal or clausal name like _O rei da Suécia_ or the novels _O senhor dos anéis_.
Words joined by `flat` should all be part of a minimal noun phrase;
otherwise regular syntactic relations should be used.  This is
basically similar to the treatment of noun compounds with
[`compound`](https://universaldependencies.org/languages/pt/dep/compound), except that in many cases parts of the name may be
another nominal element such as an adjective _(Páginas Amarelas)._

In general, names are annotated in a flat, head-initial structure, in
which all words in the name modify the first one using the `flat`
label.

```sdparse
Dom Pedro I
flat(Dom-1, I-3)
flat(Dom-1, Pedro-2)
```

For organization names with clear syntactic modification structure, the dependencies should reflect the syntactic modification structure using regular syntactic relation, as in:.

```sdparse
Procuradoria Geral da República
amod(Procuradoria, Geral)
compound(Procuradoria, República)
```

In addition, regular syntactic relations are used:
(i) for a modifying determiner or
(ii) to connect together the words of a description or name which involve embedded prepositional phrases, sentences, etc.

```sdparse
os Estados Unidos
det(Estados, os)
```

```sdparse
Miguel de Cervantes
flat(Miguel, Cervantes)
case(Cervantes, de)
```

```sdparse
O rei de a Suécia
det(rei-2, O-1)
nmod(rei-2, Suécia-4)
case(Suécia-4, de-3)
```

```sdparse
Rio de Janeiro
case(Janeiro, de)
nmod(Rio, Janeiro)
```

In the case of proper entities named after people, e.g. _Fundação Getúlio Vargas_, the `flat` relation should only be used inside the person name, with the rest of the construction analyzed compositionally using normal syntactic relations:

```sdparse
Fundação Getúlio Vargas
compound(Fundação, Getúlio)
flat(Getúlio, Vargas)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:46 CET -->

## Ligurian (`lij`)

*Shortdef: flat multiword expression* · [Open original page](/languages/lij/dep/flat)

The `flat` relation is used for words in an expression with no clear syntactic head. Each word after the first attaches directly to the first word.

Personal names are a common use of `flat`, as in _o scrittô Poulo Foggetta_ “the writer Poulo Foggetta”:

```conllu
1	o	o	DET	_	_	2	det	_	Gloss=the
2	scrittô	scrittô	NOUN	_	_	0	root	_	Gloss=writer
3	Poulo	Poulo	PROPN	_	_	2	appos	_	Gloss=Poulo
4	Foggetta	Foggetta	PROPN	_	_	3	flat	_	Gloss=Foggetta

```

Names and foreign expressions whose internal syntactic structure is clear are analysed using their ordinary dependency relations.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:46 CET -->
