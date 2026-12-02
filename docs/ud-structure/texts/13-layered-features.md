<!-- Editable language-specific documentation texts for: 3.3. Layered features -->
<!-- Add inline notes anywhere on their own line using: @NoteYourName: your comment -->
<!-- Example: @NoteLudovica: this section is useless because it's not language-specific -->

## Catalan (`ca`)

**Source: `index.md` — Morphology › Pronouns, Determiners, Quantifiers (relevant lines)** ([open full Catalan docs](/languages/ca/))

* There is one [layered feature](https://universaldependencies.org/u/overview/feat-layers.html), [Number[psor]]().

## Spanish (`es`)

**Source: `feat/Number-psor.md`** ([open full Spanish docs](/languages/es/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Sing">Sing</a></td>
  <td><a href="#Plur">Plur</a></td>
</tr>
</table>

Possessive [pronouns](PRON) and [determiners](DET) may have two different numbers: that of the possessed object (in
agreement with the modified noun, inflectional feature) and that of the possessor (inherent, lexical feature). The
`Number[psor]` feature denotes the possessor's number.


****
<a name="Sing">`Sing`</a>: singular possessor

In Spanish, specific possessive determiners are used for singular possessors in the first and second person. The
third-person possessive, _su_, is common for singular and plural possessors.

****
Examples

* _Mi libro_ "My book"
* _Mis libros_ "My books"
* _Tu coche_ "Your (singular) car"
* _Su casa_ "His/Her house"


****
<a name="Plur">`Plur`</a>: plural possessor

Similarly, when the possessor is plural, other specific determiners are used in the first and second person.

****
Examples

* _Nuestro libro_ "Our book"
* _Nuestros libros_ "Our books"
* _Vuestro coche_ "Your (plural) car"
* _Su casa_ "Their house"

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:53 CET -->

**Source: `index.md` — Morphology › Pronouns, Determiners, Quantifiers (relevant lines)** ([open full Spanish docs](/languages/es/))

* There is one [layered feature](https://universaldependencies.org/u/overview/feat-layers.html), [Number[psor]]().

**Source: `index.md` — Syntax › Core Arguments, Oblique Arguments and Adjuncts (relevant lines)** ([open full Spanish docs](/languages/es/))

1	Mi	mi	DET	_	Number=Sing|Number[psor]=Sing|Person=1|Poss=Yes|PronType=Prs	2	det	_	Gloss=my
1	Mi	mi	DET	_	Number=Sing|Number[psor]=Sing|Person=1|Poss=Yes|PronType=Prs	2	det	_	Gloss=my

**Dedicated `feat/` pages (1)**: [`Number:psor`](/languages/es/feat/Number-psor)

## French (`fr`)

**Source: `feat/Number-psor.md`** ([open full French docs](/languages/fr/))

Possessive [determiners](DET) may have two different numbers: that of the possessed object (in agreement with the modifying noun, inflectional feature) and that of the possessor (inherent, lexical feature). The `Number[psor]` feature denotes the possessor's number.

****
<a name="Sing">`Sing`</a>: singular possessor

****
Examples

* [fr] _<b>mon</b> ballon_ “my balloon” `Number[psor]=Sing|Number=Sing`
* [fr] _<b>mes</b> ballons_ “my balloons” `Number[psor]=Sing|Number=Plur`

****
<a name="Plur">`Plur`</a>: plural possessor

****
Examples

* [fr] _<b>notre</b> ballons_ “our balloon” `Number[psor]=Plur|Number=Sing`
* [fr] _<b>nos</b> ballons_ “our balloons” `Number[psor]=Plur|Number=Plur`

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:53 CET -->

**Source: `feat/Person-psor.md`** ([open full French docs](/languages/fr/))

The `Number[psor]` feature denotes the possessor's number of possessive [determiners](DET).

****
<a name="1">`1`</a>: first person possessor

****
Examples

* [fr] _<b>mon</b> ballon_ “my balloon” `Person[psor]=1`
* [fr] _<b>mes</b> ballons_ “my balloons” `Person[psor]=1`

****
<a name="2">`2`</a>: second person possessor

****
Examples

* [fr] _<b>ton</b> ballon_ “your balloon” `Person[psor]=2`
* [fr] _<b>tes</b> ballons_ “your balloons” `Person[psor]=2`

****
<a name="3">`3`</a>: third person possessor

****
Examples

* [fr] _<b>son</b> ballon_ “her/his balloon” `Person[psor]=3`
* [fr] _<b>ses</b> ballons_ “her/his balloons” `Person[psor]=3`

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:37:57 CET -->

**Source: `index.md` — Morphology › Pronouns, Determiners, Quantifiers (relevant lines)** ([open full French docs](/languages/fr/))

- [layered features](https://universaldependencies.org/u/overview/feat-layers.html) [Number[psor]]() and [Person[psor]]() are used on possessive personal determiners to indicate possessor related features.
 - `Number[cxtx]` and `Gender[cxtx]` when the corresponding feature is not morphologically marked but can be inferred from the context.
 - `Number[lex]` and `Gender[lex]` when the corresponding feature is lexical and not morphological , such as the [`Gender`](https://universaldependencies.org/languages/fr/feat/Gender) of nouns
 - `Tense[denom]`, which is used for denominative features (associated with `VerbForm=Part`).

**Dedicated `feat/` pages (2)**: [`Number:psor`](/languages/fr/feat/Number-psor), [`Person:psor`](/languages/fr/feat/Person-psor)

## Romanian (`ro`)

**Source: `index.md` — Morphology › Pronouns, Determiners, Quantifiers (relevant lines)** ([open full Romanian docs](/languages/ro/))

* There are two layered features, [Gender[psor]]() and [Number[psor]](). They appear with certain possessive

**Source: `index.md` — Morphology › Other Features (relevant lines)** ([open full Romanian docs](/languages/ro/))

* Besides the layered features listed above, there are several other language-specific features:
