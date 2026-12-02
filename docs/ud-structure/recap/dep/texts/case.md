<!-- Editable language-specific texts for `dep/case` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: case marking* · [Open original page](/languages/fr/dep/case)

The `case` relation is used for any preposition introducing a nomial construction French.
Prepositions are treated as dependents of the noun they attach to or introduce in an "extended nominal projection".
Thus, UD does not treat a preposition as a mediator between a modified word and its object.
The `case` relation aims at providing a uniform analysis of prepositions and case in morphologically rich languages.

```sdparse
Taxation individuelle de rentrée salariale \n Individual taxation of employment income
case(rentrée, de)
```

```sdparse
je travaille dans le privé là \n I currently work in the private sector
case(privé, dans)
```

```sdparse
un rassemblement devant le ministère de l' enseignement supérieur \n a gathering in front of the Ministry of Higher Education
case(ministère, devant)
case(enseignement, de)
```

When a preposition introduce a clause, the relation [`mark`](https://universaldependencies.org/languages/fr/dep/mark) is used

```sdparse
En attendant , asseyez-vous ici \n While waiting, seat down here
mark(attendant, En)
```



<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->

## Italian (`it`)

*Shortdef: case marking* · [Open original page](/languages/it/dep/case)

In Italian, the case relation is used for any preposition introducing a noun, pronoun, adjective or adverb. Prepositions are treated as dependents of the element they attach to (or introduce) in an “extended nominal projection”. 

```sdparse
Avevano da poco lasciato la cima
case(poco, da)
```
```sdparse
Camminata da spia
case(spia, da)
```
```sdparse
Sono d' accordo su il principio
case(principio, su)
det(principio, il)
nmod(Sono, accordo)
nmod(accordo, principio)
```
```sdparse
il ministro di l' Interno
case(Interno, di)
det(Interno, l')
nmod(ministro, Interno)
```

The <code>case</code> relation can also be used for multiword expression introducing a complement. 

```sdparse
Prima di tutto 
case(tutto, Prima)
fixed(Prima, di)
```

If the head of the relation is a verb in a subordinate clause, then the correct relation is [`mark`](https://universaldependencies.org/languages/it/dep/mark). If the verb is used as a noun infinitive, then <code>case</code> is the correct relation.

```sdparse
La consegna consiste in il fare ronde notturne .
case(fare, in)
det(fare, il)
```
```sdparse
Si finisce con l' esaltare il genio maschile .
case(esaltare, con)
det(esaltare, l')
nmod(finisce, esaltare)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->

## Portuguese (`pt`)

*Shortdef: case marking* · [Open original page](/languages/pt/dep/case)

The `case` relation is used for any case-marking element which is treated as a separate syntactic word (including prepositions, postpositions, and clitic case markers). Case-marking elements are treated as dependents of the noun or clause they attach to or introduce.  The `case` relation aims at providing a more uniform analysis of nominal elements, prepositions and case in morphologically rich languages: a nominal in an oblique case will receive the same dependency structure as a nominal introduced by an adposition ("para ele" will have the same dependency relation as "lhe", for example).

```sdparse
preços de os funileiros artesanais
det(funileiros, os)
case(funileiros, case)
```

```sdparse
moradores de renda baixa
case(renda, de)
```

```sdparse
Os policiais foram a uma casa, indicada por as duas mulheres, onde estariam outros integrantes da quadrilha
det(casa, uma)
case(casa, a)
det(mulheres, as)
case(mulheres, por)
case(quadrilha, de)
det(quadrilha, a)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->

## Romanian (`ro`)

*Shortdef: case marking* · [Open original page](/languages/ro/dep/case)

The `case` relation is used for linking prepositions to their heads:

```sdparse
O văd pe Maria . \n Her see-I PE Mary . (I can see Mary.)
case(Maria, pe)
```

```sdparse
Pun cartea pe masă . \n Put-I book-the on table .
case(masă, pe)
```

When a preposition is used with non-finite verbs, it is analysed as `mark`:

```sdparse
Plecăm devreme pentru a nu întârzia . \n Leave-we early for to not be_late .
mark(întârzia, pentru)
```

Prepositions linking numerals to their nominal heads are dependents of the numerals.

```sdparse
30 de copii \n 30 of children
nummod(copii, 30)
case(30, de)
```
Compare this with numerals from 0 to 19 which take no preposition when modifying nouns:

```sdparse
3 copii \n 3 children
nummod(copii, 3)
```

Prepositions linking adverbs to their post-poned adjective or adverb heads are also `mark` on the modifying adverb:

```sdparse
incredibil de bun \n incredibly of good
advmod(bun, incredibil)
case(incredibil, de)
```

```sdparse
incredibil de bine \n incredibly of well
advmod(bine, incredibil)
case(incredibil, de)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:24 CET -->
