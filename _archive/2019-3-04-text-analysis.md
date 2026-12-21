---
layout: post
title:  "Text Analysis in Python"
author: Pahul Preet Singh Kohli
categories: [Text Analysis, Sentimental Analysis, Analysis of Readability, NLP, Natural Language Processing, NLTK, Python] 
image: assets/images/text-analysis.jpeg
description: "Text Analysis involves a set of techniques and approaches to transorm textual content to a point where it can be represented as data."
comments: false
---

Text analysis is a set of techniques and approaches for transforming textual content to the point where it can be represented as data. Suppose we have one passage, the paragraph on thinking before acting in the code below, and want numbers for how much text there is, what it expresses, and how hard it is to read. Every function uses NLTK's tokenizers, so "word" means whatever `word_tokenize` returns.

Word count is the total number of words. For our passage it is 200.

```python
def word_count(text):
    from nltk import word_tokenize
    number_of_words=len(word_tokenize(text))
    return number_of_words

text="The proverb has deep meaning, which is always useful for a successful life. It conveys the idea that we should always think and then act accordingly. Impulsive actions may lead us to embarrassing and odd situations. As we should always think before we speak, in the same way we should think before we act. Life is full of various factors, the factors which can fascinate us for the moment but may lead us to failure or the factors which can repel immediately but may be the stepping stones to success. For example, going to a movie or playing video games may seem an attractive thing for the time being but can, in the course of time not only disturb one’s studies but also injure our eyes. Therefore, we should always restrain our intuitive and impulsive desires and then act according to what our mind says is right. Even the great men like Gandhi. Nehru, John Kennedy have been prey to their passions and emotions due to which the nations suffered. We should learn from their lives and should always act thoughtfully."
print("Number of words: ", word_count(text))

Output:
Number of words:  200
```          

Average word length is the sum of the characters in each word divided by the total number of words. The loop adds `len(word)` for every token, giving 4.2.

```python
def average_word_length(text):
    from nltk import word_tokenize
    number_words=len(word_tokenize(text))
    number_of_char=0
    for word in word_tokenize(text):
        number_of_char=number_of_char+len(word)
    avg_word_len=number_of_char/number_words
    return avg_word_len

text="The proverb has deep meaning, which is always useful for a successful life. It conveys the idea that we should always think and then act accordingly. Impulsive actions may lead us to embarrassing and odd situations. As we should always think before we speak, in the same way we should think before we act. Life is full of various factors, the factors which can fascinate us for the moment but may lead us to failure or the factors which can repel immediately but may be the stepping stones to success. For example, going to a movie or playing video games may seem an attractive thing for the time being but can, in the course of time not only disturb one’s studies but also injure our eyes. Therefore, we should always restrain our intuitive and impulsive desires and then act according to what our mind says is right. Even the great men like Gandhi. Nehru, John Kennedy have been prey to their passions and emotions due to which the nations suffered. We should learn from their lives and should always act thoughtfully."
print("Average word length: ",average_word_length(text))

Output:
Average word length:  4.2
```         

Average number of words per sentence divides the total number of words by the total number of sentences from `sent_tokenize`. The passage returns 20.0, so the tokenizer found ten sentences.

```python
def avg_no_words_per_sentence(text):
    from nltk.tokenize import sent_tokenize, word_tokenize
    #Number of sentences
    no_of_sentences=len(sent_tokenize(text))
    
    #Number of words
    no_of_words=len(word_tokenize(text))
    
    #Average word per sentence
    average_word_per_sentence=(no_of_words/no_of_sentences)
    
    return average_word_per_sentence

text="The proverb has deep meaning, which is always useful for a successful life. It conveys the idea that we should always think and then act accordingly. Impulsive actions may lead us to embarrassing and odd situations. As we should always think before we speak, in the same way we should think before we act. Life is full of various factors, the factors which can fascinate us for the moment but may lead us to failure or the factors which can repel immediately but may be the stepping stones to success. For example, going to a movie or playing video games may seem an attractive thing for the time being but can, in the course of time not only disturb one’s studies but also injure our eyes. Therefore, we should always restrain our intuitive and impulsive desires and then act according to what our mind says is right. Even the great men like Gandhi. Nehru, John Kennedy have been prey to their passions and emotions due to which the nations suffered. We should learn from their lives and should always act thoughtfully."
print("Average Number of Words Per Sentence: ", avg_no_words_per_sentence(text))

Output:
Average Number of Words Per Sentence:  20.0
```         

Syllable count per word counts the vowels in a word. The decisive condition is `word[index] in vowels and word[index - 1] not in vowels`, so a run of vowels counts once; a trailing `e` subtracts one. `Maximum` counts 3.

```python
def syllable_count_per_word(word):
    #lower 
    word=word.lower()
    #vowels
    vowels = "aeiouy"
    number_of_syllables = 0
    
    if word[0] in vowels:
        number_of_syllables=number_of_syllables+1
    
    for index in range(1, len(word)):
        if word[index] in vowels and word[index - 1] not in vowels:
            number_of_syllables=number_of_syllables+1
    
    if word.endswith("e"):
        number_of_syllables=number_of_syllables-1
    
    if number_of_syllables == 0:
        number_of_syllables=number_of_syllables+1
        
    return number_of_syllables
    
print("Number of syllables: ",syllable_count_per_word("Maximum"))

Output:
Number of syllables:  3
```             

Complex words are the words in the text with more than two syllables. Our passage has eighteen, from useful to thoughtfully.

```python
def complex_words(text):
    from nltk.tokenize import word_tokenize
    words=word_tokenize(text)
    complex_words=[word for word in words if syllable_count_per_word(word)>2 ]
    return complex_words

text="The proverb has deep meaning, which is always useful for a successful life. It conveys the idea that we should always think and then act accordingly. Impulsive actions may lead us to embarrassing and odd situations. As we should always think before we speak, in the same way we should think before we act. Life is full of various factors, the factors which can fascinate us for the moment but may lead us to failure or the factors which can repel immediately but may be the stepping stones to success. For example, going to a movie or playing video games may seem an attractive thing for the time being but can, in the course of time not only disturb one’s studies but also injure our eyes. Therefore, we should always restrain our intuitive and impulsive desires and then act according to what our mind says is right. Even the great men like Gandhi. Nehru, John Kennedy have been prey to their passions and emotions due to which the nations suffered. We should learn from their lives and should always act thoughtfully."
print("Complex words: ",complex_words_round(text))

Output:
Complex words:  ['useful', 'successful', 'accordingly', 'Impulsive', 'embarrassing', 'situations', 'fascinate', 'immediately', 'attractive', 'Therefore', 'intuitive', 'impulsive', 'desires', 'according', 'Kennedy', 'emotions', 'suffered', 'thoughtfully']
```         

### What does the text express?

Sentiment analysis determines whether a piece of writing is positive, negative or neutral. Polarity identifies the sentiment orientation, positive, neutral or negative, as a float in [-1.0, 1.0], where +1.0 is very positive and -1.0 very negative. Subjectivity measures how far the sentence consists of opinions, allegations, desires, beliefs, suspicions and speculations, as a float in [0.0, 1.0], where 0.0 is very objective and 1.0 very subjective.

We categorise text by polarity score: below -0.5 is Most Negative, between -0.5 and 0 Negative, exactly 0 Neutral, between 0 and 0.5 Positive, above 0.5 Very Positive. "These laptops are horrible but I've seen worse" scores -0.7 polarity and 0.8 subjectivity, so it lands in Most Negative.

```python
from textblob import TextBlob

def sentiment_score_category(polarity_score):
      if polarity_score < -0.5:
      return "Most Negative"
    if (polarity_score >= -0.5 and polarity_score < 0):
      return "Negative"
    if polarity_score == 0:
      return "Neutral"
    if (polarity_score > 0 and polarity_score <= 0.5):
      return "Positive"
    if polarity_score > 0.5:
      return "Most Positive"

text = TextBlob("These laptops are horrible but I've seen worse")
print("Polarity Score: ", text.sentiment.polarity)
print("Subjective Score: ", text.sentiment.subjectivity)
print("Sentiment Score Category: ", sentiment_score_category(text.sentiment.polarity))

Output:
Polarity Score: -0.7
Subjective Score: 0.8
Sentiment Score Category: Most Negative
```           

### How hard is it to read?

Readability is calculated with the Gunning Fog index:

***Average Sentence Length** =  number of words /  number of sentences*
***Percentage of Complex words** = (number of complex words / number of words) * 100*
***Gunning Fog Index** = 0.4 * (Average Sentence Length + Percentage of Complex words)*

The function reuses the earlier ones; for a different three-sentence passage it returns 14.61.

```python
def gunning_fog_index(text):
    #Average_number_word_per_senetence
    avg_word_per_sentence=avg_no_words_per_sentence(text)
        
    #percentage of complex words
    percentage_complex_words=(len(complex_words(text))/word_count(text))*100
    
    #gunning fox index score
    gunning_fog_score=0.4*(avg_word_per_sentence+percentage_complex_words)
    
    return round(gunning_fog_score,2)

text="A paragraph is a self-contained unit of a discourse in writing dealing with a particular point or idea. A paragraph consists of one or more sentences. Though not required by the syntax of any language, paragraphs are usually an expected part of formal writing, used to organize longer prose."
print("Gunning Fof Index: ", gunning_fog_index(text))

Output:
Gunning Fox Index:  14.61
```

Every number depends on the tokenizer and syllable heuristic in front of it, so when you compare two texts, run both through the same functions.
