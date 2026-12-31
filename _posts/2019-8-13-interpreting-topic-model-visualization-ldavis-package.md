---
layout: post
title:  "Interpreting Topic Model Visualization - LDAvis Package"
author: Pahulpreet Singh Kohli
categories: [ Topic Modeling, Latent Dirichlet Allocation, LDA, LDAvis, LDA Model Interpretation, NLP, Natural Language Processing] 
image: assets/images/heroes/interpreting-topic-model-visualization-ldavis-package.png
description: "Topic Modelling is used to extract topics from a collection of documents.The topics are fundamentally a cluster of similar words. This help in the understanding of hidden semantic structure between words of a large number of the extensive texts at an aggregate level."
comments: false
---
> **In short:** LDAvis draws topics as bubbles on the left and their words as bars on the right. Use bubble size and overlap to judge the number of topics, and lower λ to see which words really define a topic.

- The topic bubbles show how frequent each topic is and how closely topics are related.
- The horizontal bar graph compares a word's overall frequency with its frequency in the selected topic, and the two panels react to each other.
- The λ (lambda) parameter re-ranks a topic's words so the ones specific to that topic move up.
- Generic top words and heavily overlapping bubbles are signals to lower λ or reconsider the number of topics.

Topic modelling extracts topics from a collection of documents. A topic is fundamentally a cluster of similar words, so the model exposes the hidden semantic structure between words across a large body of text at an aggregate level. LDAvis draws the model as two linked panels; reading them is a matter of knowing what each shape and colour encodes.

## Topic bubbles show how frequent and how related topics are

The left panel places the topics in a 2-dimensional space, one bubble per topic.

-   The larger the bubble, the more frequent that topic is in the documents.
-   Distance between bubbles approximates the semantic relationship between topics, so two topics that share common words sit closer together and overlap, while topics with little in common stay apart.
-   The overall picture changes with the number of topics. A model with few topics shows big, non-overlapping bubbles scattered across the chart. A model with many topics shows many small bubbles, overlapping and clustered together.

## The bar graph compares a word's overall and in-topic frequency

The right panel, a horizontal bar graph, shows words rather than topics, and it reacts to what you do on the left.

-   Each blue bar is the frequency of a word across all the documents.
-   The red shaded area over it is the frequency of that same word given the selected topic.

The two panels are linked in both directions:

-   Suppose you click one bubble. The panel lists the top 10 words for that topic, each with its red-shaded area, so you can read off how much of the word's overall use belongs to this topic.
-   Now hover over one of those words instead. The left panel changes: only the topics containing that word stay visible, and each bubble's size becomes the weight of the word on that topic. The higher the weight of the selected word, the larger the bubble.

## Lowering λ surfaces topic-specific words

You can re-rank the words in a topic based on their frequency by varying the λ (lambda) parameter. Decreasing λ increases the weight of the ratio (frequency of the word given the topic) / (overall frequency of the word in the documents), so words that matter for this topic specifically move upward.

## What to do when the picture looks wrong

-   When a topic's top-10 list reads as generic words, lower λ and read it again before deciding what the topic is about.
-   When the bubbles overlap heavily and cluster, consider whether the number of topics is too high.

## References

1.  [https://github.com/bmabey/pyLDAvis](https://github.com/bmabey/pyLDAvis)
    
2.  [https://www.youtube.com/watch?v=IksL96ls4o0](https://www.youtube.com/watch?v=IksL96ls4o0)
