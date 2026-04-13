import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

def load_data():
    """
    Loads a sample dataset. In a real scenario, this would load a CSV.
    Creating a synthetic dataset for demonstration.
    """
    data = {
        'text': [
            'Get a free loan now!', 'Hi, are we meeting for lunch?', 
            'WINNER! Claim your prize here', 'Can you send me the report?', 
            'Urgent: Account suspended, click here', 'Let me know when you are free',
            'Congratulations! You won a gift card', 'The weather is nice today',
            'Cheap medicines available', 'Meeting rescheduled to 3 PM'
        ],
        'label': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]  # 1 for Spam, 0 for Ham
    }
    return pd.DataFrame(data)

def train_spam_filter():
    # 1. Load and split data
    df = load_data()
    X = df['text']
    y = df['label']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 2. Feature Extraction: Convert text to frequency vectors
    vectorizer = CountVectorizer()
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    # 3. Model: Multinomial Naive Bayes is ideal for discrete counts (text)
    model = MultinomialNB()
    model.fit(X_train_vec, y_train)

    # 4. Evaluation
    predictions = model.predict(X_test_vec)
    print(f"Accuracy: {accuracy_score(y_test, predictions)}")
    print(classification_report(y_test, predictions))

    return vectorizer, model

def predict_message(vectorizer, model, message):
    vec_msg = vectorizer.transform([message])
    prediction = model.predict(vec_msg)
    return "Spam" if prediction[0] == 1 else "Ham"

if __name__ == "__main__":
    print("Training Spam Filter...")
    vec, mdl = train_spam_filter()
    
    test_msgs = ["Win a million dollars now!", "Hey, how are you?"]
    for msg in test_msgs:
        print(f"Message: {msg} -> Prediction: {predict_message(vec, mdl, msg)}")
