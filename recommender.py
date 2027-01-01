
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

genres = {
    "Action": "fighting chase adventure hero mission danger",
    "Romance": "love relationship heartbreak emotional couple",
    "Thriller": "suspense mystery investigation secrets tension",
    "Horror": "ghost fear supernatural haunted survival",
    "Comedy": "funny humor friendship entertainment",
    "Drama": "family emotion relationships sacrifice",
    "Sci-Fi": "technology future space artificial intelligence",
    "Mystery": "detective clues crime hidden secrets",
    "Social": "corruption society injustice social change"
}


def recommend_genres(user_idea):

    names = list(genres.keys())

    descriptions = list(genres.values())

    documents = descriptions + [user_idea]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        matrix[-1],
        matrix[:-1]
    )[0]

    results = sorted(
        zip(names, similarity),
        key=lambda x: x[1],
        reverse=True
    )

    return results[:5]
