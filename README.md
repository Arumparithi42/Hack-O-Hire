# AI Powered alternate credit scoring​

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

## 🛠️ Technologies & Libraries Used

- Python 3.12.6
- Jupyter Notebook
- Pandas & NumPy (Data Processing)
- Matplotlib & Seaborn (Data Visualization)
- Scikit-learn (Modeling & Evaluation)
- XGBoost (Gradient Boosting)
- Imbalanced-learn (SMOTE for class imbalance handling)
- SHAP (Model interpretability)

---

## 🤖 Models Implemented
1. Logistic Regression  
2. Random Forest  
3. XGBoost  

---

## 📊 Model Performance Comparison

| Model | AUC-ROC | Accuracy | Recall (Defaulters) | F1-Score (Defaulters) |
|-------|----------|----------|---------------------|-----------------------|
| Logistic Regression | 0.717 | 0.681 | 0.64 | 0.21 |
| Random Forest | 0.822 | 0.893 | 0.45 | 0.36 |
| XGBoost | 0.851 | 0.821 | 0.71 | 0.35 |


### 🏅 Final Model Selection

Although Random Forest achieved the highest accuracy, XGBoost delivered the highest AUC and significantly better recall for defaulters (71%).

Since missing a defaulter can result in financial loss, XGBoost was selected as the final model.