# browsing_duration_prediction
This project focuses on predicting product browsing duration using Machine Learning.

A Histogram-based Gradient Boosting Regression Tree Algorithm is used to predict the duration.

An interactive web application is developed using Streamlit, allowing users to enter informations and receive real-time predictions.

# 1. Project Title
Product Browsing Duration Prediction — A Machine Learning Web Application for Estimating E-Commerce Session Duration

# 2. Objective
The objective of this project is to predict the amount of time a user spends browsing product-related pages during an online shopping session using historical web analytics and session metadata. By transforming the heavily right-skewed target variable using a log transformation during training and converting predictions back to seconds and minutes via expm1 at inference time, the model powers an interactive Streamlit web application where users can input session details and receive instant browsing duration estimates.

# 3. Dataset Used
Dataset Name: Online Shoppers Purchasing Intention Dataset (online_shoppers_intention.xls)

Source: UCI Machine Learning Repository (donated by C. O. Sakar & Y. Kastro, 2018)

Link to Original Source: https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset

# 4. Models Used
Random Forest Regressor

Gradient Boosting Regressor

AdaBoost Regressor

Hist Gradient Boosting Regressor

# 5. Key Results
Best performing model is Hist Gradient Boosting Regressor with R2 score 90% approx.
