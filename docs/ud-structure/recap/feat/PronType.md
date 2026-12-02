# `PronType` — Morphological Feature Comparison

[← Back to Features Recap](/ud-structure/recap/feat) · [UD Structure Index](/ud-structure/) · [UD General ↗](https://universaldependencies.org/u/feat/PronType.html)

## UD General Definition

**`PronType`** — *pronominal type* ([UD General ↗](https://universaldependencies.org/u/feat/PronType.html))

**Universal values:** `Art`, `Dem`, `Emp`, `Exc`, `Ind`, `Int`, `Neg`, `Prs`, `Rcp`, `Rel`, `Tot`

> This feature typically applies to
> [pronouns](https://universaldependencies.org/u/pos/PRON.html),
> pronominal adjectives ([determiners](https://universaldependencies.org/u/pos/DET.html)),
> pronominal [numerals](https://universaldependencies.org/u/pos/NUM.html) (quantifiers) and
> pronominal [adverbs](https://universaldependencies.org/u/pos/ADV.html).

<div class="grew-link-box"><div class="grew-box-title">Grew Query Results on 51 Curated Treebanks (UD v2.19)</div>See empirical corpus counts and matched sentences across Romance (<a href="#/grew-results/">all 18 suites</a>):<ul><li><a href="#/grew-results/q06-negation-polarity">06. Negation (Polarity=Neg, PronType=Neg, advmod:neg, French ne)</a></li></ul></div>

**Documented in 3/14 curated varieties**: [`es`](/languages/es/feat/PronType), [`fr`](/languages/fr/feat/PronType), [`it`](/languages/it/feat/PronType)

No dedicated `feat/PronType.md` page in: `ca`, `gl`, `pt`, `ro`, `lij`, `oc`, `sc`, `scn`, `fro`, `frm`, `pro`

## Short Definitions & Scope Across Languages

| Language | Code | Tier | `shortdef` | Words | Tree Examples | Original Page |
|---|---|---|---|---:|---:|---|
| **Spanish** | `es` | Tier 1 | pronominal type | 607 | 0 | [`es/feat/PronType`](/languages/es/feat/PronType) |
| **French** | `fr` | Tier 1 | pronominal type | 274 | 0 | [`fr/feat/PronType`](/languages/fr/feat/PronType) |
| **Italian** | `it` | Tier 1 | pronominal type | 910 | 3 | [`it/feat/PronType`](/languages/it/feat/PronType) |

## Language-Specific Documentation Compared

Editable source on GitHub: [`docs/ud-structure/recap/feat/texts/PronType.md`](https://github.com/ellepannitto/romance-annotation/blob/main/docs/ud-structure/recap/feat/texts/PronType.md) — add inline notes as `@NoteYourName: ...`, then run `python3 scripts/build_specific_recap.py`.

<details class="ud-texts-box" open>
<summary>Compare full documentation texts (3 languages)</summary>

<details open>
<summary><strong>Spanish (<code>es</code>)</strong> — 585 words</summary>

*Shortdef: pronominal type* · [Open original page](/languages/es/feat/PronType)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Prs">Prs</a></td>
  <td><a href="#Art">Art</a></td>
  <td><a href="#Int">Int</a></td>
  <td><a href="#Exc">Exc</a></td>
  <td><a href="#Rel">Rel</a></td>
  <td><a href="#Dem">Dem</a></td>
  <td><a href="#Tot">Tot</a></td>
  <td><a href="#Ind">Ind</a></td>
</tr>
</table>

PronType (pronominal type) is a lexical feature of [pronouns](PRON)  and some [determiners](DET) that indicates their grammatical function. This feature helps to classify pronouns and determiners into specific categories based on how they are used in the sentence.


**<a name="Prs">`Prs`</a>: personal pronoun or determiner**

This feature includes both nominal personal, possessive, and reflexive pronouns or determiners.

**Examples**

* _Yo lo veo._ "I see it."
* _El chocolate no es tuyo. Es mío._ "The chocolate isn’t yours. It’s mine."


**<a name="Art">`Art`</a>: article**

This includes definite articles _(el, la, los, las)_ and indefinite articles _(un, una, unos, unas)._

**Examples**

* _El libro está en la mesa._ "The book is on the table." – Definite article
* _Una manzana es deliciosa._ "An apple is delicious." – Indefinite article


**<a name="Int">`Int`</a>: interrogative pronoun or determiner**

Interrogative pronouns or determiners are used to introduce questions. They are typically used to ask about the identity or nature of a person, thing, or concept.

**Examples**

* _¿Quién eres?_ "Who are you?"
* _¿Cuál es tu libro favorito?_ "What is your favorite book?"


**<a name="Exc">`Exc`</a>: exclamative pronoun or determiner**

Exclamative pronouns or determiners are used to express surprise, shock, or strong emotion. In Spanish, interrogative pronouns are usually use as exclamative.

**Examples**

* _¡Qué día tan bonito!_ "What a beautiful day!"


**<a name="Rel">`Rel`</a>: relative pronoun or determiner**

Relative pronouns or determiners are used to link two clauses together, creating a relationship between the clause that the pronoun or determiner is in and a preceding clause or noun. They provide more information about the subject or object they're referring to.

**Examples:**

* _La mujer <b>que</b> viste es mi madre._ "The woman whom you saw is my mother."
* _El libro <b>cuyo</b> autor conociste ganó un premio._ "The book whose author you met won an award."


**<a name="Dem">`Dem`</a>: demonstrative pronoun or determiner**

Demonstrative pronouns or determiners are used to indicate and distinguish entities based on their distance from the speaker or listener. In Spanish, they can refer to something close ("este", "esta"), something further away ("ese", "esa"), or something far away ("aquel", "aquella").

**Examples**

* _Este libro es interesante._ "This book is interesting."
* _Aquellos perros son de mi hermana._ "Those dogs over there are my sister's."


**<a name="Tot">`Tot`</a>: total (collective) pronoun or determiner**

Total (collective) pronouns or determiners are used to refer to all members of a group. In Spanish, words like "todo", "todos", "toda", "todas", "cada "can be used for this purpose.

**Examples:**

* _Todos los estudiantes deben estudiar._ "All students should study."
* _Cada día aprendo algo nuevo._ "Every day I learn something new."


**<a name="Neg">`Neg`</a>: negative pronoun, determiner or adverb**

Negative pronouns, determiners, or adverbs are used to indicate the non-existence, absence, or negation of something. Words like "nadie", "nada", "ninguno", "ninguna" are used in Spanish.

**Examples:**

* _Nadie vino a la fiesta._ "Nobody came to the party."
* _No tengo ninguna duda._ "I don't have any doubt."


**<a name="Ind">`Ind`</a>: indefinite pronoun, determiner, numeral or adverb**

Indefinite pronouns, determiners, numerals, or adverbs are used to refer to non-specific entities or quantities. They are often used in Spanish with words like "uno", "unas", "otra", "algo", "alguna", "muchos", "pocos", etc.

**Examples:**

* _Algo me dice que va a llover._ "Something tells me it's going to rain."
* _Muchos estudiantes prefieren estudiar en la biblioteca._ "Many students prefer to study in the library."

</details>

<details open>
<summary><strong>French (<code>fr</code>)</strong> — 254 words</summary>

*Shortdef: pronominal type* · [Open original page](/languages/fr/feat/PronType)

The three corpora **UD_French-ParTUT**, **UD_French-Sequoia** and **UD_French-GSD** use the feature `PronType`:
 * on pronouns with values:
   * `Prs` (_il_, _elle_, _se_)
   * `Rel` (_qui_, _dont_, _où_)
   * `Dem` (_ceux_)
   * `Neg` (_personne_)
   * `Ind` (_quiconque_)
   * `Int` (_que_)
 * on determiners with values:
   * `Art` (_le_, _un_)
   * `Prs` (_mon_, _leur_)
   * `Dem` (_ce_)
   * `Exc` (_quel_)
   * `Neg` (_aucun_)

**<a name="Prs">`Prs`</a>: personal or possessive personal pronoun or determiner**

See also the [`Poss`](https://universaldependencies.org/u/feat/Poss.html) feature that distinguishes normal personal
pronouns from possessives. Note that `Prs` also includes reflexive
personal/possessive pronouns.

**Examples**

* _il, elle, se_
* _mon, leur_

**<a name="Art">`Art`</a>: article**

Article is a special case of determiner that bears the feature of
[definiteness](Definite) (in other languages, the feature may be
marked directly on nouns).

**Examples**

* _le, un_

**<a name="Int">`Int`</a>: interrogative pronoun, determiner, numeral or adverb**

Note that possessive interrogative determiners (_whose_) can be
distinguished by the [`Poss`](https://universaldependencies.org/u/feat/Poss.html) feature.

**Examples:**

* _que_

**<a name="Exc">`Exc`</a>: Exclamative determiners**

**Examples:**

* _quel_ in _Quel dommage !_ [What a pity!]

**<a name="Rel">`Rel`</a>: relative pronoun, determiner, numeral or adverb**

**Examples:**

* _qui, dont, où_

**<a name="Dem">`Dem`</a>: demonstrative pronoun, determiner, numeral or adverb**

**Examples**

* _ce, ceux_

**<a name="Neg">`Neg`</a>: negative pronoun, determiner or adverb**

Negative pronominal words are distinguished from negating [particles](u-pos/PART)
and from words that inflect for polarity (verbs, adjectives etc.) Those words
do not use `PronType=Neg`, they use `Polarity=Neg` instead. See the
[`Polarity`](https://universaldependencies.org/languages/fr/feat/Polarity) feature for further details.

**Examples:**

* _aucun_

**<a name="Ind">`Ind`</a>: indefinite pronoun, determiner, numeral or adverb**

**Examples**

* _quiconque_

</details>

<details open>
<summary><strong>Italian (<code>it</code>)</strong> — 877 words</summary>

*Shortdef: pronominal type* · [Open original page](/languages/it/feat/PronType)

<table class="typeindex" border="1">
<tr>
  <td style="background-color:cornflowerblue;color:white"><strong>Values:</strong> </td>
  <td><a href="#Prs">Prs</a></td>
  <td><a href="#Art">Art</a></td>
  <td><a href="#Int">Int</a></td>
  <td><a href="#Rel">Rel</a></td>
  <td><a href="#Dem">Dem</a></td>
  <td><a href="#Tot">Tot</a></td>
  <td><a href="#Neg">Neg</a></td>
  <td><a href="#Ind">Ind</a></td>
  <td><a href="#Exc">Exc</a></td>
  <td><a href="#Ord">Ord</a></td>
</tr>
</table>

This feature typically applies to [pronouns](u-pos/PRON),
[determiners](u-pos/DET), pronominal [numerals](u-pos/NUM)
(quantifiers) and pronominal [adverbs](u-pos/ADV).

**<a name="Prs">`Prs`</a>: personal or possessive personal pronoun or determiner**

See also the [`Poss`](https://universaldependencies.org/languages/it/feat/Poss) feature that distinguishes normal personal
pronouns from possessives and the [`Clitic`](https://universaldependencies.org/languages/it/feat/Clitic) feature that tells
whether the pronoun is a clitic. Note that `Prs` also includes reflexive
personal/possessive pronouns (see the [`Reflex`](https://universaldependencies.org/languages/it/feat/Reflex) feature).

**Examples**

* Personal pronouns: _Uno di <b>loro</b>_ "One among them", _Per <b>lui</b> è utile_ "For him it's useful"
* Possessive pronouns (`Poss=Yes`): _La <b>sua</b> è migliore_ "Hers is better", _I <b>suoi</b> sono felici_ "Her/his [parents] are happy"
* Possessive determiners/adjectives (`Poss=Yes`): _La <b>sua</b> scuola è migliore_ "Her/his school is better", _I <b>loro</b> amici_ "Their friends".
* Clitic pronouns (`Clitic=Yes`): _<b>Si</b> è trasformato_ "Has transformed itself" (reflexive), _<b>Ti</b> ho dato_ "I have given you" (indirect object), _Ora <b>si</b> cerca il colpevole_ "Now one/somebody searches for the culprit" (impersonal form), _<b>Lo</b> vediamo spesso_ "We often see him/it"

**<a name="Art">`Art`</a>: article**

Article is a special case of determiner that bears the feature of
[definiteness](Definite).

**Examples**

* Definite articles (`Definite=Def`): _<b>La</b> luna_ "The moon", _<b>I</b> regali di Natale_ "Christmas presents"
* Indefinite articles (`Definite=Ind`): _<b>Un</b> amico_ "A friend", _<b>Una</b> sorpresa_ "A surprise"

**<a name="Int">`Int`</a>: interrogative pronoun, determiner, numeral or adverb**

Note that possessive interrogative determiners (_whose_) can be
distinguished by the [`Poss`](https://universaldependencies.org/languages/it/feat/Poss) feature.

**Examples:**

* Interrogative pronouns: _<b>Chi</b> è il presidente?_ "Who is the president?"
* Interrogative determiners: _<b>Che</b> cosa faremo adesso?_ "What shall we do now?", _<b>Quale</b> libro hai letto?_ "Which book did you read?"

Note: for the time being we do not use the feature `ProntType=Int` interrogative pronouns such as _dove_ "where" and _quando_ "when" in sentences like _<b>Dov'</b> è Siena?_ "Where is Siena?".

**<a name="Rel">`Rel`</a>: relative pronoun, determiner, numeral or adverb**

**Examples:**

* Relative pronouns: _La strada <b>che</b> porta al mare_ "The road which leads to the sea", _Il libro <b>che</b> ho letto_ "The book that I read".
* Relative determiners: _Un autore sul <b>cui</b> futuro puoi scommettere_ "An author on whose future you can bet".


**<a name="Dem">`Dem`</a>: demonstrative pronoun, determiner, numeral or adverb**

These are often parallel to interrogatives.

**Examples**

* Demonstrative pronouns: _Per <b>questo</b> sono ambiziosi_ "For this [reason] they are ambitious".
* Demonstrative determiners: _Parte di <b>questo</b> denaro_ "Part of this money".

Note: Demonstrative adverbs such as _qui_ "here" and _là_ "there", _ora_ "now" e _allora_ "then" are not marked with `PronType=Dem`.

**<a name="Tot">`Tot`</a>: total (collective) pronoun, determiner or adverb**

`PronType=Tot` is used for universal quantifiers, mainly _tutto_ (_tutti, tutta, tutte_) "all" and also _entrambi_ and _ambedue_ "both". In practice it is a determiner (`DET`) that precedes the definite article or demonstrative, and it is attached as `det:predet`.

**Examples**

* _<b>Tutti</b> i retroscena_ "All the backstories", _in <b>tutti</b> questi tentativi_ "in all these attempts", _<b>Entrambe</b> le categorie_ "Both categories"

```conllu
**sent_id = isst_tanl-3590**
**text = Ecco tutti i retroscena.**
1	Ecco	ecco	ADV	B	_	4	advmod	4:advmod	_
2	tutti	tutto	DET	T	Gender=Masc|Number=Plur|PronType=Tot	4	det:predet	4:det:predet	_
3	i	il	DET	RD	Definite=Def|Gender=Masc|Number=Plur|PronType=Art	4	det	4:det	_
4	retroscena	retroscena	NOUN	S	Gender=Masc|Number=Plur	0	root	0:root	SpaceAfter=No
5	.	.	PUNCT	FS	_	4	punct	4:punct	_
```

```conllu
**sent_id = 5_WIKIBalzac-11**
**text = fallì in tutti questi tentativi.**
1	fallì	fallire	VERB	V	Mood=Ind|Number=Sing|Person=3|Tense=Past|VerbForm=Fin	0	root	0:root	_
2	in	in	ADP	E	_	5	case	5:case	_
3	tutti	tutto	DET	T	Gender=Masc|Number=Plur|PronType=Tot	5	det:predet	5:det:predet	_
4	questi	questo	DET	DD	Gender=Masc|Number=Plur|PronType=Dem	5	det	5:det	_
5	tentativi	tentativo	NOUN	S	Gender=Masc|Number=Plur	1	obl	1:obl:in	SpaceAfter=No
6	.	.	PUNCT	FS	_	1	punct	1:punct	_
```

```conllu
**sent_id = tut-11**
**text = Entrambe le categorie di limiti presentano dei requisiti comuni:**
1	Entrambe	entrambi	DET	T	Gender=Fem|Number=Plur|PronType=Tot	3	det:predet	3:det:predet	_
2	le	il	DET	RD	Definite=Def|Gender=Fem|Number=Plur|PronType=Art	3	det	3:det	_
3	categorie	categoria	NOUN	S	Gender=Fem|Number=Plur	6	nsubj	6:nsubj	_
4	di	di	ADP	E	_	5	case	5:case	_
5	limiti	limite	NOUN	S	Gender=Masc|Number=Plur	3	nmod	3:nmod:di	_
6	presentano	presentare	VERB	V	Mood=Ind|Number=Plur|Person=3|Tense=Pres|VerbForm=Fin	0	root	0:root	_
7	dei	dei	DET	RI	Definite=Ind|Gender=Masc|Number=Plur|PronType=Art	8	det	8:det	_
8	requisiti	requisito	NOUN	S	Gender=Masc|Number=Plur	6	obj	6:obj	_
9	comuni	comune	ADJ	A	Number=Plur	8	amod	8:amod	SpaceAfter=No
10	:	:	PUNCT	FC	_	6	punct	6:punct	_
```

**<a name="Neg">`Neg`</a>: negative pronoun, determiner or adverb**

**Examples:**

We distinguish only negative adverbs such as: _non_, _nemmeno_, _neppure_.

**<a name="Ind">`Ind`</a>: indefinite pronoun, determiner, numeral or adverb**

**Examples**

* Indefinite pronouns: _uno_ "one", _tutti_ "everybody", _ognuno_ "each one", _chiunque_ "anybody", _qualcosa_ "something", _qualcuno_ "somebody"
* indefinite determiners: _tutti_ "all", _qualche_ "some", _ogni_ "each", _alcuni_ "some", _diversi_ "several"

**<a name="Exc">`Exc`</a>: exclamative determiners.**

**Examples**

* _che_ disastro "what a disaster", _che_ catastrofe "what a catastrophe"

**<a name="Ord">`Ord`</a>: ordinal pronouns. This value is language specific.**

It is used to mark ordinal pronouns. Part of speech is PRON/NO. When ordinals are used as noun modifiers they are marked as [ADJ].

**Examples**

* Il _primo_ sostiene che ...  "the first asserts that ...
* Un _quarto_ d'ora "a quarter of an hour"
* Valentina è _quinta_ "Valentina is fifth"

</details>

</details>
