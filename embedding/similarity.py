from sklearn.metrics.pairwise import cosine_similarity
from embedding.embedding_model import generate_embedding


def calculate_similarity(resume_text, jd_text):
    """
    Calculate semantic similarity between Resume and Job Description.
    Returns similarity as a percentage (0–100).
    """

    resume_embedding = generate_embedding(resume_text)
    jd_embedding = generate_embedding(jd_text)

    similarity = cosine_similarity(
        [resume_embedding],
        [jd_embedding]
    )[0][0]

    # Convert to percentage
    similarity = similarity * 100

    return round(similarity, 2)