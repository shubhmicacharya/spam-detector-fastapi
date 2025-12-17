from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Tiny dataset
texts = [
    "win money now",
    "free lottery ticket",
    "call me tomorrow",
    "let's meet today",
    "cheap loans available"
]

labels = [1, 1, 0, 0, 1]  # 1 = spam, 0 = not spam

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

model = MultinomialNB()
model.fit(X, labels)

def predict_spam(text):
    vec = vectorizer.transform([text])
    return model.predict(vec)[0]
