---
layout: post
title:  "Deployment Framework - Static Machine Learning Model"
author: Pahulpreet Singh Kohli
categories: [Machine Learning, Deployment, Data Science] 
image: assets/images/heroes/deployment-framework-static-model.png
description: "Static model is trained offline. That is, we train the model exactly once and then use that trained model for a while."
comments: false
redirect_from:
  - /creating-python-virtual-environment/
---

> **In short:** Train a static model once offline, save it to a file, and have the server load it and repeat the same pre-processing. It is cheap to run, but you have to watch for live input drifting away from the training data.

- Training stays on a local machine, and the trained model reaches the server as a saved file.
- The server loads only the model, so it must replicate every pre-processing and feature-engineering step.
- A static model is cheaper to create and maintain than a dynamic one.
- The data sources keep changing while the model stays fixed, so the inputs need monitoring.

A static model is trained offline. We train it exactly once and then use that trained model for a while. Suppose we train one on a laptop to predict a delivery time from an order's features; the question is how it gets from the laptop to the server that answers requests.

{% include diagram.html name="deployment-flow" caption="Figure 1. The model is trained once, written to a file, and loaded by a server that must replicate the same pre-processing." %}

## Training stays local and the server gets a file

Training happens on the local machine. Once the model is complete, we save it and transfer it to the server, which uses it to make live predictions.

To move it, the trained model is written out as a file. In Python the formats are:

-   Pickle file: converts the Python object to a byte stream.
-   Predictive Model Markup Language (PMML): an XML-based file format for saving a prediction model.
-   Joblib file: a faster method for saving a model trained on a large dataset.
-   Gzip file: compresses the model to save storage space.

Whichever format we choose, the server loads the packaged model easily from the file.

## The server must repeat the training pre-processing

The server loads the ML model only, as a standalone model. For each request, in order:

-   Every pre-processing and feature-engineering step is replicated on the server side, so a raw incoming order is transformed into the same features the model saw during training.
-   The transformed input goes into the model.
-   The model outputs its prediction in the required format.

## A static model is cheaper than a dynamic one

A static model is cheaper to create and maintain than a dynamic model, which uses an online training methodology and retrains as new data arrives.

## Its inputs need monitoring because the sources change

Many of the information sources the training data was extracted from change over time, while the model stays fixed. So the input data reaching the server must be monitored; when it no longer looks like the training data, that is the signal to train again.

## References

-   [https://medium.com/analytics-and-data/overview-of-the-different-approaches-to-putting-machinelearning-ml-models-in-production-c699b34abf86](https://medium.com/analytics-and-data/overview-of-the-different-approaches-to-putting-machinelearning-ml-models-in-production-c699b34abf86)
    
-   [https://developers.google.com/machine-learning/crash-course/static-vs-dynamic-training/video-lecture](https://developers.google.com/machine-learning/crash-course/static-vs-dynamic-training/video-lecture)
    
-   [https://www.kdnuggets.com/2017/09/putting-machine-learning-production.html](https://www.kdnuggets.com/2017/09/putting-machine-learning-production.html)
    
-   [https://cloudxlab.com/blog/deploying-machine-learning-model-in-production/](https://cloudxlab.com/blog/deploying-machine-learning-model-in-production/)
    
-   [https://christophergs.github.io/machine%20learning/2019/03/17/how-to-deploy-machine-learning-models/#tools](https://christophergs.github.io/machine%20learning/2019/03/17/how-to-deploy-machine-learning-models/#tools)
