import pandas as pd
import joblib
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from sklearn.naive_bayes import MultinomialNB
from text_utils import preprocess

data = pd.read_csv("data/emotions.csv")

X = data["text"]
y = data["emotion"]

pipeline = Pipeline([
    ("bow", CountVectorizer(analyzer=preprocess)),
    ("tfidf", TfidfTransformer()),
    ("clf", MultinomialNB())
])

pipeline.fit(X, y)

joblib.dump(pipeline, "model/emotion_model.pkl")
print("✅ Model trained successfully")
