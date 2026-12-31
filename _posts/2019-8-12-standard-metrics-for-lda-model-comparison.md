---
layout: post
title:  "Standard Metrics for LDA Model Comparison"
author: Pahulpreet Singh Kohli
categories: [ Topic Modeling, Latent Dirichlet Allocation, LDA, NLP, Natural Language Processing] 
image: assets/images/heroes/standard-metrics-for-lda-model-comparison.png
description: "Topic Modelling is used to extract topics from a collection of documents.The topics are fundamentally a cluster of similar words. This help in the understanding of hidden semantic structure between words of a large number of the extensive texts at an aggregate level. Perplexity and Coherence Score are used as metrics for assessing the quality of the learned topics."
comments: false
---
> **In short:** Use perplexity to see which LDA model predicts unseen documents better and coherence to see which model's topics read as related words. When the two disagree, read the top words yourself before trusting either number.

- Perplexity scores a model on held-out documents, and a higher likelihood means a better model.
- Coherence scores the learned topics by how often their top words co-occur, and it helps decide the number of topics.
- Coherence cannot tell high-frequency words from informative ones, so neither metric should be trusted alone.

Topic modelling extracts topics from a collection of documents. A topic is fundamentally a cluster of similar words, so the model exposes the hidden semantic structure between words across a large body of text at an aggregate level. Perplexity and Coherence Score are the metrics used to judge the quality of the learned topics. Suppose we have trained two LDA models on the same corpus, one with 10 topics and one with 20, and want to know which to keep.

## Perplexity: higher held-out likelihood means a better model

**Perplexity** is a statistical measure of how well a probability model predicts a sample.

1.  Split the corpus in two.
2.  Train on one part, and hold the other out as test documents the model has never seen.
3.  Evaluate the log likelihood of the unseen documents, **wd**:

	![image]({{ site.baseurl }}/assets/images/perplexity.png)

	where

	***Φ*** = topic matrix

	***wd*** = unseen document

	***α*** = alpha parameter (topic distribution of documents)

That is, the log-likelihood of the unseen documents **wd** given the topics **Φ**. If the 20-topic model assigns the held-out text a higher likelihood than the 10-topic model, it predicted those documents better. Therefore, higher likelihood implies a better model.

## Coherence: good topics have words that co-occur

**Coherence Score** looks at the learned topics themselves rather than at held-out documents. The intuition is that a topic is good if the words constituting it co-occur together. The score is used for deciding the required number of topics in the model.

For a topic t characterized by a set of top words WT, coherence is defined as:

![image]({{ site.baseurl }}/assets/images/coherence.png)

where

-   ***d(w1)*** = the number of documents that contain word **w1**
-   ***d(w1,w2)*** = the number of documents that contain words **w1 AND w2** (co-occur together)
-   ***ε*** = smoothing count set to 1 or 0.01.

So for each pair of top words in a topic, we compare how often the pair appears in the same document with how often one of them appears alone. Pairs that travel together push the score up.

## Coherence can be fooled by common words

Coherence cannot distinguish between high-frequency words and informative words. A word present in nearly every document co-occurs with everything, so it scores well without saying anything about the topic.

So use the two metrics together:

1.  Perplexity tells you which model predicts unseen text better.
2.  Coherence tells you which model's topics read as related words.

When they disagree, check a few topics' top words by hand before trusting either number.

## References

1.  [http://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf](http://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf)
    
2.  [https://logic.pdmi.ras.ru/~sergey/slides/N14_PhMLtalk.pdf](https://logic.pdmi.ras.ru/~sergey/slides/N14_PhMLtalk.pdf)
    
3.  [http://qpleple.com/perplexity-to-evaluate-topic-models/](http://qpleple.com/perplexity-to-evaluate-topic-models/)