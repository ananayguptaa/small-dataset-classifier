# Small Dataset Classifier

A beginner-friendly machine learning project that uses a small student-performance dataset to train and test a **Logistic Regression classifier** in Python.

## Dataset

The dataset contains 24 student records with:

- `study_hours` — average study hours
- `attendance_percent` — attendance percentage
- `passed` — target class (`0 = Fail`, `1 = Pass`)

## Machine Learning Workflow

1. Load the CSV dataset
2. Separate features and target
3. Split the data into training and testing sets
4. Train a Logistic Regression classifier
5. Predict the test-set classes
6. Calculate accuracy
7. Print a classification report
8. Test the model on a new student

## Run the Project

```bash
git clone <YOUR_GITHUB_REPO_URL>
cd small-dataset-classifier

python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
python train_classifier.py
```

## Expected Result

The program prints the number of training/testing samples, test accuracy, a classification report, and a prediction for a new student.

> Note: Because this is a deliberately small educational dataset, the accuracy is only a demonstration and should not be treated as a real-world student-performance model.

## Project Structure

```text
small-dataset-classifier/
├── data/
│   └── student_performance.csv
├── train_classifier.py
├── requirements.txt
├── .gitignore
└── README.md
```

## GitHub

After creating an empty repository on GitHub, run:

```bash
git init
git add .
git commit -m "Add small dataset classifier"
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```
