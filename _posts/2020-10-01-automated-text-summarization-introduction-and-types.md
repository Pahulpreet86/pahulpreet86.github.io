---
layout: post
title:  "Automated Text Summarization : Introduction & Types"
author: Pahulpreet Singh Kohli
categories: [Automated Text Summarization, Extractive Summarization, Abstractive Summarization, NLU, Natural Language Understanding] 
image: assets/images/heroes/automated-text-summarization-introduction-and-types.png
description: "Text Summarization is the process of reducing the original text 's size while retaining key information elements and the context."
comments: false
---


> **In short:** A summarizer either extracts sentences from the source or writes new ones. Extractive summaries are easy to build and trace back to the source but read as disjointed; abstractive summaries read more like a human wrote them but depend on language and domain and are hard to trace.

- Summarization faces two challenges: a high reduction rate needs background knowledge, and we cannot be sure nothing important was missed.
- Approaches split into knowledge-poor and knowledge-rich, and ROUGE scores either kind against a human-written summary.
- Extractive summarization copies the top-scoring sentences, so it is language-independent and traceable but often incoherent.
- Abstractive summarization rewrites the text, so it is closer to a human abstract but tied to language and domain.

## Summarization has two built-in challenges

**Automated text summarization** is the automated process of reducing the size of the original text while retaining its key information elements and context.

Suppose we hand a summarizer a five-paragraph article about a new rail line and ask for two sentences back. Two challenges show up at once:

- Without a reasonable amount of background knowledge, the summarizer cannot achieve a high reduction rate.
- Once the two sentences come back, we cannot be sure it has not missed important information from the source.

## Approaches split by how much knowledge they need, and ROUGE scores both

Approaches to the problem fall into two broad groups.

{% include diagram.html name="summarization-types" caption="Figure 1. Extractive methods copy source sentences; abstractive methods write new ones and need a knowledge base." %}


1. **Knowledge-poor** approaches depend on solutions that are independent of language and domain.

2. **Knowledge-rich** approaches rely significantly on a knowledge base, rules and laws that must be obtained and preserved, and that are specific to a particular language and domain.

To evaluate a summarizer, we calculate a set of metrics called **ROUGE (Recall Oriented Understudy of Gisting Evaluation)**, a score based on the similarity in the sequences of words between a human-written summary and the machine-generated summary. For our article, a person writes two sentences and we compare word sequences with the machine's two.

## Types of automated text summarization

### Extractive summarization (knowledge-poor) is traceable but often incoherent

An extractive summarizer draws sentences directly from the text based on a scoring feature. For our article it scores every sentence and returns the top two, word for word.

Advantages:

- Independent of language and domain.
- Easier to implement.
- The most important information is usually included in the summary.
- Because the sentences are the same as the source, you can easily backtrack each one to the article and understand its meaning in depth using the source itself.

Disadvantage:

- The summary is synthetic and incoherent. Two sentences from different paragraphs do not have to connect.

### Abstractive summarization (knowledge-rich) reads like a human abstract but is harder to trust

An abstractive summarizer generates the summary by interpreting the text with advanced NLU (Natural Language Understanding) techniques. It rephrases sentences and incorporates information from the full text to create a summary that resembles a human-written abstract. For our article it might fold the opening date and the route into one new sentence.

Advantage:

- The summary is closer to a human-created one.

Disadvantages:

- Heavily dependent on language and domain.
- The summary may not include exactly the same sentences, so it is difficult to backtrack to the source sentences.
- The most important information might get missed.
- The number of sentences in the summary depends on the dataset the summarizer was trained on, so asking for exactly two may not hold.

## Which type to choose

- If every statement must be traceable to the source, choose extractive.
- If readers need fluent prose and you have data for the language and domain, abstractive gets closer to what a person would write.

### References

-   [https://www.researchgate.net/publication/2955348_The_Challenges_of_Automatic_Summarization](https://www.researchgate.net/publication/2955348_The_Challenges_of_Automatic_Summarization)

-   [https://medium.com/luisfredgs/automatic-text-summarization-with-machine-learning-an-overview-68ded5717a25](https://medium.com/luisfredgs/automatic-text-summarization-with-machine-learning-an-overview-68ded5717a25)

-   [http://www.ijcse.com/docs/INDJCSE17-08-04-021.pdf](http://www.ijcse.com/docs/INDJCSE17-08-04-021.pdf)
