<!-- Editable language-specific texts for `dep/compound` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: compound* · [Open original page](/languages/fr/dep/compound)

The `compound` relation is one of three relations for multiword expressions (MWEs) (the other two being [`fixed`](https://universaldependencies.org/languages/fr/dep/fixed) and [`flat`](https://universaldependencies.org/languages/fr/dep/flat)).
It is rarely used in French corpora and not used at all in **UD_French-FTB** and in **UD_French-Sequoia**.

```sdparse
ambiance chalet \n
compound(ambiance, chalet)
```

```sdparse
début décembre  \n beginning (of) December
compound(début, décembre)
```

Here are some examples from **UD_French-Spoken**:

```sdparse
alors vote sanction ou pas \n so sanction vote or not
compound(vote,sanction)
```

```sdparse
ce serveur américain est une sorte de club VIP réservé à la jet set \n this american server is a kind of VIP club only for the jet set
compound(jet,set)
```

```sdparse
elle voit le garçon pâtissier \n she can see the young pastry chef
compound(garçon,pâtissier)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:29 CET -->

## Italian (`it`)

*Shortdef: compound* · [Open original page](/languages/it/dep/compound)

`compound` in Italian is used for noun compounds and numbers (e.g. numbers expressed alphabetically). <code>compound</code> is not used to mark only traditional compounds, but also terms that frequently appear together, words juxtaposed or separated by graphical signs (like "-"). 

```sdparse
gli uffici leva
compound(uffici, leva)
```
```sdparse
il campo profughi
compound(profughi, campo)
```
```sdparse
la data limite
compound(data, limite)
```
```sdparse
tra donne deputate
compound(donne, deputate)
```
```sdparse
la parola chiave
compound(parola, chiave)
```
```sdparse
l' indirizzo e-mail
compound(indirizzo, e-mail)
```
```sdparse
Oggi la 10 km donne
compound(km, donne)
det(km, la)
nummod(km, 10)
```
```sdparse
200 mila
compound(mila, 200)
```
```sdparse
Centro - destra
compound(Centro, destra)
punct(Centro, -)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:29 CET -->

## Portuguese (`pt`)

*Shortdef: compound* · [Open original page](/languages/pt/dep/compound)

`compound` is one of the three relations in UD for compounding.

It is used for

- any kind of X<sup>0</sup> compounding: noun compounds (e.g., *linha vermelha*), but also verb and
adjective compounds that are more common in other languages (_guarda-chuva, nova era_).
```sdparse
nova era
compound(era, nova)
```


- for numbers

```sdparse
a décima primeira rodada
compound(décima, primeira)
```

```sdparse
vendas de US$ 150 milhões
compound(milhões, 150)
```


The two other compounding relations are:

- [`fixed`](https://universaldependencies.org/languages/pt/dep/fixed) for fixed grammaticized expressions with function words
- [`flat`](https://universaldependencies.org/languages/pt/dep/flat) for proper nouns constituted of multiple nominal elements
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:29 CET -->

## Romanian (`ro`)

*Shortdef: compound* · [Open original page](/languages/ro/dep/compound)

`compound` is used for linking compound words of any part of speech:

```sdparse
Am patru mii de lei . \n Have-I four thousand of lei .
compound(mii, patru)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:29 CET -->
