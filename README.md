# Credit Scoring and Creditworthiness Prediction Using Machine Learning

## 🚀 Live Demo

Try the deployed Credit Scoring Prediction System:

**[Launch the Live Application](https://ashok04-git-credit-scoring-ml-appapp-6hh2zz.streamlit.app/)**

The application allows users to enter customer financial information and receive a creditworthiness prediction with a probability score.

---

## Project Overview

This project is a machine learning system that predicts whether a customer is **Creditworthy** or **High Risk** based on financial and credit-related information.

The project covers the complete machine learning workflow:

* Data exploration
* Data preprocessing
* Feature engineering
* Model training
* Model evaluation
* Hyperparameter tuning
* Model saving
* New customer prediction
* Streamlit web application
* Git and GitHub version control
* Cloud deployment

> **Note:** This project uses a synthetic/constructed dataset for educational purposes.

---

## Objective

The objective is to classify customers into two classes:

* `0` → High Risk
* `1` → Creditworthy

The system uses financial and credit-related information to estimate the probability that a customer is creditworthy.

---

## Dataset

The dataset contains **1,000 customer records** with financial and credit-related features.

Important features include:

* Age
* Annual Income
* Employment Years
* Loan Amount
* DTI Ratio
* Revolving Utilization
* Open Credit Lines
* Total Credit Limit
* Late Payments
* Delinquent Accounts
* Bankruptcies
* Credit Score

---

## Feature Engineering

Two additional features were created.

### Loan-to-Income Ratio

The loan-to-income ratio represents the loan amount relative to annual income.

```text
loan_to_income_ratio = loan_amount / annual_income
```

### High Utilization

A binary feature indicating whether revolving credit utilization is greater than 30%.

```text
high_utilization = 1  if utilization > 30%
high_utilization = 0  otherwise
```

---

## Machine Learning Models

The following models were evaluated:

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Tuned Random Forest

---

## Model Results

| Model                   |  Accuracy |   ROC-AUC |
| ----------------------- | --------: | --------: |
| Logistic Regression     |     83.0% |     0.918 |
| Decision Tree           |     79.5% |     0.851 |
| Random Forest           |     81.0% |     0.897 |
| **Tuned Random Forest** | **84.0%** | **0.918** |

The **Tuned Random Forest** was selected as the final model.

### Final Model Performance

* **Accuracy:** 84.0%
* **ROC-AUC:** 0.9178
* **Best Cross-Validation ROC-AUC:** 0.9099

---

## Hyperparameter Tuning

The best parameters found during hyperparameter tuning were:

* `max_depth = 5`
* `min_samples_split = 2`
* `n_estimators = 100`

Best Cross-Validation ROC-AUC:

```text
0.9099
```

Final test ROC-AUC:

```text
0.9178
```

---

## Important Features

The tuned Random Forest identified the following features as the most influential:

1. Credit Score
2. Revolving Utilization
3. DTI Ratio
4. High Utilization
5. Late Payments

Other important features included annual income, employment years, loan amount, loan-to-income ratio, age, and total credit limit.

---

## Model Deployment

The trained machine learning model was saved using Joblib:

```text
models/credit_scoring_model.pkl
```

A Streamlit web application was developed to allow users to enter customer information and receive a creditworthiness prediction.

The application displays:

* Prediction result
* Creditworthy probability
* High Risk / Creditworthy classification

---

## Streamlit Application

### Customer Input

![Streamlit Customer Input](screenshots/streamlit-input.png)

### Prediction Result

![Streamlit Prediction Result](screenshots/streamlit-result.png)

---

## Project Structure

```text
credit-scoring-ml/

├── app/
│   └── app.py
│
├── data/
│   ├── credit_scoring_dataset.csv
│   └── new_customers.csv
│
├── models/
│   └── credit_scoring_model.pkl
│
├── notebooks/
│   └── credit_scoring.ipynb
│
├── predictions/
│   └── predictions.csv
│
├── screenshots/
│   ├── streamlit-input.png
│   └── streamlit-result.png
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/ashok04-git/credit-scoring-ml.git
```

### 2. Navigate to the project

```bash
cd credit-scoring-ml
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app/app.py
```

The application will open in your browser.

---

## Example Prediction

The application accepts customer information such as:

* Age
* Annual Income
* Employment Years
* Loan Amount
* DTI Ratio
* Revolving Utilization
* Open Credit Lines
* Total Credit Limit
* Late Payments
* Delinquent Accounts
* Bankruptcies
* Credit Score

The trained model then predicts whether the customer is:

```text
Creditworthy
```

or

```text
High Risk
```

along with the probability of being creditworthy.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Jupyter Notebook
* Joblib
* Streamlit
* Git
* GitHub

---

## Limitations

* The dataset is synthetic and intended for educational purposes.
* The model should not be used for real-world financial decisions without proper validation and regulatory considerations.
* Model predictions depend on the quality and distribution of the training data.

---

## Future Improvements

Possible future improvements include:

* Using a larger real-world dataset
* Additional feature engineering
* Comparing additional machine learning algorithms
* Model explainability using SHAP
* Fairness and bias evaluation
* Improved Streamlit UI
* Database integration
* User authentication
* Model monitoring
* Automated retraining
* API-based prediction service

---

## Conclusion

This project demonstrates a complete machine learning workflow for creditworthiness classification, from data analysis and feature engineering to model training, evaluation, hyperparameter tuning, model saving, and Streamlit deployment.

The final system provides an interactive web application that can predict customer creditworthiness and display the corresponding probability.

---

## Author

**Ashok**

B.Tech — Artificial Intelligence and Machine Learning

---

## License

This project is intended for educational and learning purposes.
