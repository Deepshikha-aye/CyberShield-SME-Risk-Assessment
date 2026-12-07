import pandas as pd

file_path = "dataset/Tuesday-WorkingHours.pcap_ISCX.csv"

df = pd.read_csv(file_path)

print("Dataset Columns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nTotal Columns:", len(df.columns))
"""
#print("\nLabel Column Values:")
#print([repr(col) for col in df.columns])

print("\nLabel Column:")
print(df.columns[-1])

print("\nLabel Counts:")
print(df.iloc[:, -1].value_counts())"""

print("\nComplete Dataset Label Counts:")
print(df[" Label"].value_counts())