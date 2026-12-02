<!-- Editable language-specific texts for `dep/reparandum` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: overridden disfluency* · [Open original page](/languages/es/dep/reparandum)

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

## French (`fr`)

*Shortdef: overridden disfluency* · [Open original page](/languages/fr/dep/reparandum)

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

## Portuguese (`pt`)

*Shortdef: overridden disfluency* · [Open original page](/languages/pt/dep/reparandum)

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
