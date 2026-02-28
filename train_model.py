import pandas as pd
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split
from src.features import engineering_features
import joblib
import os

# 1. Load Data
print("📂 Loading dataset (this may take a moment)...")
df = pd.read_csv('data/fraud_data.csv') # Ensure name matches your file

# 2. Engineering Features
print("⚙️ Engineering features...")
df = engineering_features(df)

# Filter for relevant transactions to save memory
df = df[df['type'].isin(['TRANSFER', 'CASH_OUT'])]

# 3. Define Features and Target
X = df[['amount', 'oldbalanceOrg', 'newbalanceOrig', 'oldbalanceDest', 'newbalanceDest', 'errorBalanceOrg', 'errorBalanceDest', 'hour']]
y = df['isFraud']

# 4. Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Handle Imbalance with SMOTE
print("⚖️ Balancing classes with SMOTE...")
sm = SMOTE(random_state=42)
X_res, y_res = sm.fit_resample(X_train, y_train)

# 6. Train XGBoost
print("🤖 Training XGBoost Model...")
model = XGBClassifier(n_estimators=100, max_depth=6, learning_rate=0.1, random_state=42)
model.fit(X_res, y_res)

# 7. Save the Model
if not os.path.exists('models'):
    os.makedirs('models')
joblib.dump(model, 'models/fraud_model.pkl')
print("✅ Success! Model saved in models/fraud_model.pkl")