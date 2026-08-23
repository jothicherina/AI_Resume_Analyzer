import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_job_roles(file_path):
    """
    Load job roles from the CSV file.
    """

    df = pd.read_csv(file_path)

    return df


def calculate_match_scores(resume_text, job_roles):
    """
    Compare the resume with every job role
    using TF-IDF and cosine similarity.
    """

    # Create a list containing the resume
    # followed by all job-role skill descriptions
    documents = [resume_text] + job_roles["required_skills"].tolist()

    # Convert text into TF-IDF vectors
    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    # Compare resume vector with every job-role vector
    similarity_scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    )[0]

    # Convert similarity scores into percentages
    job_roles = job_roles.copy()

    job_roles["match_score"] = similarity_scores * 100

    # Sort from highest score to lowest score
    job_roles = job_roles.sort_values(
        by="match_score",
        ascending=False
    )

    return job_roles


if __name__ == "__main__":

    # Load job roles
    job_roles = load_job_roles(
        "data/job_roles.csv"
    )

    # Sample cleaned resume text
    resume_text = """
    python pandas numpy sql machine learning
    scikit-learn streamlit git github
    """

    # Calculate scores
    results = calculate_match_scores(
        resume_text,
        job_roles
    )

    print("\n========== JOB MATCHING RESULTS ==========\n")

    for _, row in results.iterrows():

        print(
            f"{row['job_role']}: "
            f"{row['match_score']:.2f}%"
        )

    print("\n==========================================")

    # Display top 3 recommended roles
    print("\n========== TOP 3 RECOMMENDED ROLES ==========\n")

    top_three = results.head(3)

    for index, (_, row) in enumerate(
        top_three.iterrows(),
        start=1
    ):

        print(
            f"{index}. {row['job_role']} - "
            f"{row['match_score']:.2f}%"
        )

    print("\n==============================================")