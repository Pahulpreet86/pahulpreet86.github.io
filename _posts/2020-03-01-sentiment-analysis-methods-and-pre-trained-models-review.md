---
layout: post
title:  "Sentiment Analysis - Methods and Pre-Trained Models Review"
author: Pahulpreet Singh Kohli
categories: [ Sentiment Analysis, Text Blob, VADER, Flair, NLP, Natural Language Processing, Python] 
image: assets/images/heroes/sentiment-analysis-methods-and-pre-trained-models-review.png
description: "Sentiment Analysisis the process of identifying and categorizing opinions expressed in a piece of text to determine whether the attitude of the writer towards a specific subject, product, etc. is positive, negative or neutral."
comments: false
---

> **In short:** The same movie review gets three different answers from TextBlob, VADER and Flair, so choose a library by the kind of output you need and test it on your own sentences first.

- Rules-based libraries score text against a word lexicon, and TextBlob and VADER disagree even on the sign for the same review.
- Flair's pre-trained model returns a binary label with a confidence rather than a polarity on a continuous scale.
- Each library's output suits a different need, so check the sign against your own reading before relying on it.

## Sentiment analysis classifies a writer's attitude

Sentiment analysis is the process of identifying and categorizing the opinions expressed in a piece of text, to determine whether the writer's attitude towards a specific subject, product, etc. is positive, negative or neutral.

We will hold one piece of text fixed, a short review of *Avengers: Infinity War*, and run it through three libraries to see what each one measures.

{% include diagram.html name="sentiment-tools" caption="Figure 1. One review scored by three tools produces three differently scaled outputs." %}

## Rules-based libraries score words against a lexicon

A rules-based system applies a series of guidelines to decide the sentiment expressed towards a particular entity (a noun or pronoun), based on its nearness to known positive and negative words (adjectives and adverbs).

The following libraries calculate a sentiment score this way:

### 1.   Text Blob

-   TextBlob provides a simple API for common natural language processing (NLP) tasks such as part-of-speech tagging, noun phrase extraction, sentiment analysis, classification, translation, and more.

#### Algorithm / Method for Sentiment Analysis:
1.  TextBlob walks through the text finding words and phrases it can assign a polarity and subjectivity to, and for longer text it averages them all together. So our review's score is the mean over the words it could score.

2.  Those scores come from a dictionary of words (adjectives) built from the lexicon ([en-sentiment.xml](https://github.com/sloria/TextBlob/blob/dev/textblob/en/en-sentiment.xml), an XML document). The value for each word is a dictionary of part-of-speech tags, and the value for each word POS-tag is a tuple of polarity (-1.0 to 1.0), subjectivity (0.0 to 1.0) and intensity (0.5 to 2.0).

3.  The lexicon XML is based on the [WordNet3 lexical database](https://wordnet.princeton.edu/) of the English language, which contains about 150,000 words organized in over 115,000 synsets for a total of 207,000 word-sense pairs.

#### Code:
		
	from textblob import TextBlob
	text="Avengers: Infinity War is a giant battle for which directors Anthony and Joe Russo have given us touches of JRR Tolkien’s Return of the King and JK Rowling’s Harry Potter and the Deathly Hallows. The film delivers the sugar-rush of spectacle and some very amusing one-liners."
	blob = TextBlob(text)
	print(blob.sentiment)

	Output:
	Sentiment(polarity=0.39, subjectivity=1.0)

`blob.sentiment` returns the averaged polarity and subjectivity. For our review that is a polarity of 0.39, moderately positive, and a subjectivity of 1.0, fully subjective.

### 2.   VADER (Valence Aware Dictionary and sEntiment Reasoner)

-   VADER is a lexicon and rule-based sentiment analysis tool that is specifically attuned to sentiments expressed in social media.

-   VADER works best when the analysis is done at the sentence level, although it can work on single words or entire novels.

#### Algorithm / Method for Sentiment Analysis:

1.  The compound score is computed by summing the valence scores of each word found in the [lexicon](https://github.com/cjhutto/vaderSentiment/blob/master/vaderSentiment/vader_lexicon.txt), adjusting the sum according to the rules, and then normalizing it to lie between -1 (most extreme negative) and +1 (most extreme positive).

2.  The pos, neu and neg scores are ratios: the proportion of the text that falls in each category, so the three should add up to 1, or close to it after floating-point operations.

3.  The VADER lexicon was empirically validated by multiple independent human judges, giving a "gold-standard" sentiment lexicon that is especially attuned to microblog-like contexts.

#### Code:
	from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer 
	text="Avengers: Infinity War is a giant battle for which directors Anthony and Joe Russo have given us touches of JRR Tolkien’s Return of the King and JK Rowling’s Harry Potter and the Deathly Hallows. The film delivers the sugar-rush of spectacle and some very amusing one-liners."
	sid_obj = SentimentIntensityAnalyzer() 
	sentiment_dict = sid_obj.polarity_scores(text)     
	print(sentiment_dict)

	Output:
	{'neg': 0.123, 'neu': 0.773, 'pos': 0.104, 'compound': -0.2439}

Read `polarity_scores` against the TextBlob result. VADER treats 77.3% of the text as neutral, 12.3% as negative and 10.4% as positive, and the compound score comes out at -0.2439. With a different lexicon and different rules, the same review that TextBlob scored at +0.39 lands on the other side of zero.

## Machine-learning models learn sentiment from labelled examples

The primary role of machine learning in sentiment analysis is to improve and automate the low-level text analytics functions that sentiment analysis relies on. Instead of a hand-built lexicon, a model learns from labelled examples.

The following libraries use a pre-trained ML model to predict a sentiment score:

### 1.   Flair

-   Flair's sentiment classifier is based on a character-level LSTM neural network, which takes sequences of letters as well as words into account when predicting.

-   Because it reads characters, it can also predict a sentiment for out-of-vocabulary (OOV) words it has never seen before.

-   The Flair sentiment analysis model is trained on the IMDB [(Maas et al., 2011)](https://ai.stanford.edu/~amaas/data/sentiment/) dataset for binary sentiment classification, which contains 25,000 highly polarized movie reviews for training and 25,000 for testing.

#### Code:
	import flair
	from flair.models import TextClassifier
	flair_sentiment = TextClassifier.load('en-sentiment')
	text="Avengers: Infinity War is a giant battle for which directors Anthony and Joe Russo have given us touches of JRR Tolkien’s Return of the King and JK Rowling’s Harry Potter and the Deathly Hallows. The film delivers the sugar-rush of spectacle and some very amusing one-liners."
	sentence=flair.data.Sentence(text)
	flair_sentiment.predict(sentence)
	total_sentiment = sentence.labels
	print(total_sentiment)

	Output:
	[POSITIVE (0.9994151592254639)]

`flair_sentiment.predict(sentence)` attaches a label to the sentence object, and `sentence.labels` reads it back. The output is a single class, POSITIVE, with a confidence of 0.9994, rather than a polarity on a continuous scale.

## Choose a library by the output you need

One review, three answers: TextBlob says +0.39, VADER says -0.2439, Flair says POSITIVE. Before you pick a library, decide what you need from the output:

- **TextBlob** gives a continuous polarity plus subjectivity.
- **VADER** is attuned to short social-media text and reports how much of it is neutral.
- **Flair** gives a binary label with a confidence, trained on movie reviews.

Whichever you choose, run a handful of your own sentences through it first and check that the sign matches your reading.

### References

-   [https://www.lexalytics.com/technology/sentiment-analysis#rules](https://www.lexalytics.com/technology/sentiment-analysis#rules)
    
-   [https://textblob.readthedocs.io/en/dev/](https://textblob.readthedocs.io/en/dev/)
    
-   [https://planspace.org/20150607-textblob_sentiment/](https://planspace.org/20150607-textblob_sentiment/)
    
-   [https://github.com/cjhutto/vaderSentiment](https://github.com/cjhutto/vaderSentiment)
    
-   [https://medium.com/@b.terryjack/nlp-pre-trained-sentiment-analysis-1eb52a9d742c](https://medium.com/@b.terryjack/nlp-pre-trained-sentiment-analysis-1eb52a9d742c)
    
-   [https://www.aclweb.org/anthology/N19-4010.pdf](https://www.aclweb.org/anthology/N19-4010.pdf)
