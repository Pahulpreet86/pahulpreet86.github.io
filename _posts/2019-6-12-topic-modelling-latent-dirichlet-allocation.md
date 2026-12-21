---
layout: post
title:  "Topic Modelling - Latent Dirichlet Allocation"
author: Pahulpreet Singh Kohli
categories: [ Topic Modeling, Latent Dirichlet Allocation, LDA, NLP, Natural Language Processing] 
image: assets/images/topic-modelling.jpeg
description: "Topic Modelling is used to extract topics from a collection of documents.The topics are fundamentally a cluster of similar words. This help in the understanding of hidden semantic structure between words of a large number of the extensive texts at an aggregate level."
comments: false
redirect_from:
  - /nlp-basic-text-processing/
  - /term-frequency-inverse-document-frequency/
  - /text-analysis/
---

Suppose we have a collection of documents and one of them reads "the bank raised interest rates". Topic modelling is used to extract topics from a collection like this. A topic is fundamentally a cluster of similar words, and finding these clusters helps us understand the hidden semantic structure between the words of a large number of extensive texts at an aggregate level.

Latent Dirichlet Allocation (LDA) is a probabilistic modelling technique for doing this. The topics emerge during the statistical modelling, which is why they are called latent. LDA tries to map N documents onto a fixed number k of topics so that the words in each document are explainable by the topics assigned to it. Each topic carries a set of specific words with weights, and those weights describe the probability of a document belonging to that topic.

Two assumptions make this work. Documents exhibit multiple topics, so our short document can be partly about one topic and partly about another. And a topic is a distribution over a fixed vocabulary, so "bank" can carry a high weight in one topic and a low weight in another.

## How the assignments improve

Learning starts with a random guess. We move through the N documents and randomly assign each word to one of the k topics. For our document, suppose k is 2 and the random draw puts "bank" and "interest" on topic 1 and "raised" and "rates" on topic 2. Across all N documents this already gives us a topic distribution per document and a vocabulary distribution per topic. Because the assignments were random, both are erroneous.

To improve them, the process moves through each document D, each word w in D and each topic t in D, and calculates two proportions. The first is p(topic t \| document D), the proportion of words in D currently assigned to t. In our document, with two of its four words on each topic, this is 1/2 for both topics (illustrative counts). The second is p(word w \| topic t), the proportion of all assignments to t, across every document, that come from the word w. If "rates" is currently assigned to topic 1 in many other documents and to topic 2 in few, p("rates" \| topic 1) is the larger.

Then w is reassigned: we choose the topic with the highest score for p(topic t \| document D) * p(word w \| topic t). For "rates" the first factor ties, so the second decides and "rates" moves to topic 1. That raises p(topic 1 \| D) to 3/4, which tilts the decision for the next word. After a large number of iterations the modelling reaches a steady state where the assignment of words to topics is fairly stable.

## What you set before training

The number of topics k is the number of topics the model is given to assign words to. Two hyperparameters shape the distributions. Alpha controls the mixture of topics for any given document: a higher alpha gives documents more of a mixture of topics, a lower alpha gives them less. Beta controls the distribution of words per topic: a higher beta gives topics more words, a lower beta gives them fewer. The number of iterations is how long the assignments run before you accept them as stable.

## Pruning the input vocabulary

The vocabulary fed to the model can be pruned so that topics are modelled over selected words only. With bag of words (BOW), we prune by the frequency of words across documents. With TF-IDF, we prune by the TF-IDF score of words.

## Judging the result

The problem is that there is no ground truth. The model runs unsupervised, so there is no cross-validation. Instead we use relative metrics to compare models.

Perplexity holds out a subset of documents and checks their likelihood under the resulting model, per word: (exp(-1. * log-likelihood per word)). The lower the perplexity, the better the model.

Coherence score assesses the quality of the learned topics. For one topic, the words 𝑖,𝑗 being scored in ∑𝑖<𝑗Score(𝑤𝑖,𝑤𝑗) are those with the highest probability of occurring for that topic. The higher the score, the better the topic quality, and it is used to decide the number of topics the model needs.

So when you choose k, train at several values and compare coherence; the value where it peaks is the one whose top words most belong together.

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

