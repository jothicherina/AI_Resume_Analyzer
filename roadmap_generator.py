def find_skill_gaps(resume_skills, required_skills):
    """
    Compare resume skills with the skills required
    for a particular job role.
    """

    # Convert everything to lowercase
    resume_skills_lower = {
        skill.lower().strip()
        for skill in resume_skills
    }

    required_skills_lower = {
        skill.lower().strip()
        for skill in required_skills
    }

    # Skills already present in the resume
    skills_found = []

    # Skills missing from the resume
    missing_skills = []

    for skill in required_skills:

        if skill.lower().strip() in resume_skills_lower:
            skills_found.append(skill)

        else:
            missing_skills.append(skill)

    return skills_found, missing_skills


def generate_learning_roadmap(missing_skills):
    """
    Create a simple learning roadmap
    based on missing skills.
    """

    roadmap = []

    for week, skill in enumerate(missing_skills, start=1):

        roadmap.append(
            f"Week {week}: Learn {skill} basics"
        )

    return roadmap


if __name__ == "__main__":

    # Example skills detected from a resume
    resume_skills = [
        "Python",
        "Machine Learning",
        "Scikit-learn"
    ]

    # Skills required for Machine Learning Engineer
    required_skills = [
        "Python",
        "Machine Learning",
        "Scikit-learn",
        "FastAPI",
        "Docker"
    ]

    # Find skills and gaps
    skills_found, missing_skills = find_skill_gaps(
        resume_skills,
        required_skills
    )

    print("\n========== SKILL GAP ANALYSIS ==========\n")

    print("Skills You Have:")

    for skill in skills_found:
        print("  ✓", skill)

    print("\nMissing Skills:")

    for skill in missing_skills:
        print("  ✗", skill)

    # Generate roadmap
    roadmap = generate_learning_roadmap(
        missing_skills
    )

    print("\n========== LEARNING ROADMAP ==========\n")

    for item in roadmap:
        print(item)

    print("\n=======================================")