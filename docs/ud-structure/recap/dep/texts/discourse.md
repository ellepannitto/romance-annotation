<!-- Editable language-specific texts for `dep/discourse` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: discourse element* · [Open original page](/languages/fr/dep/discourse)

This is used for interjections and other discourse particles and elements, which are not clearly linked to the structure of the sentence except in an expressive way.

```sdparse
Waouh , c' était fun :) \n Wow , that was fun :)
discourse(fun, :)-6)
discourse(fun, Waouh)
```

```sdparse
Bref , une occasion à ne pas laisser passer \n In short, an opportunity that should not be passed on
discourse(occasion, Bref)
```

```sdparse
je traverse euh face à la euh MDE \n I cross the road uh in front of the uh MDE
discourse(traverse-2,euh-3)
discourse(la-6,euh-7)
```

```sdparse
bah ça parait normal \n well it looks ok
discourse(parait,bah)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:41 CET -->

## Italian (`it`)

*Shortdef: discourse element* · [Open original page](/languages/it/dep/discourse)

This is used for interjections and other discourse particles and elements (which are not clearly linked to the structure of the sentence, except in an expressive way). In Italian the use of <code>discourse</code> is attested for interjections (or nouns used as interjections) only, but is also generally recommended for emoticons or elements POS tagged as <code>SYM</code> not elsewhere classified.

```sdparse
Grazie/INTJ Italia , ti ho dato l' oro .
discourse(dato, Grazie)
```
```sdparse
Sì/INTJ , proprio l' Italia .
discourse(Italia, Sì)
```
```sdparse
Brava , brava , complimenti/INTJ .
discourse(Brava, complimenti)
```

<code>discourse:emo</code> is used in PoSTWITA for emoticons/emojis.

[discourse:filler](discourse-filler) is used in KIParla, a corpus of spoken Italian, for fillers (filled pauses and function words used as fillers).

[discourse:tag](discourse-tag) is used in KIParla for tags that ask the interlocutor for confirmation (*no*, *giusto*).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:41 CET -->

## Portuguese (`pt`)

*Shortdef: discourse element* · [Open original page](/languages/pt/dep/discourse)

This is used for [interjections](u-pos/INTJ) and other discourse [particles](u-pos/PART) and
elements (which are not clearly linked to the structure of the
sentence, except in an expressive way). We generally follow the
guidelines of what the Penn Treebanks count as an INTJ.  They define
this to include: interjections (*claro*, *não*, *pronto*), fillers
(*hum*, *hahaha*), and discourse markers (*bem*, *na verdade*, but
not *você sabe*).

```sdparse
ROOT Não , não e não
root(ROOT, Não-2)
discourse(Não-2, não-4)
discourse(Não-2, não-6)
cc(não-6, e)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:41 CET -->
