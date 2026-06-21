import pandas as pd

df = pd.read_csv(
    "../data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

print(df.head())

print("Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nChurn Distribution:")
print(df['Churn'].value_counts())

total_customers = len(df)
churned = len(df[df['Churn'] == 'Yes'])
active = len(df[df['Churn'] == 'No'])

churn_rate = round(
    churned / total_customers * 100,
    2
)

print("\nTotal Customers:", total_customers)
print("Active Customers:", active)
print("Churned Customers:", churned)
print("Churn Rate:", churn_rate, "%")