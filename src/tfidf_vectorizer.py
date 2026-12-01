
from sklearn.feature_extraction.text import TfidfVectorizer

from src.text_preprocessing import preprocess_text
from sklearn.metrics.pairwise import cosine_similarity


def create_tfidf_vectors(resume_text, job_description):

    # Preprocess both texts
    resume_tokens = preprocess_text(resume_text)
    job_tokens = preprocess_text(job_description)

    # Convert token lists into strings
    resume_cleaned = " ".join(resume_tokens)
    job_cleaned = " ".join(job_tokens)

    # Create TF-IDF object
    vectorizer = TfidfVectorizer()

    # Convert text into numerical vectors
    vectors = vectorizer.fit_transform([
        resume_cleaned,
        job_cleaned
    ])

    return vectors, vectorizer
def calculate_similarity(vectors):

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )

    return similarity[0][0]
