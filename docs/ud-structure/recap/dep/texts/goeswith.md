<!-- Editable language-specific texts for `dep/goeswith` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: goes with* · [Open original page](/languages/fr/dep/goeswith)

This relation links two parts of a word that are separated in text that is not well edited, or due to tokenization errors.


|                      |        UD_French-GSD |    UD_French-Sequoia |        UD_French-FQB |        UD_French-PUD |     UD_French-ParTUT |        UD_French-FTB |     UD_French-Spoken |
|----------------------|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|:--------------------:|
|             goeswith | [34](http://match.grew.fr/?corpus=UD_French-GSD@2.7&relation=goeswith) [0.01%] | [2](http://match.grew.fr/?corpus=UD_French-Sequoia@2.7&relation=goeswith) [0.00%] | [1](http://match.grew.fr/?corpus=UD_French-FQB@2.7&relation=goeswith) [0.00%] | [3](http://match.grew.fr/?corpus=UD_French-PUD@2.7&relation=goeswith) [0.01%] | [1](http://match.grew.fr/?corpus=UD_French-ParTUT@2.7&relation=goeswith) [0.00%] |      **===========** |      **===========** |

This relation is rarely used in the French treebank.
Most of the times, it is used in cases where the `-` character is missing in the original text like in *lui même* (should be *lui-même*).

```sdparse
Nous avons testé le restaurant ce week end \n We tested this restaurant this week-end
goeswith(week,end)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:48 CET -->

## Italian (`it`)

*Shortdef: goes with* · [Open original page](/languages/it/dep/goeswith)

<code>goeswith</code> is used in (very few) cases of not well-edited text.

```sdparse
1 ° gennaio
goeswith(1, °)
amod(gennaio, 1)
```
```sdparse
Sta sera tempesta più grande di ieri
goeswith(Sta, sera)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:48 CET -->

## Portuguese (`pt`)

*Shortdef: goes with* · [Open original page](/languages/pt/dep/goeswith)

This relation links two parts of a word that are separated in text
that is not well edited.
The head is in some sense the “main” part, often the second part.

```sdparse
Computa dor é um aparelho .
goeswith(Computa, dor)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:48 CET -->
