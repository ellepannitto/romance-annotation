<!-- Editable language-specific texts for `dep/aux:caus` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## French (`fr`)

*Shortdef: causative auxiliary* · [Open original page](/languages/fr/dep/aux-caus)

The `aux:caus` relation is used to link the infinitive verb (i.e. the governor) and the causative verb in a causative construction.
In French, only the lemma _faire_ is used as a causative auxiliary.
The syntactical subject of the sentence (i.e. the causer) receives a [`nsubj:caus`](https://universaldependencies.org/languages/fr/dep/nsubj-caus) link.
The initial agent of the action described by the sentence is demoted and will either be annotated with an [`iobj:agent`](https://universaldependencies.org/languages/fr/dep/iobj-agent), an [`obj:agent`](https://universaldependencies.org/languages/fr/dep/obj-agent) or an [`obl:agent`](https://universaldependencies.org/languages/fr/dep/obl-agent) relation.

```sdparse
Marie a fait asseoir Pierre . \n Marie made Pierre sit.
aux:caus(asseoir,fait)
nsubj:caus(asseoir,Marie)
obj:agent(asseoir-4,Pierre-5)
```

N.B.: For more details about the analysis of causatives see [this page](http://universaldependencies.org/fr/specific-syntax.html#causative).
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:38:21 CET -->
