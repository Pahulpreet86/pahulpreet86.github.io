---
layout: post
title:  "Topic Modelling - Latent Dirichlet Allocation"
author: Pahulpreet Singh Kohli
categories: [ Topic Modeling, Latent Dirichlet Allocation, LDA, NLP, Natural Language Processing] 
image: assets/images/heroes/topic-modelling-latent-dirichlet-allocation.png
description: "Topic Modelling is used to extract topics from a collection of documents.The topics are fundamentally a cluster of similar words. This help in the understanding of hidden semantic structure between words of a large number of the extensive texts at an aggregate level."
comments: false
redirect_from:
  - /nlp-basic-text-processing/
  - /term-frequency-inverse-document-frequency/
  - /text-analysis/
---

> **In short:** Latent Dirichlet Allocation (LDA) finds topics by starting from random word-to-topic assignments and reassigning each word until the assignments are stable. There is no ground truth, so you choose the number of topics by comparing coherence across runs.

- Topic modelling extracts topics, which are clusters of similar words, and LDA does it with a probabilistic model built on two assumptions.
- LDA improves a random assignment by repeatedly moving each word to the topic that scores highest for its document and its use across the collection.
- Before training you set the number of topics, two hyperparameters and the number of iterations, and you can prune the vocabulary.
- Without ground truth, you compare models with relative metrics: perplexity and coherence.

## LDA treats topics as hidden clusters of words

Suppose we have a collection of documents and one of them reads "the bank raised interest rates". Topic modelling is used to extract topics from a collection like this. A topic is a cluster of similar words, and finding these clusters helps us understand the hidden semantic structure between the words of a large number of extensive texts at an aggregate level.

Latent Dirichlet Allocation (LDA) is a probabilistic modelling technique for doing this. The topics emerge during the statistical modelling, which is why they are called latent. LDA tries to map N documents onto a fixed number k of topics so that the words in each document are explainable by the topics assigned to it. Each topic carries a set of specific words with weights, and those weights describe the probability of a document belonging to that topic.

Two assumptions make this work:

- Documents exhibit multiple topics, so our short document can be partly about one topic and partly about another.
- A topic is a distribution over a fixed vocabulary, so "bank" can carry a high weight in one topic and a low weight in another.

## Repeated reassignment turns a random guess into stable topics

Learning starts with a random guess and improves it word by word:

1. Move through the N documents and randomly assign each word to one of the k topics. For our document, suppose k is 2 and the random draw puts "bank" and "interest" on topic 1 and "raised" and "rates" on topic 2. Across all N documents this already gives a topic distribution per document and a vocabulary distribution per topic, but because the assignments were random, both are erroneous.
2. For each document D, each word w in D and each topic t in D, calculate two proportions:
   - p(topic t \| document D), the proportion of words in D currently assigned to t. In our document, with two of its four words on each topic, this is 1/2 for both topics (illustrative counts).
   - p(word w \| topic t), the proportion of all assignments to t, across every document, that come from the word w. If "rates" is currently assigned to topic 1 in many other documents and to topic 2 in few, p("rates" \| topic 1) is the larger.
3. Reassign w to the topic with the highest score for p(topic t \| document D) * p(word w \| topic t). For "rates" the first factor ties, so the second decides and "rates" moves to topic 1. That raises p(topic 1 \| D) to 3/4, which tilts the decision for the next word.
4. Repeat. After a large number of iterations the modelling reaches a steady state where the assignment of words to topics is fairly stable.

## You fix the settings and the vocabulary before training

Four settings shape the run:

- The number of topics k is the number of topics the model is given to assign words to.
- Alpha controls the mixture of topics for any given document. A higher alpha gives documents more of a mixture of topics, a lower alpha gives them less.
- Beta controls the distribution of words per topic. A higher beta gives topics more words, a lower beta gives them fewer.
- The number of iterations is how long the assignments run before you accept them as stable.

The vocabulary fed to the model can also be pruned so that topics are modelled over selected words only:

- With bag of words (BOW), prune by the frequency of words across documents.
- With TF-IDF, prune by the TF-IDF score of words.

## Perplexity and coherence stand in for ground truth

The model runs unsupervised, so there is no ground truth and no cross-validation. We use relative metrics to compare models instead:

- **Perplexity** holds out a subset of documents and checks their likelihood under the resulting model, per word: (exp(-1. * log-likelihood per word)). The lower the perplexity, the better the model.
- **Coherence score** assesses the quality of the learned topics. For one topic, the words 𝑖,𝑗 being scored in ∑𝑖<𝑗Score(𝑤𝑖,𝑤𝑗) are those with the highest probability of occurring for that topic. The higher the score, the better the topic quality, and it is used to decide the number of topics the model needs.

When you choose k, train at several values and compare coherence. The value where it peaks is the one whose top words most belong together.

### References

1.  [https://en.wikipedia.org/wiki/Topic_model](https://en.wikipedia.org/wiki/Topic_model)
    
2.  [https://towardsdatascience.com/light-on-math-machine-learning-intuitive-guide-to-latent-dirichlet-allocation-437c81220158](https://towardsdatascience.com/light-on-math-machine-learning-intuitive-guide-to-latent-dirichlet-allocation-437c81220158)
    
3.  [https://towardsdatascience.com/topic-modeling-and-latent-dirichlet-allocation-in-python-9bf156893c24](https://towardsdatascience.com/topic-modeling-and-latent-dirichlet-allocation-in-python-9bf156893c24)
    
4.  [https://medium.com/@lettier/how-does-lda-work-ill-explain-using-emoji-108abf40fa7d](https://medium.com/@lettier/how-does-lda-work-ill-explain-using-emoji-108abf40fa7d)
    
5.  [http://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf](http://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf)
    
6.  [https://blog.echen.me/2011/08/22/introduction-to-latent-dirichlet-allocation/](https://blog.echen.me/2011/08/22/introduction-to-latent-dirichlet-allocation/)
    
7.  [https://logic.pdmi.ras.ru/~sergey/slides/N14_PhMLtalk.pdf](https://logic.pdmi.ras.ru/~sergey/slides/N14_PhMLtalk.pdf)
    
8.  [https://www.analyticsindiamag.com/beginners-guide-to-latent-dirichlet-allocation/](https://www.analyticsindiamag.com/beginners-guide-to-latent-dirichlet-allocation/)
    
9.  [https://www.cl.cam.ac.uk/teaching/1213/L101/clark_lectures/lect7.pdf](https://www.cl.cam.ac.uk/teaching/1213/L101/clark_lectures/lect7.pdf)
    
10.  [https://www.machinelearningplus.com/nlp/topic-modeling-gensim-python/](https://www.machinelearningplus.com/nlp/topic-modeling-gensim-python/)
    
11.  [http://qpleple.com/perplexity-to-evaluate-topic-models/](http://qpleple.com/perplexity-to-evaluate-topic-models/)

