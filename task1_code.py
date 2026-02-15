import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler


df = pd.read_csv('Titanic-Dataset.csv') 

print("--- Basic Info ---")
print(df.info())
print("\n--- Missing Values ---")
print(df.isnull().sum())


df['Age'] = df['Age'].fillna(df['Age'].median())


df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

df.drop(columns=['Cabin'], inplace=True)

# --- STEP 3: CONVERT CATEGORICAL TO NUMERICAL ---

df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})


df = pd.get_dummies(df, columns=['Embarked'], drop_first=True)

# --- STEP 4: VISUALIZE & REMOVE OUTLIERS ---

plt.figure(figsize=(8,4))
sns.boxplot(x=df['Fare'])
plt.title("Outliers in Fare")
plt.show()

# Removing outliers using the Interquartile Range (IQR) method
Q1 = df['Fare'].quantile(0.25)
Q3 = df['Fare'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR


df = df[(df['Fare'] >= lower_bound) & (df['Fare'] <= upper_bound)]



scaler = StandardScaler()
df[['Age', 'Fare']] = scaler.fit_transform(df[['Age', 'Fare']])


df.to_csv('cleaned_titanic_data.csv', index=False)
print("\nSuccess! Your cleaned data is saved as 'cleaned_titanic_data.csv'.")
print(df.head())