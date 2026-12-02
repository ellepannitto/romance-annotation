<!-- Editable language-specific texts for `dep/nsubj:caus` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: causative nominal subject* · [Open original page](/languages/fr/dep/nsubj-caus)

The `nsubj:caus` relation links the infinitive verb (i.e. the head of the sentence) to the syntactical subject of the sentence (i.e. the causer) in a causative construction.
The infinitive verb governs the causative verb with an [`aux:caus`](https://universaldependencies.org/languages/fr/dep/aux-caus) relation.
The true agent of the action described by the sentence is annotated with an [`iobj:agent`](https://universaldependencies.org/languages/fr/dep/iobj-agent), an [`obj:agent`](https://universaldependencies.org/languages/fr/dep/obj-agent) or an [`obl:agent`](https://universaldependencies.org/languages/fr/dep/obl-agent) relation.

```sdparse
Ses filles lui ont fait acheter un chiot. \n His girls made him buy a puppy.
aux:caus(acheter,fait)
nsubj:caus(acheter,filles)
iobj:agent(acheter,lui)
```

N.B.: For more details about the analysis of causatives see [this page](http://universaldependencies.org/fr/specific-syntax.html#causative).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:57 CET -->
