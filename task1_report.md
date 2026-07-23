Task 1: Data Cleaning & Preprocessing
Name

Manoj S S

Internship

Elevate Labs Internship

Task

Task 1 – Data Cleaning & Preprocessing

1. Objective

The objective of this task is to clean and preprocess raw data by handling missing values, converting categorical variables into numerical format, standardizing numerical features, visualizing outliers, and removing them. This process prepares the dataset for Machine Learning models.

2. Tools Used
Python
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
Visual Studio Code
3. Dataset

Dataset Name:

Titanic Dataset

Number of Records:

891 Rows
12 Columns
4. Steps Performed
Step 1: Data Loading

The dataset was imported using Pandas.

df = pd.read_csv("Titanic-Dataset.csv")
Step 2: Data Exploration

Performed:

Display first five rows
Dataset information
Missing value analysis

Methods Used:

head()
info()
isnull()
Step 3: Missing Value Handling

Missing values handled using:

Median for Age
Mode for Embarked
Cabin column removed
Step 4: Encoding

Converted categorical variables into numerical values using LabelEncoder.

Columns encoded:

Sex
Embarked
Step 5: Standardization

Standardized numerical columns:

Age
Fare

Technique Used:

StandardScaler()

Step 6: Outlier Visualization

Created boxplots using Seaborn for:

Age
Fare
Step 7: Outlier Removal

Applied the Interquartile Range (IQR) method.

Formula:

IQR = Q3 − Q1

Lower Bound = Q1 − 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

Records outside the bounds were removed.

5. Results

Successfully completed:

Data loading
Missing value handling
Data encoding
Feature standardization
Outlier visualization
Outlier removal
Cleaned dataset generation

Output Files:

cleaned_titanic.csv
boxplot_before.png
boxplot_after.png
6. Conclusion

The Titanic dataset was successfully cleaned and preprocessed. Missing values were handled appropriately, categorical features were encoded into numerical values, numerical data was standardized, and outliers were identified and removed. The resulting cleaned dataset is suitable for building Machine Learning models.