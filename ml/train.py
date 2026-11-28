import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,confusion_matrix,classification_report
import joblib

# Load the dataset
df = pd.read_csv("ml/traffic_dataset.csv")

# Display basic information
print(df.head())
print("Dataset shape:", df.shape)
print(df["decision"].value_counts())

# Separate input features and target
X = df.drop("decision", axis=1)
y = df["decision"]

print("\nFeatures:")
print(X.head())

print("\nTarget:")
print(y.head())

print("\nFeature shape:", X.shape)
print("Target shape:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))

model=RandomForestClassifier(n_estimators=100,random_state=42)

model.fit(X_train,y_train)

print("\nCompleted model trainign")

y_pred=model.predict(X_test)

accuracy=accuracy_score(y_test,y_pred)

print("\nAccuracy:",accuracy)

# Detailed classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=["NS", "EW"])
print("\nConfusion Matrix:")
print(cm)

joblib.dump(model,"ml/model.pkl")

print("\nModel saved successfully")
