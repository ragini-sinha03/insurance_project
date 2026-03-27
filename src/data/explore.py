
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.data.config import DATA_PATH, NUMERICAL_FEATURES, TARGET


def explore_data(df=None):
    df=pd.read_csv(DATA_PATH)

    # Basic info
    print("=== Dataset Info===")
    print(df.info())
    print(f"\nShape: {df.shape}")
    print(f"\nColumns: {list(df.columns)}")

    #Statistical Summary

    print("\n=== Statistical Summary ===")
    print(df.describe())

    # Missing values

    print("\n=== Missing Values ===")
    print(df.isnull().sum())

    # Target variable distribution
    print(f"\n=== Target ({TARGET}) Stats===")
    print(df[TARGET].describe())

    # Dulicate row check: 2 or more rows with the exact same value in every column. 
    print(f"\n=== Duplicate Rows ===")
    print(f"Duplicate rows: {df.duplicated().sum()}")
    print(df[df.duplicated()])

    # categorical value counts
    from src.data.config import CATEGORICAL_FEATURES
    print("\n=== Categorical Value Counts ===")
    for col in CATEGORICAL_FEATURES:
        print(f"\n{col} value counts:")
        print(df[col].value_counts())

    # Correlation matrix
    print("\n=== Corelation Matrix ===")
    numeric_df=df.select_dtypes(include="number")
    correlation_matrix=numeric_df.corr()
    print(correlation_matrix)

    # correlation heatmap
    #plt.figure(figsize=(8,6))
    plt.figure(num="Figure 1: Correlation Heatmap", figsize=(8,6))
    sns.heatmap(correlation_matrix,annot=True, cmap="coolwarm", fmt=".2f", square=True)
    plt.title("Correlation Matrix Heatmap")
    plt.tight_layout()
    plt.show()
    
# Box plots for numerical features (outliers detection)

#from src.data.config import NUMERICAL_FEATURES, TARGET
    #fig, axes= plt.subplots(1, len(NUMERICAL_FEATURES)+1, figsize=(15,5))
    fig, axes= plt.subplots(num="Figure 2: Box Plots for Numerical Features", nrows=1, ncols=len(NUMERICAL_FEATURES)+1, figsize=(15,5))
    for i, col in enumerate(NUMERICAL_FEATURES + [TARGET]):
        sns.boxplot(y=df[col],ax=axes[i])
        axes[i].set_title(f"{col} Box Plot")
    plt.tight_layout()
    plt.show()

# Box plots for categorical features affecting the target variable (Charges)
    #fig, axes= plt.subplots(1, 3, figsize=(15,5))
    fig, axes= plt.subplots(num="Figure3: Categorical VS Charges", nrows=1, ncols=3, figsize = (15,5))
    for i, col in enumerate(CATEGORICAL_FEATURES):
        sns.boxplot(x= col, y= TARGET,data=df,ax=axes[i])
        axes[i].set_title(f"{col} vs {TARGET}")
    plt.tight_layout()
    plt.show()


# Histograms: to check if it is left or right skewed.
    plt.figure(num="Figure 4: Target Distribution",figsize=(8,5))
    sns.histplot(df[TARGET],kde=True,bins=30)
    plt.title(f"{TARGET} Distribution")
    plt.show()


# Scatter: BMI vs charges by smoker: we can take 3 variable where x axix= bmi, y axis=charges and 
# hue(color)=smoker. (if yes=one color, if no=another color). it is a 2-d scatter plot. 

    plt.figure(num="Figure 5: BMI vs Charges by Smoker Status", figsize=(8,5))
    sns.scatterplot(x="bmi",y="charges",hue="smoker",data=df,alpha=0.7)
    plt.title("BMI vs Charges by Smoker Status")
    plt.show()

# Scatter: Age vs charges by smoker
    plt.figure(num="Figure 6: Age vs Charges by Smoker Status", figsize=(8,5))
    sns.scatterplot(x="age",y="charges",hue="smoker",data=df,alpha=0.7)
    plt.title("Age vs Charges by Smoker Status")
    plt.show()

    



if __name__=="__main__":
    explore_data()


