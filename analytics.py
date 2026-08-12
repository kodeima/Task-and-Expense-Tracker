import pandas as pd

FILENAME = "expense.csv"

def load_expenses():
    return pd.read_csv(FILENAME)

def get_summary():
    df = load_expenses()

    total_spent = df["amount"].sum()
    average_expense = df["amount"].mean()
    highest_expense = df["amount"].max()
    expense_count = len(df)

    return {
        "total_spent": total_spent,
        "average_expense": average_expense,
        "highest_expense": highest_expense,
        "expense_count": expense_count
    }

def spending_by_category():
    df = load_expenses()

    return df.groupby("category")["amount"].sum()