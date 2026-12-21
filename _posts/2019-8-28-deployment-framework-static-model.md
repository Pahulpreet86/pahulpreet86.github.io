---
layout: post
title:  "Deployment Framework - Static Machine Learning Model"
author: Pahulpreet Singh Kohli
categories: [Machine Learning, Deployment, Data Science] 
image: assets/images/static_model_framework.png
description: "Static model is trained offline. That is, we train the model exactly once and then use that trained model for a while."
comments: false
redirect_from:
  - /creating-python-virtual-environment/
---

A static model is trained offline. We train it exactly once and then use that trained model for a while. Suppose we train one on a laptop to predict a delivery time from an order's features; the question is how it gets from the laptop to the server that answers requests.

{% include diagram.html name="deployment-flow" caption="Figure 1. The model is trained once, written to a file, and loaded by a server that must replicate the same pre-processing." %}


**Separate Training from the Server:**

-   Training happens on the local machine. Once the model is complete, we save it and transfer it to the server, which uses it to make live predictions.

-   Packaging the ML model: to move it, the trained model is written out as a file. In Python the formats are:

	-   Pickle file: converts the Python object to a byte stream.

	-   Predictive Model Markup Language (PMML): an XML-based file format for saving a prediction model.

	-   Joblib file: a faster method for saving a model trained on a large dataset.

	-   Gzip file: compresses the model to save storage space.

-   Whichever format we choose, the server loads the packaged model easily from the file.

**ML Model as Standalone Model:**

-   The server loads the ML model only. Every pre-processing and feature-engineering step is replicated on the server side, so a raw incoming order is transformed into the same features the model saw during training.

-   The transformed input goes into the model, and the model outputs its prediction in the required format.

**Advantage of static model:**

-   A static model is cheaper to create and maintain than a dynamic model, which uses an online training methodology and retrains as new data arrives.

**Drawback of static model:**

-   Many of the information sources the training data was extracted from change over time, while the model stays fixed. So the input data reaching the server must be monitored; when it no longer looks like the training data, that is the signal to train again.

### References

-   [https://medium.com/analytics-and-data/overview-of-the-different-approaches-to-putting-machinelearning-ml-models-in-production-c699b34abf86](https://medium.com/analytics-and-data/overview-of-the-different-approaches-to-putting-machinelearning-ml-models-in-production-c699b34abf86)
    
-   [https://developers.google.com/machine-learning/crash-course/static-vs-dynamic-training/video-lecture](https://developers.google.com/machine-learning/crash-course/static-vs-dynamic-training/video-lecture)
    
-   [https://www.kdnuggets.com/2017/09/putting-machine-learning-production.html](https://www.kdnuggets.com/2017/09/putting-machine-learning-production.html)
    
-   [https://cloudxlab.com/blog/deploying-machine-learning-model-in-production/](https://cloudxlab.com/blog/deploying-machine-learning-model-in-production/)
    
-   [https://christophergs.github.io/machine%20learning/2019/03/17/how-to-deploy-machine-learning-models/#tools](https://christophergs.github.io/machine%20learning/2019/03/17/how-to-deploy-machine-learning-models/#tools)

