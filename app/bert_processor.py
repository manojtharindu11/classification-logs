import joblib
from sentence_transformers import SentenceTransformer

transformer_model = SentenceTransformer("all-MiniLM-L6-v2")
classifier_model = joblib.load("../models/log_clf.joblib")


def classify_with_bert(log_message):

    message_embedding = transformer_model.encode(log_message)
    predicted_class = classifier_model.predict([message_embedding])[0]
    probabilities = classifier_model.predict_proba([message_embedding])[0]

    if max(probabilities) < 0.5:
        return "Unclassified"

    return predicted_class


if __name__ == "__main__":
    log_message = "2024-06-01 12:00:00 INFO User logged in"
    label = classify_with_bert(log_message)
    print(f"Log Message: {log_message}\nPredicted Label: {label}")
