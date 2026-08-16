\# Credit Scoring and Creditworthiness Prediction Using Machine Learning



\## Project Overview
## 🚀 Live Demo

Try the deployed Credit Scoring Prediction System:

**[Launch the Live Application](https://ashok04-git-credit-scoring-ml-appapp-6hh2zz.streamlit.app/)**

The application allows users to enter customer financial information and receive a creditworthiness prediction with a probability score.



This project is a machine learning system that predicts whether a customer is \*\*Creditworthy\*\* or \*\*High Risk\*\* based on financial and credit-related information.



The project covers the complete machine learning workflow:



\* Data exploration

\* Data preprocessing

\* Feature engineering

\* Model training

\* Model evaluation

\* Hyperparameter tuning

\* Model saving

\* New customer prediction

\* Streamlit web application



> \*\*Note:\*\* This project uses a synthetic/constructed dataset for educational purposes.



\## Objective



The objective is to classify customers into two classes:



\* `0` → High Risk

\* `1` → Creditworthy



\## Dataset



The dataset contains \*\*1,000 customer records\*\* with financial and credit-related features.



Important features include:



\* Age

\* Annual Income

\* Employment Years

\* Loan Amount

\* DTI Ratio

\* Revolving Utilization

\* Open Credit Lines

\* Total Credit Limit

\* Late Payments

\* Delinquent Accounts

\* Bankruptcies

\* Credit Score



\## Feature Engineering



Two additional features were created:



\### Loan-to-Income Ratio



`loan\_to\_income\_ratio = loan\_amount / annual\_income`



\### High Utilization



A binary feature indicating whether revolving credit utilization is greater than 30%.



\## Machine Learning Models



The following models were evaluated:



1\. Logistic Regression

2\. Decision Tree

3\. Random Forest

4\. Tuned Random Forest



\## Model Results



| Model                   |  Accuracy |   ROC-AUC |

| ----------------------- | --------: | --------: |

| Logistic Regression     |     83.0% |     0.918 |

| Decision Tree           |     79.5% |     0.851 |

| Random Forest           |     81.0% |     0.897 |

| \*\*Tuned Random Forest\*\* | \*\*84.0%\*\* | \*\*0.918\*\* |



The \*\*Tuned Random Forest\*\* was selected as the final model.



\## Hyperparameter Tuning



Best parameters:



\* `max\_depth = 5`

\* `min\_samples\_split = 2`

\* `n\_estimators = 100`



Best Cross-Validation ROC-AUC:



`0.9099`



\## Important Features



The most important features from the tuned Random Forest include:



1\. Credit Score

2\. Revolving Utilization

3\. DTI Ratio

4\. High Utilization

5\. Late Payments



\## Model Deployment



The trained model was saved using Joblib:



```text

models/credit\_scoring\_model.pkl

```



A Streamlit web application was created to allow users to enter customer information and receive a prediction.



\## Project Structure



```text

Task1-CreditScoring/

│

├── data/

│   ├── credit\_scoring\_dataset.csv

│   └── new\_customers.csv

│

├── models/

│   └── credit\_scoring\_model.pkl

│

├── predictions/

│   └── predictions.csv

│

├── notebooks/

│   └── credit\_scoring.ipynb

│

├── app/

│   └── app.py

│

└── README.md

```



\## How to Run



Open Anaconda Prompt and navigate to the project folder:



```bash

cd "C:\\Users\\ASHOK\\OneDrive\\Documents\\CodeAlpha\\Task1-CreditScoring"

```



Run the Streamlit application:



```bash

streamlit run app\\app.py

```



The application will be available at:



```text

http://localhost:8501

```


## Streamlit Application

The project includes an interactive Streamlit application for predicting customer creditworthiness.

### Customer Input

![Streamlit Customer Input](screenshots/streamlit-input.png)

### Prediction Result

![Streamlit Prediction Result](screenshots/streamlit-result.png)

## Limitations



This is an educational machine learning prototype using a synthetic/constructed dataset.



The model should \*\*not\*\* be used for real financial approval decisions.



\## Future Improvements



\* Explainable AI using SHAP

\* Fairness and bias evaluation

\* Model monitoring

\* Larger datasets

\* Improved user interface

\* Cloud deployment

\* API-based prediction service



\## Conclusion



This project demonstrates a complete machine learning workflow for creditworthiness classification, from data analysis and feature engineering to model training, evaluation, hyperparameter tuning, model saving, and Streamlit deployment.



