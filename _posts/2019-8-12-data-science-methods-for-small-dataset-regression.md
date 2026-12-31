---
layout: post
title:  "Data Science Methods for Small Dataset (Regression)"
author: Pahulpreet Singh Kohli
categories: [Machine Learning, Regression, Small Dataset, Problems & Solutions, Data Science] 
image: assets/images/heroes/data-science-methods-for-small-dataset-regression.png
description: "Small data sets are trickier to handle, require a different set of algorithms and a different set of skills."
comments: false
---
> **In short:** On a small dataset, outliers, overfitting and noise do more damage and cross-validation is less reliable, so clean the data, cut features, keep models simple and regularized, and report intervals. Check first whether you have enough rows for the number of features.

- Small data makes outliers, unreliable cross-validation, overfitting and noise harder to handle.
- Seven habits limit the damage, from reviewing the data to predicting with a margin of error.
- A rule of thumb on sample size tells you how short of rows you are.
- If you fall short, start with the data and the features before the model.

## Small data makes four problems worse

Suppose we are fitting a regression on 40 rows with six candidate features. Habits that work on a large dataset need re-examining here, because each row now carries a much larger share of the result.

- Outliers carry more weight. On a large dataset, a handful of outliers are a tiny portion of the rows and we can often ignore them. On our 40 rows, even a few outliers are a large portion of the data, so they pull the fitted coefficients with them and alter the model.
- Cross-validation becomes unreliable. We cannot hold out many samples without starving the training set. Even when we do, the test fold may contain too few observations to give a meaningful result.
- Overfitting is more likely. With few rows and several features, the model fits noise as readily as signal. Because cross-validation is itself unreliable at this size, it does not help much in detecting it.
- Noise does not average out. Noise in the target variable or in any feature used for modelling becomes an issue, because there are not enough rows for it to cancel.

## Seven habits limit the damage

1. Review the data first. Since outliers affect a small dataset's predictive ability more, review and clean the rows to minimise their impact.

2. Select features explicitly. If the data is truly limiting, explicit feature selection is essential. Use domain expertise wherever possible to select or eliminate features; using all of them is very likely to cause overfitting.

3. Prefer simpler models, and limit the number of parameters the model has to estimate.

4. Use an ensemble. Build simpler models and then use stacking for the prediction. This tends to reduce overfitting without increasing the number of parameters to be estimated.

5. Skip cross-validation data for tuning. If the number of observations is small, do not use cross-validation for hyperparameter optimisation.

6. Regularize. Regularization produces more robust parameter estimates and is very useful in a small data space. Lasso (L1) produces fewer non-zero parameters, so it indirectly does feature selection. Ridge and Elastic Net are the other common forms.

7. Report confidence intervals. Predict with a margin of error rather than a point estimate.

## A rule of thumb shows how many rows you need

For the minimum number of subjects required to conduct multiple regression analyses *[4]*, where m is the number of independent variables:

- N > 50 + 8m for testing the multiple correlation
- N > 104 + m for testing individual predictors

For our illustrative six features that works out to N > 98 and N > 110, so 40 rows fall short on both counts.

## What to do if you fall short

Run the same arithmetic on your own dataset. If N falls short:

- start with data review and feature selection;
- keep the model simple;
- plan to report intervals rather than point predictions.

### References

1.  [https://medium.com/rants-on-machine-learning/what-to-do-with-small-data-d253254d1a89](https://medium.com/rants-on-machine-learning/what-to-do-with-small-data-d253254d1a89)
    
2.  [https://medium.com/rants-on-machine-learning/what-to-do-with-small-data-d253254d1a89](https://medium.com/rants-on-machine-learning/what-to-do-with-small-data-d253254d1a89)
    
3.  [https://www.edupristine.com/blog/managing-small-data](https://www.edupristine.com/blog/managing-small-data)
    
4.  [https://www.tandfonline.com/doi/abs/10.1207/s15327906mbr2603_7](https://www.tandfonline.com/doi/abs/10.1207/s15327906mbr2603_7)

