# Credit Risk Prediction using Machine Learning

## 🏆 Hackathon Submission

This project was developed as part of the **Hack-O-Hire 2026 Hackathon** organized by HackerEarth.

Challenge Link:  
[Hack-O-Hire 2026 – AI Powered Alternate Credit Scoring](https://www.hackerearth.com/challenges/hackathon/hack-o-hire-2026-3/)

The objective was to build an effective credit risk prediction system leveraging alternative data and machine learning techniques to enhance financial inclusion.

## 📌 Project Overview
This project proposes an AI-powered alternate credit scoring system to assess creditworthiness of unbanked and under-banked populations.

Credit default prediction is an important problem in financial risk management. Detecting high-risk customers early helps reduce financial losses.

[Dataset Link from Kaggle](https://www.kaggle.com/datasets/lihxlhx/give-me-some-credit)

Since the dataset is highly imbalanced (fewer defaulters than non-defaulters), special techniques were applied to improve minority class detection.

---

## 🎯 Objectives
- Perform data preprocessing and cleaning
- Analyze class imbalance in the dataset
- Apply SMOTE (Synthetic Minority Over-sampling Technique)
- Train and compare multiple machine learning models
- Evaluate models using appropriate performance metrics
- Select the best-performing model for credit risk prediction

---

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib & Seaborn
- Scikit-learn
- XGBoost
- Imbalanced-learn (SMOTE)
- Jupyter Notebook

---

## 🤖 Models Implemented
1. Logistic Regression  
2. Random Forest  
3. XGBoost  

---

## 📊 Model Performance

| Model | AUC Score | Accuracy |
|-------|-----------|----------|
| Logistic Regression | 0.717 | 0.680 |
| Random Forest | 0.822 | 0.893 |
| XGBoost | 0.850 | 0.821 |

