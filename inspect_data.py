import pandas as pd

file_path = r"C:\Users\DELL\Downloads\TB_tickets_Nov25_Oct26\TB_tickets_2025_11.csv"

df = pd.read_csv(file_path)

print("Column Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nTotal Rows:", len(df))
print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nData Information:")
print(df.info())