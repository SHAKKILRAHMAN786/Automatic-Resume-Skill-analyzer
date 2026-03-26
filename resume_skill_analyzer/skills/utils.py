import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from skills.skill_db import SKILL_DB

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

def preprocess_text(text):
    if not text:
        return ""

    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", " ", text)   # remove symbols
    text = re.sub(r"\s+", " ", text).strip()

    tokens = nltk.word_tokenize(text)
    cleaned_tokens = []

    for word in tokens:
        if word not in stop_words and len(word) > 2:
            cleaned_tokens.append(lemmatizer.lemmatize(word))

    return " ".join(cleaned_tokens)


def extract_skills(processed_text):
    found_skills = {}

    for category, skills in SKILL_DB.items():
        detected = []
        for skill in skills:
            # to match multi-word skills
            if skill in processed_text:
                detected.append(skill)

        if detected:
            found_skills[category] = sorted(list(set(detected)))

    return found_skills
