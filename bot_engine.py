import json
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)


class FAQChatbot:
    def __init__(self, faq_file="faqs.json"):
        with open(faq_file, "r", encoding="utf-8") as f:
            self.faqs = json.load(f)

        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))

        self.questions = [item["question"] for item in self.faqs]
        self.answers = [item["answer"] for item in self.faqs]
        self.intents = [item.get("intent", "general") for item in self.faqs]
        self.processed_questions = [self.preprocess(q) for q in self.questions]

        self.vectorizer = TfidfVectorizer()
        self.faq_vectors = self.vectorizer.fit_transform(self.processed_questions)

    def preprocess(self, text):
        text = text.lower().translate(str.maketrans("", "", string.punctuation))
        tokens = nltk.word_tokenize(text)
        cleaned_tokens = [
            self.lemmatizer.lemmatize(word)
            for word in tokens
            if word not in self.stop_words
        ]
        return " ".join(cleaned_tokens)

    def get_response(self, user_query, threshold=0.2):
        processed_query = self.preprocess(user_query)
        query_vector = self.vectorizer.transform([processed_query])

        similarities = cosine_similarity(query_vector, self.faq_vectors)[0]
        best_idx = similarities.argmax()
        best_score = float(similarities[best_idx])

        if best_score >= threshold:
            return self.answers[best_idx], best_score, self.intents[best_idx]
        return (
            "I'm sorry, I couldn't find an answer to that. Could you rephrase your question?",
            best_score,
            "fallback",
        )