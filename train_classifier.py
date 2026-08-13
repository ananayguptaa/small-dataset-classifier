import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# 1. Load the small dataset
data = pd.read_csv("data/student_performance.csv")

# 2. Separate input features (X) and target/class (y)
X = data[["study_hours", "attendance_percent"]]
y = data["passed"]

# 3. Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 4. Create and train the classifier
model = LogisticRegression()
model.fit(X_train, y_train)

# 5. Test the classifier
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Small Dataset Classifier")
print("-" * 30)
print(f"Training samples: {len(X_train)}")
print(f"Testing samples:  {len(X_test)}")
print(f"Accuracy: {accuracy:.2%}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=["Fail", "Pass"]))

# 6. Try a new student's data
new_student = [[3.4, 73]]
prediction = model.predict(new_student)[0]
label = "Pass" if prediction == 1 else "Fail"

print(f"New student: 3.4 study hours, 73% attendance")
print(f"Prediction: {label}")
