# Elevate Labs Internship - Task 1
## Data Cleaning & Preprocessing

### Objective
The objective of this task is to clean and preprocess raw data to make it suitable for Machine Learning models.

---

## Tools & Technologies

- Python 3.x
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Visual Studio Code

---

## Dataset

Dataset Used:
- Titanic Dataset

File:
- Titanic-Dataset.csv

---

## Project Structure

```
Elevate-Labs-Task1
│
├── Titanic-Dataset.csv
├── task1.py
├── cleaned_titanic.csv
├── boxplot_before.png
├── boxplot_after.png
└── README.md
```

---

## Steps Performed

### 1. Imported Dataset
- Loaded the Titanic dataset using Pandas.

### 2. Explored the Dataset
- Displayed first five rows.
- Checked dataset information.
- Identified missing values.

### 3. Handled Missing Values
- Filled missing Age values using Median.
- Filled missing Embarked values using Mode.
- Removed Cabin column due to excessive missing values.

### 4. Encoded Categorical Features
- Converted Sex and Embarked columns into numerical values using Label Encoding.

### 5. Standardized Numerical Features
- Standardized Age and Fare columns using StandardScaler.

### 6. Visualized Outliers
- Created boxplots for Age and Fare.

### 7. Removed Outliers
- Used the Interquartile Range (IQR) method to remove outliers.

### 8. Saved Cleaned Dataset
- Exported the cleaned dataset as cleaned_titanic.csv.

---

## Output Files

- cleaned_titanic.csv
- boxplot_before.png
- boxplot_after.png

---

## Conclusion

The dataset was successfully cleaned and preprocessed by handling missing values, encoding categorical data, standardizing numerical features, and removing outliers. The cleaned dataset is now suitable for Machine Learning applications.

---