<!-- Editable language-specific documentation texts for: 1.5. Typos and other errors in underlying text -->
<!-- Add inline notes anywhere on their own line using: @NoteYourName: your comment -->
<!-- Example: @NoteLudovica: this section is useless because it's not language-specific -->

## Spanish (`es`)

**Source: `dep/discourse-filler.md`** ([open full Spanish docs](/languages/es/))

The `discourse:filler` subtype of the [`discourse`](https://universaldependencies.org/u/dep/discourse.html) relation is used in spoken data for sounds
that have no syntactic or semantic function (they correspond to a pause rather than a real word).
The filler is attached to the head of the phrase in which it occurs.

```sdparse
Yo le suelo decir a mi hermano : Joe , cuidao , eh . \n I him use-to say to my brother : Joe , careful , eh .
discourse:filler(cuidao, eh-13)
```



<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->

**Source: `dep/reparandum.md`** ([open full Spanish docs](/languages/es/))

We use `reparandum` to indicate disfluencies overridden in a speech repair. The disfluency is the dependent of the
repair. Such cases, though, do not appear in the AnCora, GSD or PUD treebanks of written Spanish.

Incomplete words that are later corrected and pronounced in their entirety.

```sdparse
Tengo dos pe , perros en casa \n I have two d , dogs at home
reparandum(perros, pe)
```

```sdparse
¿ Y qué anim , qué más animales tenían ? \n And what anim , what more animals did they have ?
reparandum(animales, anim-4)
```

Word replacements or self-corrections during speech.

```sdparse
Pero de ternera no , con , de cerdo . \n But not veal , with , but pork .
reparandum(con, no)
```

```sdparse
Hay una fuente muy buena y él va , él iba a lavar allí . \n There is a very good fountain and he goes , he was going to wash there .
reparandum(iba, va)
```

Repetition of words or entire clauses.

```sdparse
Yo tenía , yo tenía una casa en la montaña . \n I had , I had a house in the mountains .
reparandum(tenía-5, tenía-2)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->

**Dedicated `dep/` pages (2)**: [`discourse:filler`](/languages/es/dep/discourse-filler), [`reparandum`](/languages/es/dep/reparandum)

## French (`fr`)

**Source: `dep/conj-reform.md`** ([open full French docs](/languages/fr/))

The relation `conj:reform` is used in spoken data, when the speaker reformulates an utterance.
The first element is a complete utterance (for incomplete utterances, the relation `reparandum` is used).
The second element is a reformulation of the first.

```sdparse
en fait j' habite dans une maison en banlieue , la banlieue parisienne \n Actually, I live in a house in the suburbs—the Paris suburbs
conj:reform(banlieue-9, banlieue-12)
```


<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:34 CET -->

**Source: `dep/discourse-filler.md`** ([open full French docs](/languages/fr/))

The `discourse:filler` subtype of the [`discourse`](https://universaldependencies.org/languages/fr/dep/discourse) relation is used in spoken data for speaker sounds acting as filled pauses to prolong planning time (they correspond to a pause rather than a real word).

```sdparse
alors, euh, c'est pas compliqué . \n then, um, it's not complicated 
discourse:filler(alors,euh)
```

```sdparse
je vais traverser, euh, le boulevard Gambetta . \n I'm going to cross, um, Gambetta Boulevard
discourse:filler(traverser,euh)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->

**Source: `dep/goeswith.md`** ([open full French docs](/languages/fr/))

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

**Source: `dep/reparandum.md`** ([open full French docs](/languages/fr/))

The `reparandum` relation is used to indicate disfluencies overridden in a speech repair.
The disfluency is the dependent of the repair.

Currently this construction is not annotated in the French treebank (but there are probably no attested uses).

```sdparse
Va à droi- à gauche . \n Go to the righ- to the left .
nmod(Va, gauche)
reparandum(gauche, droi-)
case(droi-, à-2)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->

**Dedicated `dep/` pages (4)**: [`conj:reform`](/languages/fr/dep/conj-reform), [`discourse:filler`](/languages/fr/dep/discourse-filler), [`goeswith`](/languages/fr/dep/goeswith), [`reparandum`](/languages/fr/dep/reparandum)

## Italian (`it`)

**Source: `dep/conj-reform.md`** ([open full Italian docs](/languages/it/))

The specialization is used in KIParla, a corpus of spoken Italian, for reformulations: the speaker repeats or rephrases an expression, usually to specify or correct it, and the second expression is attached to the first. No coordinating conjunction is involved and the two expressions refer to the same thing. Unlike [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), the first expression is not abandoned: it remains part of the utterance.

```conllu
****
text = le mando una mail oggi quindi oggi stesso e
1	le	le	PRON	_	_	2	iobj	_	_
2	mando	mandare	VERB	_	_	0	root	_	_
3	una	uno	DET	_	_	4	det	_	_
4	mail	mail	NOUN	_	_	2	obj	_	_
5	oggi	oggi	ADV	_	_	2	advmod	_	_
6	quindi	quindi	ADV	_	_	2	advmod	_	_
7	oggi	oggi	ADV	_	_	5	conj:reform	_	_
8	stesso	stesso	ADJ	_	_	7	amod	_	_
9	e	e	CCONJ	_	_	2	cc	_	_
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:34 CET -->

**Source: `dep/discourse-filler.md`** ([open full Italian docs](/languages/it/))

The specialization is used in KIParla, a corpus of spoken Italian, for fillers: filled pauses (*eh*, *ehm*) and function words (typically *e*) that fill a pause while the speaker plans the continuation and do not contribute to the syntax of the clause. The filler is attached to the word it precedes.

It differs from [`discourse`](https://universaldependencies.org/languages/it/dep/discourse), which covers discourse particles and markers with a pragmatic function (*allora*, *appunto*, *diciamo*), and from [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), which marks material that is repaired.

```conllu
****
text = eh sì
1	eh	eh	INTJ	_	_	2	discourse:filler	_	_
2	sì	sì	ADV	_	_	0	root	_	_
```

```conllu
****
text = e no questo è suo
1	e	e	CCONJ	_	_	2	discourse:filler	_	_
2	no	no	ADV	_	_	0	root	_	_
3	questo	questo	PRON	_	_	5	nsubj	_	_
4	è	essere	AUX	_	_	5	cop	_	_
5	suo	suo	DET	_	_	2	conj	_	_
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:42 CET -->

**Source: `dep/goeswith.md`** ([open full Italian docs](/languages/it/))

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

**Source: `dep/parataxis-restart.md`** ([open full Italian docs](/languages/it/))

The specialization is used in KIParla, a corpus of spoken Italian, when the speaker abandons a construction and restarts it. The head of the restarted material is attached to the head of the abandoned construction. The abandoned part is kept in the tree and the restart is not syntactically integrated into it. It differs from [`reparandum`](https://universaldependencies.org/u/dep/reparandum.html), which marks a single repaired word or phrase, and from [parataxis:parenth](parataxis-parenth), where the main clause continues after the inserted material.

```conllu
****
text = io ho da verb~ dovrei riuscire
1	io	io	PRON	_	_	2	nsubj	_	_
2	ho	avere	VERB	_	_	0	root	_	_
3	da	da	ADP	_	_	4	mark	_	_
4	verb~	verb~	X	_	_	2	xcomp	_	Interrupted=Yes
5	dovrei	dovere	AUX	_	_	6	aux	_	_
6	riuscire	riuscire	VERB	_	_	2	parataxis:restart	_	_
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:11 CET -->

**Dedicated `dep/` pages (4)**: [`conj:reform`](/languages/it/dep/conj-reform), [`discourse:filler`](/languages/it/dep/discourse-filler), [`goeswith`](/languages/it/dep/goeswith), [`parataxis:restart`](/languages/it/dep/parataxis-restart)

## Portuguese (`pt`)

**Source: `dep/goeswith.md`** ([open full Portuguese docs](/languages/pt/))

This relation links two parts of a word that are separated in text
that is not well edited.
The head is in some sense the “main” part, often the second part.

```sdparse
Computa dor é um aparelho .
goeswith(Computa, dor)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:48 CET -->

**Source: `dep/reparandum.md`** ([open full Portuguese docs](/languages/pt/))

We use `reparandum` to indicate disfluencies overridden in a speech
repair. The disfluency is the dependent of the repair.

```sdparse
Vá para a direi- para a esquerda .
nmod(Vá, esquerda)
reparandum(esquerda, direi-)
case(direi-, para-2)
det(direi-, a-3)
case(esquerda, para-5)
det(esquerda, a-6)
```

<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->

**Dedicated `dep/` pages (2)**: [`goeswith`](/languages/pt/dep/goeswith), [`reparandum`](/languages/pt/dep/reparandum)

## Ligurian (`lij`)

**Source: `feat/Style.md`** ([open full Ligurian docs](/languages/lij/))

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Expr">Expr</a></td>
  <td><a href="#Vrnc">Vrnc</a></td>
</tr>
</table>

`Style` marks expressive spellings and vernacular forms.

****
<a name="Expr">`Expr`</a>: expressive

`Style=Expr` marks unconventional spellings used to represent pronunciation for expressive effect. These include reductions associated with rapid, casual or slurred speech, such as the indefinite articles _’n_ (for _un_) and _’na_ (for _unna_) and the preposition _p’_ (for _pe_). The corresponding unmarked form is recorded in `CorrectForm` in the `MISC` column. These spellings are not marked `Typo=Yes`.

Ordinary elisions used across written registers do not receive `Style=Expr`. These include _d’_ (for _de_ or _da_), _ch’_ (for _che_), _quand’_ (for _quande_) and _dond’_ (for _donde_).

****
Examples

* _arriva <b>’n</b> mæ amigo_ “a friend of mine is coming” (`CorrectForm=un`)
* _te diggo <b>’na</b> cösa_ “let me tell you one thing” (`CorrectForm=unna`)

****
<a name="Vrnc">`Vrnc`</a>: vernacular

`Style=Vrnc` marks local or vernacular forms that differ from the reference koinè based on urban Genoese. The corresponding reference form is recorded in the project-specific `CommonForm` attribute in the `MISC` column, rather than in `CorrectForm`. Note that vernacular variation alone does not trigger `Typo=Yes`.

****
Examples

* _eiva_ “had” (`Style=Vrnc`, `CommonForm=aiva`)
* _lasciao_ “left” (`Style=Vrnc`, `CommonForm=lasciou`)
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:04 CET -->

**Dedicated `feat/` pages (1)**: [`Style`](/languages/lij/feat/Style)
