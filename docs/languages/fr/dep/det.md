# `det` — determiner

*French (`fr`) · Dependency Relations*


A determiner is the relation between the head of a nominal phrase and its determiner.

```sdparse
Les fleurs sont magnifiques \n The flowers are beautiful
det(fleurs, Les)
```

```sdparse
Quel livre préfères-tu ? \n Which book do you prefer ?
det(livre, Quel)
```

```sdparse
donc la vigilance sera accrue à ce moment -là \n so there will be increased vigilance at that time
det(vigilance,la)
det(moment,ce)
```

Possessive determiners are marked as `det` in French (unlike the English data whet the [`nmod:poss`](https://universaldependencies.org/languages/fr/dep/nmod) relation is used):

```sdparse
Mon ami  \n My friend
det(ami, Mon)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:39 CET -->
