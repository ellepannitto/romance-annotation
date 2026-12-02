<!-- Editable language-specific texts for `dep/vocative:mention` -->
<!-- Add inline team notes on their own line using: @NoteYourName: comment -->

## Italian (`it`)

*Shortdef: Twitter mentions* · [Open original page](/languages/it/dep/vocative-mention)

The specialization of `vocative`, `vocative:mention` is used in PoSTWITA for Twitter @-mentions and it links the addressee (i.e. the used called out by means of the @-mention) to its host sentence;

```sdparse
@user mi sono davvero divertito 
vocative:mention(divertito, @user)
```

However, just like hashtags, whenever they are syntactically integrated into the sentence, they are annotated according to their actual syntactic role.


```sdparse
arriva @user
nsubj(arriva, @user)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:14 CET -->

## Romanian (`ro`)

*Shortdef: Twitter mentions* · [Open original page](/languages/ro/dep/vocative-mention)

The specialization of `vocative`, `vocative:mention` used for social media @-mentions and it links the addressee (i.e. the used called out by means of the @-mention) to its host sentence. This follows earlier examples for Italian and Irish social media treebanks.

```sdparse
@user Își bate dracu' nevasta 😂
vocative:mention(dracu', @user)
```

However, just like hashtags, whenever they are syntactically integrated into the sentence, they are annotated according to their actual syntactic role.

```sdparse
vorba lui @user
nmod(vorba, @user)
```
<!-- Interlanguage links updated Út 10. listopadu 2026, 22:39:14 CET -->
