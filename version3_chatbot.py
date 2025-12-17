import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
data = pd.read_csv("code_mix_chat.csv", encoding="utf-8").dropna()

patterns = data["pattern"].astype(str).values
responses = data["response"].astype(str).values

# TF-IDF Vectorizer
vectorizer = TfidfVectorizer(
    lowercase=True,
    ngram_range=(1,2)
)

X = vectorizer.fit_transform(patterns)

def chatbot():
    print("🤖 Code-Mix Chatbot (English + Roman Telugu)")
    print("🤖 Type 'bye' to exit\n")

    while True:
        user_input = input("You: ").lower().strip()

        if user_input == "bye":
            print("🤖 ChatBot: Bye! Kaluddam 👋")
            break

        user_vec = vectorizer.transform([user_input])
        similarity = cosine_similarity(user_vec, X)
        best_match = similarity.argmax()
        confidence = similarity[0][best_match]

        if confidence > 0.25:
            print("🤖 ChatBot:", responses[best_match])
        else:
            print("🤖 ChatBot: Ardham kaaledu 😅 Inkemi cheppava?")

chatbot()
