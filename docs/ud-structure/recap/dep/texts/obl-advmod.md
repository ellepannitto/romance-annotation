<!-- Editable language-specific texts for `dep/obl:advmod` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Middle French (`frm`)

*Shortdef: adverbial modifier confusable with an oblique dependent* · [Open original page](/languages/frm/dep/obl-advmod)

The double labelling accounts for the difficulty to decide between [`obl`](https://universaldependencies.org/u/dep/obl.html) and [`advmod`](https://universaldependencies.org/u/dep/advmod.html)
relations (_en_ and _i_).

**TO DO:** The two relations, `obl` and `advmod`, are actually functionally identical,
but the former is used for nominals. The double label should thus be dissolved. If the
UPOS tag is [`PRON`](https://universaldependencies.org/u/pos/PRON.html), the relation should be `obl`. If the UPOS tag is [`ADV`](https://universaldependencies.org/u/pos/ADV.html), the relation
should be `advmod`. Most of the occurrences are currently tagged `ADV`.
Add an actual Middle french example.


```sdparse
Il en apelet e ses dux e ses cuntes
nsubj(apelet, Il)
obl:advmod(apelet, en)
obj(apelet, dux)
cc(dux, e-4)
det(dux, ses-5)
conj(dux, cuntes)
cc(cuntes, e-7)
det(cuntes, ses-8)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:03 CET -->
