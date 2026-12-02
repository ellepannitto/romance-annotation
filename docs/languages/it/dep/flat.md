# `flat` — flat multiword expression

*Italian (`it`) · Dependency Relations*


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
