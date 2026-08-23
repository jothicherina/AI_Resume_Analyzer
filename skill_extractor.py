import pandas as pd
import re


def load_skill_dictionary(file_path):
    """
    Load skills and their categories from CSV file.
    """

    df = pd.read_csv(file_path)

    return df


def extract_skills(text, skill_dictionary):
    """
    Find skills present in the resume text.
    """

    found_skills = []

    for _, row in skill_dictionary.iterrows():

        skill = str(row["skill"])
        category = str(row["category"])

        # Create a pattern for the skill
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        # Search for the skill
        if re.search(pattern, text.lower()):

            found_skills.append({
                "skill": skill,
                "category": category
            })

    return found_skills


def group_skills_by_category(found_skills):
    """
    Group detected skills according to their category.
    """

    grouped_skills = {}

    for item in found_skills:

        category = item["category"]
        skill = item["skill"]

        if category not in grouped_skills:
            grouped_skills[category] = []

        grouped_skills[category].append(skill)

    return grouped_skills


if __name__ == "__main__":

    # Load the skill dictionary
    skill_dictionary = load_skill_dictionary(
        "data/skill_dictionary.csv"
    )

    # Sample cleaned resume text
    resume_text = """
    riya kannan
    skills python c++ c# .net sql pandas numpy
    machine learning scikit-learn streamlit git github
    """

    # Extract skills
    found_skills = extract_skills(
        resume_text,
        skill_dictionary
    )

    # Group skills
    grouped_skills = group_skills_by_category(
        found_skills
    )

    print("\n========== SKILLS FOUND ==========\n")

    for category, skills in grouped_skills.items():

        print(category + ":")

        for skill in skills:
            print("  ✓", skill)

        print()