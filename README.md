# Task 1: Data Cleaning and Preprocessing (Titanic Dataset)

## Project Overview
This project involves cleaning the Titanic dataset to prepare it for machine learning analysis. Key steps included handling missing values, encoding categorical data, and removing outliers.

## Steps Performed
1. **Handling Missing Values:** Filled 'Age' with the median and 'Embarked' with the mode. Dropped the 'Cabin' column.
2. **Encoding:** Converted 'Sex' and 'Embarked' into numerical values using mapping and One-Hot encoding.
3. **Outlier Removal:** Used the IQR method to remove extreme outliers in the 'Fare' column.
4. **Feature Scaling:** Applied StandardScaler to 'Age' and 'Fare'.

## Visualizations
### Outlier Detection (Fare)
![Fare Outliers](fare_outliers_boxplot.png)

## Final Execution Output
```text
--- Basic Info ---
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 891 entries, 0 to 890
Data columns (total 12 columns):
 #   Column       Non-Null Count  Dtype
---  ------       --------------  -----
 0   PassengerId  891 non-null    int64
 1   Survived     891 non-null    int64
 2   Pclass       891 non-null    int64
 3   Name         891 non-null    object
 4   Sex          891 non-null    object
 5   Age          714 non-null    float64
 6   SibSp        891 non-null    int64
 7   Parch        891 non-null    int64
 8   Ticket       891 non-null    object
 9   Fare         891 non-null    float64
 10  Cabin        204 non-null    object
 11  Embarked     889 non-null    object
dtypes: float64(2), int64(5), object(5)
memory usage: 83.7+ KB
None
Traceback (most recent call last):
  File "c:\Users\User\OneDrive\Desktop\Elevate_Labs_Task1\task1_code.py", line 12, in <module>
    print(df.info()) [cite: 7]
                      ^^^^
NameError: name 'cite' is not defined. Did you mean: 'aiter'?
PS C:\Users\User\OneDrive\Desktop\Elevate_Labs_Task1> & C:/Users/User/AppData/Local/Programs/Python/Python311/python.exe c:/Users/User/OneDrive/Desktop/Elevate_Labs_Task1/task1_code.py
--- Basic Info ---
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 891 entries, 0 to 890
Data columns (total 12 columns):
 #   Column       Non-Null Count  Dtype
---  ------       --------------  -----
 0   PassengerId  891 non-null    int64
 1   Survived     891 non-null    int64
 2   Pclass       891 non-null    int64
 3   Name         891 non-null    object
 4   Sex          891 non-null    object
 5   Age          714 non-null    float64
 6   SibSp        891 non-null    int64
 7   Parch        891 non-null    int64
 8   Ticket       891 non-null    object
 9   Fare         891 non-null    float64
 10  Cabin        204 non-null    object
 11  Embarked     889 non-null    object
dtypes: float64(2), int64(5), object(5)
memory usage: 83.7+ KB
None

--- Missing Values ---
PassengerId      0
Survived         0
Pclass           0
Name             0
Sex              0
Age            177
SibSp            0
Parch            0
Ticket           0
Fare             0
Cabin          687
Embarked         2
dtype: int64

Success! Your cleaned data is saved as 'cleaned_titanic_data.csv'.
   PassengerId  Survived  Pclass  ...      Fare  Embarked_Q  Embarked_S
0            1         0       3  ... -0.779117       False        True
2            3         1       3  ... -0.729373       False        True
3            4         1       1  ...  2.599828       False        True
4            5         0       3  ... -0.720161       False        True
5            6         0       3  ... -0.690071        True       False

