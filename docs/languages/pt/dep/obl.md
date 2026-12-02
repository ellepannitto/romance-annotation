# `obl` — oblique nominal

*Portuguese (`pt`) · Dependency Relations*


In UD, the `obl` relation is used for a nominal dependent of a verb. 
However, this dependent is neither a subject (for which we use the [`nsubj`](https://universaldependencies.org/languages/pt/dep/nsubj) relation) nor a direct object (for which we use the [`obj`](https://universaldependencies.org/languages/pt/dep/obj) relation). The relation is specially useful for annotate the adjunct adverbials that are noun phrase or nouns:

```sdparse
Concentre-se nas suas aspirações e então siga com confiança na direção dos seus objetivos.
obl(siga, confiança)
case(confiança, com)
```


<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:03 CET -->
