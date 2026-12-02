<!-- Editable language-specific documentation texts for: 3.6. Foreign expressions and code-switching -->
<!-- Add inline notes anywhere on their own line using: @NoteYourName: your comment -->
<!-- Example: @NoteLudovica: this section is useless because it's not language-specific -->

## Catalan (`ca`)

**Source: `index.md` — Syntax › Subordination (relevant lines)** ([open full Catalan docs](/languages/ca/))

it corresponds to English “the one”; if it is indefinite _(un, una),_ it corresponds to “one”.

## Spanish (`es`)

**Source: `feat/Foreign.md`** ([open full Spanish docs](/languages/es/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Yes">Yes</a></td>
</tr>
</table>


The Foreign feature marks tokens that are not native to the text's language. These can include borrowed words, code-switching, or entire phrases in another language. In the context of the Spanish Universal Dependencies treebank, the Foreign feature would be applied to words that are not part of the Spanish language but appear in the text.

****
<a name="Yes">`Yes`</a>: it is foreign

Boolean feature. Is this a foreign word?

****
Examples

* _Voy a hacer hiking este fin de semana._ "I'm going to go hiking this weekend."
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:42 CET -->

**Source: `pos/X.md`** ([open full Spanish docs](/languages/es/))

****
Definition

The `X` tag is used for words that for some reason cannot be assigned a real part-of-speech category.
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:30 CET -->

**Source: `index.md` — Morphology › Tags (relevant lines)** ([open full Spanish docs](/languages/es/))

* _estar_ “to be” for the progressive (_mis hijos están estudiando inglés_ “my children are studying English”)

**Dedicated `feat/` pages (1)**: [`Foreign`](/languages/es/feat/Foreign)

**Dedicated `pos/` pages (1)**: [`X`](/languages/es/pos/X)

## French (`fr`)

**Source: `dep/flat-foreign.md`** ([open full French docs](/languages/fr/))

We use `flat:foreign` to label sequences of foreign words.
These are given a linear analysis: the head is the first token in the foreign phrase.

It applies to quoted foreign text incorporated in a sentence/discourse
of the host language.

```sdparse
C'est le créateur de The Tenth \n He is the creator of The Tenth
flat:foreign(The, Tenth)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:46 CET -->

**Source: `pos/X.md`** ([open full French docs](/languages/fr/))

****
Definition

The tag X is used for words that for some reason cannot be assigned a real part-of-speech category.

<b>Note:</b> Some acronyms and foreign words which could be assigned a real part-of-speech category have not yet been fixed and are still marked as `X`.


****
Examples

- _etc_
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:31 CET -->

**Source: `index.md` — Syntax › Relations Overview (relevant lines)** ([open full French docs](/languages/fr/))

| flat:foreign | 131 | 1075 |  | 3 | 113 | 6 | 136 |

**Dedicated `dep/` pages (1)**: [`flat:foreign`](/languages/fr/dep/flat-foreign)

**Dedicated `pos/` pages (1)**: [`X`](/languages/fr/pos/X)

## Galician (`gl`)

**Source: `index.md` — Syntax (relevant lines)** ([open full Galician docs](/languages/gl/))

* [`flat:foreign`](https://universaldependencies.org/u/dep/flat.html) for foreign complex names with different structures.

## Italian (`it`)

**Source: `feat/Foreign.md`** ([open full Italian docs](/languages/it/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Yes">Yes</a></td>
</tr>
</table>

Boolean feature. Is this a foreign word? Not a loan word and not a
foreign name but a genuinely foreign word appearing inside native
text, e.g. inside direct speech, titles of books etc. This feature
would apply either to the `u-pos/X` part of speech (unanalyzable token), or
to other parts of speech if we know and are willing to annotate the
class to which the word belongs in its original language.


****
<a name="Yes">`Yes`</a>: it is foreign

Example: 

* _Nel 1630 Ferdinando Secondo emise un vero proprio corpus legislativo chiamato <b>Statuta Valachorum</b>._
* _Capri, Procida, Ischia, Giglio, Eolie e Ponza <b>off limits</b> per i turisti con la macchina._
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:42 CET -->

**Source: `dep/flat-foreign.md`** ([open full Italian docs](/languages/it/))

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

**Source: `pos/X.md`** ([open full Italian docs](/languages/it/))

****
Definition

The tag `X` is used for words that for some reason cannot be assigned
a real part-of-speech category.

Note that the universal guidelines recommend the usage of `X` for cases of code-switching where it is not possible (or meaningful) to analyze the intervening language grammatically (and where the dependency relation _foreign_ is
typically used in the syntactic analysis). The PoS tag in Italian for such cases is SW (foreign noun) and is mapped into X in the conversion.

This usage does not extend to ordinary loan words where it is assigned a normal
part-of-speech. 


****
Examples

* <b>tout court</b>
* <b>res nullius</b>
* <b>pro capite</b>
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:31 CET -->

**Source: `index.md` — Morphology › Tags (relevant lines)** ([open full Italian docs](/languages/it/))

* The use of [`PART`](https://universaldependencies.org/languages/it/pos/PART) is limited to possessive markers in English names: [en] ‘s. Examples: *Wendy 's*, *McDonald 's*.

**Source: `index.md` — Syntax (relevant lines)** ([open full Italian docs](/languages/it/))

* [`flat:foreign`](https://universaldependencies.org/languages/it/dep/flat-foreign) for non-first words in quoted foreign phrases

**Dedicated `feat/` pages (1)**: [`Foreign`](/languages/it/feat/Foreign)

**Dedicated `dep/` pages (1)**: [`flat:foreign`](/languages/it/dep/flat-foreign)

**Dedicated `pos/` pages (1)**: [`X`](/languages/it/pos/X)

## Portuguese (`pt`)

**Source: `index.md` — Morphology › Tags (relevant lines)** ([open full Portuguese docs](/languages/pt/))

* _estar_ “to be” for the progressive (_meus filhos estão estudando inglês_ “my children are studying English”)
