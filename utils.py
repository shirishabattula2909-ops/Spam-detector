import pickle

def load_model():
    model = pickle.load(open("spam_model.pkl", "rb"))
    vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
    return model, vectorizer

def predict_spam(message):
    model, vectorizer = load_model()
    message_vec = vectorizer.transform([message])
    prediction = model.predict(message_vec)[0]
    
    return "Spam 🚫" if prediction == 1 else "Not Spam ✅"