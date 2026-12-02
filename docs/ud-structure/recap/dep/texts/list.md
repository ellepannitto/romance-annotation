<!-- Editable language-specific texts for `dep/list` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Italian (`it`)

*Shortdef: list* · [Open original page](/languages/it/dep/list)

`list` is used for list items.

The relation is mostly used in the PoSTWITA-UD treebank for examples like the following:

```sdparse
TT ITALIA 05:28 1. #cinemaInChiesa 2. #serviziopubblico 3. #Grillo 4. Trota 5. Levon Helm 6. Damon and Elena 7. Prince Of Persia 8. Lega
list(TT, #cinemaInChiesa)
list(TT, #serviziopubblico)
list(TT, #Grillo)
list(TT, Trota)
list(TT, Levon)
list(TT, Damon)
list(TT, Prince)
list(TT, Lega)
```

<code>list</code> covers bullet points, numbered lists and similar cases, as illustrated above. However it does **not** cover list items constructed with coordinating conjunctions and punctuation: those cases are covered by the dependency relations [`cc`](https://universaldependencies.org/languages/it/dep/cc) and [`conj`](https://universaldependencies.org/languages/it/dep/conj).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:50 CET -->

## Portuguese (`pt`)

*Shortdef: list* · [Open original page](/languages/pt/dep/list)

The `list` relation is used for chains of comparable items. In lists
with more than two items, all items of the list should modify the
first one. Informal and web text often contains passages which are
meant to be interpreted as lists but are parsed as single
sentences. Email signatures often contain these structures, in the
form of contact information: the different contact information items
are labeled as `list`; the key-value pair relations are labeled
as [`appos`](https://universaldependencies.org/languages/pt/dep/appos).

```sdparse
Steve Jones Phone: 555-9814 Email: jones@abc.edf
name(Steve-1, Jones-2)
list(Steve-1, Phone:-3)
list(Steve-1, Email:-5)
appos(Phone:-3, 555-9814-4)
appos(Email:-5, jones@abc.edf-6)
```

Another place where `list` has been used is for a sequence of
attributes or descriptive terms used as the title line of a review
(such as product or restaurant reviews, etc.:

```sdparse
Long Lines , Silly Rules , Rude Staff , Ok Food
list(Lines, Rules)
list(Lines, Staff)
list(Lines, Food)
```

However, `list` should not be over-used. If a construction can be
easily analyzed using the grammatical relations of standard sentences,
such as when there is overt coordination, then it should be analyzed
with these more standard relations, even if it is laid out as a list
typographically.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:50 CET -->
