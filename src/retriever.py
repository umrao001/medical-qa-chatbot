import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MedicalRetriever:
    def __init__(self, csv_path):
        self.df = pd.read_csv(csv_path)
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.question_vectors = self.vectorizer.fit_transform(self.df["question"])

    def get_answer(self, user_question):
        user_vec = self.vectorizer.transform([user_question])
        similarity = cosine_similarity(user_vec, self.question_vectors)
        best_idx = similarity.argmax()
        return self.df.iloc[best_idx]["answer"]
