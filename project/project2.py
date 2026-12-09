import pickle
import os

file = "accounts.pkl"
def load_accounts():
    accounts = {}
    if os.path.exists(file):
        with open(file, "rb") as f:
            accounts = pickle.load(f)
    return accounts
def save_accounts(accounts):
    with open(file, "wb") as f:
        pickle.dump(accounts, f)

