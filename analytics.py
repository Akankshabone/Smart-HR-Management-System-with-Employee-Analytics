import pandas as pd
import matplotlib.pyplot as plt
from db import connect_db

def load_data():
    conn = connect_db()
    df = pd.read_sql_query("SELECT * FROM employees", conn)
    conn.close()
    return df

def dashboard():
    df = load_data()
    print("\n--- DASHBOARD ---")
    print("Total Employees:", len(df))
    print("Average Salary:", df['salary'].mean())
    print("Max Salary:", df['salary'].max())

def visualize():
    df = load_data()
    df.groupby('dept')['salary'].mean().plot(kind='bar')
    plt.title("Avg Salary by Department")
    plt.show()
