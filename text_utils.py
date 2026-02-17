import string
from nltk.corpus import stopwords

def preprocess(text):
    text = ''.join(c for c in text if c not in string.punctuation)
    words = text.lower().split()
    return [w for w in words if w not in stopwords.words("english")]
