import pandas as pd
from src.features import engineering_features

def test_features():
    # Create a 'mock' (fake) transaction
    test_data = {
        'step': [1],
        'amount': [500.00],
        'oldbalanceOrg': [1000.00],
        'newbalanceOrig': [500.00], # Math: 1000 - 500 = 500 (Correct)
        'oldbalanceDest': [0.00],
        'newbalanceDest': [500.00]  # Math: 0 + 500 = 500 (Correct)
    }
    
    df = pd.DataFrame(test_data)
    result = engineering_features(df)
    
    # Check if the error columns were created correctly
    org_error = result['errorBalanceOrg'].iloc[0]
    dest_error = result['errorBalanceDest'].iloc[0]
    
    print(f"--- Test Results ---")
    print(f"Origin Error: {org_error} (Should be 0.0)")
    print(f"Dest Error: {dest_error} (Should be 0.0)")
    print(f"Hour extracted: {result['hour'].iloc[0]}")

if __name__ == "__main__":
    test_features()