<!-- Editable language-specific texts for `dep/punct` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: punctuation* · [Open original page](/languages/es/dep/punct)

This document is a stub for the language-specific documentation
for `punct`.

```sdparse
Cierra la puerta ! \n Close the door !
punct(Cierra, !)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:12 CET -->

## French (`fr`)

*Shortdef: punctuation* · [Open original page](/languages/fr/dep/punct)

This is used for any piece of punctuation in a clause, regardless of its function.
The punctuation mark is attached to the head of the phrase or clause to which it belongs unless this introduces a non-projective dependency.
More discussion on punctuation can be found on the universal dependency page (`u-dep/punct`).

```sdparse
Tous les bénéfices sont hors-taxe ! \n All profits are tax-free !
punct(hors-taxe, !)
```

```sdparse
S' il pleut , on sera mouillé . \n If it rains , we will get wet .
punct(pleut, ,)
punct(mouillé, .)
```

Since the **UD_French-Spoken** corpus is an oral corpus, there are no punctuation signs (apart from hyphens in certain words or constructions).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:12 CET -->

## Italian (`it`)

*Shortdef: punctuation* · [Open original page](/languages/it/dep/punct)

This element is used for any piece of punctuation in a clause. 
The last punctuation mark of the sentence (usually a full stop or interrogative/exclamation mark) always depends on the root; within the relevant unit, a punctuation mark is attached at the highest possible node that preserves projectivity. In general, tokens with the relation <code>punct</code> always attach to content words (except in cases of ellipsis) and can never have dependents on their own.

```sdparse
Evacuata la Tate Gallery .
punct(Tate, .)
```
```sdparse
Le è simpatica Nicole Kidman ?
punct(simpatica, ?)
```
```sdparse
Purché i partiti non si rimettano a litigare ...
punct(rimettano, ...)
```

A punctuation mark separating coordinated units is attached to the following conjunct.

```sdparse
Proiettavano Dreyer , Bergman , Kazan , De Sica 
punct(Bergman, ,-3)
punct(Kazan, ,-5)
punct(De, ,-7)
```

A punctuation mark preceding or following a dependent unit is attached to that unit.

```sdparse
" Chirac , ricorda ti Hiroshima "
punct(ricorda, "-1)
punct(Chirac, ,)
punct(ricorda, "-7)
```

Paired punctuation marks (e.g. quotes and brackets, sometimes also dashes, commas and other) should be attached to the same word unless that would create non-projectivity. This word is usually the head of the phrase enclosed in the paired punctuation.

```sdparse
I carri armati , quando si muovevano , andavano a Budapest
punct(muovevano, ,-4)
punct(muovevano, ,-8)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:12 CET -->

## Portuguese (`pt`)

*Shortdef: punctuation* · [Open original page](/languages/pt/dep/punct)

This is used for any piece of punctuation in a clause, if punctuation
is being retained in the typed dependencies. This relation is universal.

```sdparse
Tem sentido -- aliás, muitíssimo sentido.
punct(Tem, --)
punct(sentido,  ,)
punct(Tem, .)
```

Tokens with the relation `u-dep/punct` always attach to content words (except in cases of ellipsis) and can never have dependents.
Since `punct` is not a normal dependency relation, the usual criteria for determining the head word do not apply.
Instead, we use the following principles:

1. A punctuation mark separating coordinated units is attached to the first conjunct.
2. A punctuation mark preceding or following a subordinated unit is attached to this unit.
3. Within the relevant unit, a punctuation mark is attached at the highest possible node that preserves projectivity.
4. Paired punctuation marks (quotes and brackets) should be attached to the same word unless that would create non-projectivity. This word is usually the head of the phrase enclosed in the paired punctuation.

<div id="punct1" class="sd-parse">
Os jogadores se dividem pelos dez quartos do alojamento , equipados com frigobar , ar condicionado , televisão e telefone .
nmod(equipados, frigobar)
conj(frigobar, ar condicionado)
conj(frigobar, televisão)
conj(frigobar, telefone)
cc(telefone, e)
punct(ar condicionado, ,-14)
punct(televisão, ,-17)
punct(dividem, .)
</div>

<div id="punct2" class="sd-parse">
«É uma coisa do Primeiro Mundo», afirmou o levantador Maurício (leia matéria ao lado).
punct(coisa, «)
punct(coisa, »)
punct(coisa, ,)
punct(leia, ()
punct(leia, ))
punct(afirmou, .)
</div>
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:12 CET -->
