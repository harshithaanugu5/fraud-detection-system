**🛡️ Sentinel:** AI Fraud Auditor

Sentinel is a real-time financial fraud detection system designed to identify fraudulent patterns in massive transactional datasets. By leveraging XGBoost and SMOTE, this system identifies behavioral anomalies and mathematical discrepancies that traditional rule-based systems might miss.

🚀 Key Technical Features

**High-Performance Classification:** Built with XGBoost, providing high accuracy and speed for tabular financial data.

**Handling Class Imbalance:** Implements SMOTE (Synthetic Minority Over-sampling Technique) to synthetically balance the dataset, ensuring the model learns rare fraud patterns (0.1% of data).

**Advanced Feature Engineering:** Custom logic to detect "Balance Errors" where transaction amounts do not align with account balance changes.

**Interactive Dashboard:** A Streamlit-based UI for real-time risk scoring and transaction auditing.

🛠️ Tech Stack
## Language: Python 3.11+

**Machine Learning:** XGBoost, Scikit-learn, Imbalanced-learn

**Data Processing:** Pandas, NumPy

**Interface:** Streamlit

**Serialization:** Joblib

## 📂 Project Structure
```text
fraud-detection-system/
├── app.py              # Main Streamlit web application
├── train_model.py      # Training pipeline with SMOTE & XGBoost
├── test_logic.py       # Unit test for feature engineering
├── requirements.txt    # List of dependencies for deployment
├── .gitignore          # Prevents venv and large CSV files from being uploaded
├── README.md           # Project documentation
├── models/             # Folder containing the serialized XGBoost (.pkl) model
├── src/                # Source folder for modular logic
│   └── features.py     # Feature engineering logic (Balance errors, Hour)
└── data/               # Folder for the raw PaySim CSV dataset
```
# 🚦 Installation & Usage
# 1. Environment Setup

**Create and activate virtual environment**

python -m venv venv
.\venv\Scripts\activate

**Install dependencies**

pip install -r requirements.txt

## 2. Model Training
Ensure the dataset is located in data/fraud_data.csv and run:

python train_model.py

## 3. Run the Auditor
Launch the interactive dashboard:

python -m streamlit run app.py

# 📊 Evaluation & Results
**The Problem:** Standard accuracy is misleading in fraud detection because 99.9% of transactions are legitimate.

**The Solution:** This project focuses on Recall—minimizing "False Negatives" to ensure as much fraud is caught as possible.

**Top Predictors:** The model identified Total Liquidation (transactions leaving a $0 balance) and Balance Discrepancies as the strongest indicators of fraud.s
