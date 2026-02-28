import pandas as pd

def engineering_features(df):
    # Fraudsters often clear out accounts or move exact amounts.
    # These 'error' features capture when the math doesn't add up.
    
    # 1. Error in Originating Account balance
    df['errorBalanceOrg'] = df['newbalanceOrig'] + df['amount'] - df['oldbalanceOrg']
    
    # 2. Error in Destination Account balance
    df['errorBalanceDest'] = df['oldbalanceDest'] + df['amount'] - df['newbalanceDest']
    
    # 3. Time-based feature (is it late at night?)
    # 'step' maps to hours. 0-23 is Day 1, 24-47 is Day 2, etc.
    df['hour'] = df['step'] % 24
    
    return df