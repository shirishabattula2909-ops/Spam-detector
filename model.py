import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load dataset (you can replace with your dataset)
def load_data():
    data = pd.read_csv("spam.csv", encoding='latin-1')
    data = data[['v1', 'v2']]
    data.columns = ['label', 'message']
    data['label'] = data['label'].map({'ham': 0, 'spam': 1})
    return data

def train_model():
    data = load_data()
    
    X = data['message']
    y = data['label']
    
    vectorizer = TfidfVectorizer(stop_words='english')
    X_vec = vectorizer.fit_transform(X)
    
    model = MultinomialNB()
    model.fit(X_vec, y)
    
    # Save model and vectorizer
    pickle.dump(model, open("spam_model.pkl", "wb"))
    pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

if __name__ == "__main__":
    train_model()