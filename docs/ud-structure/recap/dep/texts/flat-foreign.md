<!-- Editable language-specific texts for `dep/flat:foreign` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: foreign words* · [Open original page](/languages/fr/dep/flat-foreign)

We use `flat:foreign` to label sequences of foreign words.
These are given a linear analysis: the head is the first token in the foreign phrase.

It applies to quoted foreign text incorporated in a sentence/discourse
of the host language.

```sdparse
C'est le créateur de The Tenth \n He is the creator of The Tenth
flat:foreign(The, Tenth)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:46 CET -->

## Italian (`it`)

*Shortdef: foreign phrases* · [Open original page](/languages/it/dep/flat-foreign)

The `flat:foreign` relation is a specialization of `flat` used for foreign phrases, which cannot be given a compositional analysis.

Phrases are annotated in a flat, head-initial structure, in which all words in the phrase modify the first one using the <code>flat:foreign</code> label.

```sdparse
pro capite
flat:foreign(pro, capite)
```

```sdparse
vertical work station
flat:foreign(vertical, work)
flat:foreign(vertical, station)
```

```sdparse
c' est très facile
flat:foreign(c', est)
flat:foreign(c', très)
flat:foreign(c', facile)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:46 CET -->
