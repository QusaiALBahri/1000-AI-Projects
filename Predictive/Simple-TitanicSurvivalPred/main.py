import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def train_survival_model():
    # Load dataset (Using a public URL for the Titanic CSV)
    try:
        df = pd.read_csv("https://raw.githubusercontent.com/datasciencedojo/datasets/master/Kaggle/titanic/train.csv")
    except:
        print("Error loading remote CSV. Please ensure you have an internet connection.")
        return None, None

    # Simple Feature Engineering
    # Select features: Pclass, Sex, Age, SibSp, Parch
    df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})
    df = df[['Survived', 'Pclass', 'Sex', 'Age', 'SibSp', 'Parch']].dropna()

    X = df.drop('Survived', axis=1)
    y = df['Survived']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Model: Random Forest
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    print(f"Model Accuracy: {accuracy_score(y_test, predictions):.2f}")

    return model, X.columns

def predict_survival(model, features, passenger_data):
    # passenger_data should be a list: [Pclass, Sex, Age, SibSp, Parch]
    prediction = model.predict([passenger_data])
    return "Survived" if prediction[0] == 1 else "Did not survive"

if __name__ == "__main__":
    model, cols = train_survival_model()
    if model:
        # Example: 3rd class, male, 22 years old, 0 siblings, 0 parents
        sample = [3, 0, 22, 0, 0]
        print(f"Prediction for sample {sample}: {predict_survival(model, cols, sample)}")
