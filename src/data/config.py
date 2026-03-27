import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "insurance.csv")

# Column names
TARGET = "charges"
NUMERICAL_FEATURES = ["age", "bmi", "children"]
CATEGORICAL_FEATURES = ["sex", "smoker", "region"]
ALL_FEATURES = NUMERICAL_FEATURES + CATEGORICAL_FEATURES