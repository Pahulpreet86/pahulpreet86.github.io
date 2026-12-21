---
layout: post
title:  "NLP - Basic Text Processing"
author: Pahul Preet Singh Kohli
categories: [Text Processing, NLP, Natural Language Processing, NLTK, Python] 
image: assets/images/nlp.jpeg
description: "Machine learning algorithms cannot work with raw text directly and therefore the text must be converted into numbers. (specifically, vectors of numbers). Text Processing is one of the most important steps to prepare text documents before any modeling"
comments: false
---




Machine learning algorithms cannot work with raw text directly, so the text must become numbers, specifically vectors of numbers. Pre-processing the text first is one of the most important steps before any modelling. We will take one paragraph through the most widely used methods.

Text normalization is a series of tasks that make the text uniform for processing. Case conversion turns all of it to lower or upper case:

```
paragraph="A paragraph is a brief piece of writing that's around seven to ten sentences long. It has a topic sentence and supporting sentences that all relate closely to the topic sentence. The paragraph form refers to its overall structure, which is a group of sentences focusing on a single topic."

def paragraph_to_lower_or_upper(paragraph,case):
	if (isinstance(paragraph, str) and case in ["upper","lower"]):
	    if case=="lower":
	        paragraph=paragraph.lower()
	        return paragraph
	    elif case=="upper":
	        paragraph=paragraph.upper()
	        return paragraph
    else:
        print("Wrong case or Data format")
        
paragraph_to_lower_or_upper(paragraph,"lower")
paragraph_to_lower_or_upper(paragraph,"upper")


Output:
#Lower Case:
a paragraph is a brief piece of writing that's around seven to ten sentences long. it has a topic sentence and supporting sentences that all relate closely to the topic sentence. the paragraph form refers to its overall structure, which is a group of sentences focusing on a single topic.


#Upper Case:
A PARAGRAPH IS A BRIEF PIECE OF WRITING THAT'S AROUND SEVEN TO TEN SENTENCES LONG. IT HAS A TOPIC SENTENCE AND SUPPORTING SENTENCES THAT ALL RELATE CLOSELY TO THE TOPIC SENTENCE. THE PARAGRAPH FORM REFERS TO ITS OVERALL STRUCTURE, WHICH IS A GROUP OF SENTENCES FOCUSING ON A SINGLE TOPIC.
```

Punctuation removal takes out characters such as `?`, `,`, `!`, `'`, `;` and `-`. The decisive line is the pattern `[^\w\s]`, which matches anything that is neither a word character nor whitespace.

```python
sentence=". Period ? Question Mark ! Exclamation Mark , Comma ' Apostrophe  : Colon ; Semicolon - Dash - Hyphen"

def remove_punctuation(sentence):
    import re
    sentence_clean = re.sub(r'[^\w\s]', '', sentence)
    return sentence_clean

remove_punctuation(sentence)



Output:
' Period  Question Mark  Exclamation Mark  Comma  Apostrophe   Colon  Semicolon  Dash  Hyphen'
```

Stopwords removal drops common words that carry little information, such as the, a and this. Notice that `It` survives: the stopword list is lowercase and we did not lower-case the list first, which is why case conversion comes first.

```python
words_list=['It', 'has', 'a', 'topic', 'sentence', 'and', 'supporting', 'sentences', 'that', 'all', 'relate', 'closely', 'to', 'the', 'topic', 'sentence']

def remove_stopwords(words_list):
    from nltk.corpus import stopwords
    words_clean = []
    for word in words_list:
        if word not in stopwords.words('english'):
            words_clean.append(word)
    return words_clean

remove_stopwords(words_list)



Output:
['It','topic','sentence','supporting','sentences','relate','closely','topic','sentence']
```

Tokenization splits text, or any sequence of characters, into smaller chunks called tokens. A sentence tokenizer splits a paragraph into individual sentences, at ‘. {Capital letter}’:

```python
paragraph="A paragraph is a brief piece of writing that's around seven to ten sentences long. It has a topic sentence and supporting sentences that all relate closely to the topic sentence. The paragraph form refers to its overall structure, which is a group of sentences focusing on a single topic."

def sentence_tokens(paragraph):
    from nltk.tokenize import sent_tokenize
    sentence_tokens_list=sent_tokenize(paragraph)
    return sentence_tokens_list
    
sentence_tokens(paragraph)



Output:
["A paragraph is a brief piece of writing that's around seven to ten sentences long.",
 'It has a topic sentence and supporting sentences that all relate closely to the topic sentence.',
 'The paragraph form refers to its overall structure, which is a group of sentences focusing on a single topic.']
 ```

A word tokenizer splits a sentence into individual words, at ‘Space’. In the output, `that's` becomes `that` and `'s`, and the final period is its own token.

```python
sentence="A paragraph is a brief piece of writing that's around seven to ten sentences long."

def word_tokens(sentence):
    from nltk.tokenize import word_tokenize
    word_tokens_list=word_tokenize(sentence)
    return word_tokens_list

word_tokenize(sentence)


Output:
['A','paragraph', 'is','a','brief','piece','of','writing','that',"'s",'around', 'seven', 'to','ten','sentences','long','.']
 ```

Stemming is a crude heuristic that chops the ends off words to reach a base or root word. The stem is often not a real word.

```python
words_list=['It', 'has', 'a', 'topic', 'sentence', 'and', 'supporting', 'sentences', 'that', 'all', 'relate', 'closely', 'to', 'the', 'topic', 'sentence']

def stem_words(words_list):
    from nltk.stem import LancasterStemmer
    stemmer = LancasterStemmer()
    words_stem = []
    for word in words_list:
        stem = stemmer.stem(word)
        words_stem.append(stem)
    return words_stem
    
stem_words(words_list)


Output:
['it', 'has', 'a', 'top', 'sent', 'and', 'support', 'sent', 'that', 'al', 'rel', 'clos', 'to', 'the', 'top', 'sent']
```

Lemmatization removes inflectional endings and returns the base form, the lemma, which can be looked up in a dictionary. With `pos='v'` each word is treated as a verb, so `has` becomes `have`.

```python
words_list=['It', 'has', 'a', 'topic', 'sentence', 'and', 'supporting', 'sentences', 'that', 'all', 'relate', 'closely', 'to', 'the', 'topic', 'sentence']

def lemmatize_words(words_list):
    from nltk.stem import WordNetLemmatizer
    lemmatizer = WordNetLemmatizer()
    words_lemma = []
    for word in words_list:
        lemma = lemmatizer.lemmatize(word, pos='v')
        words_lemma.append(lemma)
    return words_lemma

lemmatize_words(words_list)


Output:
['It', 'have', 'a', 'topic', 'sentence', 'and', 'support', 'sentence', 'that', 'all', 'relate', 'closely', 'to', 'the', 'topic', 'sentence']
```

Compare the last two outputs, `sent` against `sentence`: whether your tokens need to stay readable decides which you use.
