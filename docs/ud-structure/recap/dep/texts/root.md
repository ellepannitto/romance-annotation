<!-- Editable language-specific texts for `dep/root` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Spanish (`es`)

*Shortdef: root* · [Open original page](/languages/es/dep/root)

The root grammatical relation points to the root of the sentence. A fake node "ROOT" is used as the governor. The ROOT node is indexed with "0", since the indexation of real words in the sentence starts at 1.

```sdparse
ROOT Me gusta el cine . \n I like the cinema .
root(ROOT, gusta)
```

```sdparse
ROOT María es simpática . \n María is friendly .
root(ROOT, es)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->

## French (`fr`)

*Shortdef: root* · [Open original page](/languages/fr/dep/root)

The `root` grammatical relation points to the root of the sentence.
A fake node `ROOT` is used as the governor.
The `ROOT` node is indexed with 0, since the indexing of real words in the sentence starts at 1.
There should only be one node with the `root` dependency relation in every tree.

```sdparse
ROOT J' aime les frites . \n I love French fries .
root(ROOT, aime)
```

```sdparse
ROOT Il est grand . \n He is tall .
root(ROOT, grand)
```

Some examples from **UD_French-Spoken**:

```sdparse
ROOT ils ont discuté \n they chatted
root(ROOT,discuté)
```

```sdparse
ROOT tu prends la grande rue \n you take the big street
root(ROOT,prends)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->

## Italian (`it`)

*Shortdef: root* · [Open original page](/languages/it/dep/root)

The root grammatical relation points to the root of the sentence, so there's only one root for each sentence. In Italian the root is usually a verbal predicate, unless we are analysing a nominal phrase, where the root is a noun. 

```sdparse
ROOT Alcune chiamate partirono/VERB da il Quirinale .
root(ROOT, partirono)
```
```sdparse
ROOT Questa ricchezza è tutta apparenza/NOUN .
root(ROOT, apparenza)
cop(apparenza, è)
```
```sdparse
ROOT Ecco l' arringa/NOUN di Tiziana Maiolo .
root(ROOT, arringa)
```

If the main predicate is not present due to ellipsis and there are multiple orphaned dependents, the leftmost dependent should be promoted to the head (<code>root</code>) position and the other orphans should be attached to it.

```sdparse
ROOT Sorpresa/NOUN in la sorpresa .
root(ROOT, Sorpresa)
nmod(Sorpresa, sorpresa)
punct(Sorpresa, .)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->

## Portuguese (`pt`)

*Shortdef: root* · [Open original page](/languages/pt/dep/root)

The `root` grammatical relation points to the root of the sentence. A
fake node `ROOT` is used as the governor. The `ROOT` node is indexed
with 0, since the indexing of real words in the sentence starts at 1.
This relation is universal.

```sdparse
Eu quero viver !
root(ROOT, quero)
```

There should be just one node with the `root` dependency relation in every
tree. If the main predicate is not present (due to ellipsis) and there are
multiple orphaned dependents, the leftmost dependent should be promoted to
the head (root) position and the other orphans should be attached to it.

```sdparse
ROOT PT no governo .
root(ROOT, PT)
case(governo, em)
nmod(PT, governo)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->

## Romanian (`ro`)

*Shortdef: root* · [Open original page](/languages/ro/dep/root)

The `root` grammatical relation points to the root of the sentence. A fake node "ROOT" is used as the governor. The ROOT node is indexed with "0", since the indexation of real words in the sentence starts at 1.

```sdparse
ROOT Copilul aleargă . \n ROOT Child-the runs .
root(ROOT, aleargă)
```

```sdparse
ROOT Vin imediat . \n ROOT Come-I immediately .
root(ROOT, Vin)
```

```sdparse
ROOT Fata este frumoasă . \n ROOT Girl-the is beautiful .
root(ROOT, frumoasă)
```

```sdparse
ROOT Este bine să mănânci de dimineață . \n ROOT Is well SA eat in morning.
root(ROOT, bine)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:13 CET -->
