---
layout: post
title:  "Term Frequency - Inverse Document Frequency"
author: Pahul Preet Singh Kohli
categories: [Term Frequency - Inverse Document Frequency, TF-IDF, NLP, Natural Language Processing, TfidfVectorizer, Python] 
image: assets/images/tf.png
description: "TF-IDF is an information retrieval technique that weighs a term’s frequency (TF) and its inverse document frequency (IDF). Each word or term has its respective TF and IDF score. The product of the TF and IDF scores of a term is called the TF*IDF weight of that term."
comments: false
---




Suppose we have two documents, s1 = "The cat sat on my face" and s2 = "The dog sat on my bed". TF-IDF is an information retrieval technique that weighs a term's frequency (TF) and its inverse document frequency (IDF); their product is the term's TF*IDF weight.

Term frequency (TF) is the number of times a word appears in a document divided by the total words in it. cat and the each appear once in s1, so TF alone cannot separate them.

But the appears in both documents and cat in one. Inverse document frequency (IDF) gives rare words higher weight: the log of the number of documents over the number containing the word.

![image]({{ site.baseurl }}/assets/images/idf.png)

Here the gets an IDF of zero. IDF smoothing stops such terms being suppressed entirely:

![image]({{ site.baseurl }}/assets/images/idf_smooth.png)

The TF-IDF score is the product of the two:

![image]({{ site.baseurl }}/assets/images/tfidf.png)

`TfidfVectorizer` below runs on s1 and s2 twice; only `smooth_idf` changes.

```python
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

s1="The cat sat on my face"
s2="The dog sat on my bed"



#without smooth IDF
print("Without Smoothing:")
#define tf-idf
tf_idf_vec = TfidfVectorizer(use_idf=True, 
                        norm=None, 
                        smooth_idf=False, 
                        sublinear_tf=False, 
                        binary=False,
                        max_features=None,
                        strip_accents='unicode', 
                        ngram_range=(1,1), preprocessor=None,stop_words=None, tokenizer=None, vocabulary=None)
#transform
tf_idf_data = tf_idf_vec.fit_transform([s1,s2])

#create dataframe
tf_idf_dataframe=pd.DataFrame(tf_idf_data.toarray(),columns=tf_idf_vec.get_feature_names())
print(tf_idf_dataframe)
print("\n")

#with smooth
tf_idf_vec_smooth = TfidfVectorizer(use_idf=True, 
                        norm=None, 
                        smooth_idf=True, 
                        sublinear_tf=False, 
                        binary=False,
                        max_features=None,
                        strip_accents='unicode', 
                        ngram_range=(1,1), preprocessor=None,stop_words=None, tokenizer=None, vocabulary=None)


tf_idf_data_smooth = tf_idf_vec_smooth.fit_transform([s1,s2])

print("With Smoothing:")
tf_idf_dataframe_smooth=pd.DataFrame(tf_idf_data_smooth.toarray(),columns=tf_idf_vec_smooth.get_feature_names())
print(tf_idf_dataframe_smooth)


Output:
Without Smoothing:

        bed      cat      dog     face    my    on    sat    the
--  -------  -------  -------  -------  ----  ----  -----  -----
 0  0        1.69315  0        1.69315     1     1      1      1
 1  1.69315  0        1.69315  0           1     1      1      1


With Smoothing:
        bed      cat      dog     face    my    on    sat    the
--  -------  -------  -------  -------  ----  ----  -----  -----
 0  0        1.40547  0        1.40547     1     1      1      1
 1  1.40547  0        1.40547  0           1     1      1      1
```

In the output, the, sat, on and my appear in both sentences and score 1 in both runs. cat, face, dog and bed appear in one each and score 1.69315 without smoothing, 1.40547 with it. Smoothing narrows that gap without reordering, so turn it on when you want it tempered.
