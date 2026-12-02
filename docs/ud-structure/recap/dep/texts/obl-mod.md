<!-- Editable language-specific texts for `dep/obl:mod` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: oblique modifier* · [Open original page](/languages/fr/dep/obl-mod)

**UD_French-Spoken**, **UD_French-Sequoia** and **UD_French-GSD** use the `obl:mod` relation for nominal adjuncts.
They can be (but are not always) introduced by a preposition.

Here is an example from **UD_French-Spoken** :

```sdparse
oui oui je prends le métro le matin à huit heures et demie \n yes i take the underground in the morning at eight thirty
obl:mod (prends, heures)
obl:mod (prends, matin)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:06 CET -->

## Old French (`fro`)

*Shortdef: non-argumental or redundant adverbial pronouns* · [Open original page](/languages/fro/dep/obl-mod)

This covers spatial uses of *y*/*i* and *en*:

```sdparse
si i voit ele chelui qui avoit esté ses barons
obl:mod(voit, i)
```

Redundant *en* also fall under this label:

```sdparse
si en eut pitié du marchis
obl:mod(eut, en)
```

<!-- **TO DO:** The two relations, `obl` and `advmod`, are actually functionally identical,
but the former is used for nominals. The double label should thus be dissolved. If the
UPOS tag is [`PRON`](https://universaldependencies.org/languages/fro/pos/PRON), the relation should be `obl`. If the UPOS tag is [`ADV`](https://universaldependencies.org/languages/fro/pos/ADV), the relation
should be `advmod`. Most of the occurrences are currently tagged `ADV`. -->


<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:06 CET -->

## Middle French (`frm`)

*Shortdef: adverbial modifier confusable with an oblique dependent* · [Open original page](/languages/frm/dep/obl-mod)

The double labelling accounts for the difficulty to decide between [`obl`](https://universaldependencies.org/u/dep/obl.html) and [`advmod`](https://universaldependencies.org/u/dep/advmod.html)
relations (_en_ and _i_).


```sdparse
et y fist tendre ses pavillions
cc:nc(fist, et)
obl:mod(fist, y)
xcomp(fist, tendre)
obj(tendre, pavillons)
det(pavillons, ses)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:06 CET -->
