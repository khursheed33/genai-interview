"""Train/validation/test split demo."""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load a small built-in classification dataset
data = load_iris()
X, y = data.data, data.target

# First split: train + temp (holdout)
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

# Second split: validation + test
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50, random_state=42, stratify=y_temp
)

print("train:", X_train.shape)
print("val:", X_val.shape)
print("test:", X_test.shape)
print("class proportions train:", [round((y_train == i).mean(), 2) for i in range(3)])
