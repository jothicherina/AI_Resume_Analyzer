import re


def clean_text(text):
    """
    Clean and normalize resume text.
    """

    # Convert everything to lowercase
    text = text.lower()

    # Replace multiple spaces and new lines with one space
    text = re.sub(r"\s+", " ", text)

    # Keep useful characters for technical skills
    # Examples: c++, c#, .net
    text = re.sub(r"[^a-z0-9\s+#.]", " ", text)

    # Remove unnecessary repeated symbols
    text = re.sub(r"#{2,}", "#", text)

    # Clean extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove spaces at beginning and end
    text = text.strip()

    return text


if __name__ == "__main__":

    sample_text = """
    RIYA KANNAN

    SKILLS:

    Python     Python
    Machine-Learning!!!
    C++
    C#
    .NET
    SQL###
    GitHub
    """

    cleaned_text = clean_text(sample_text)

    print("\n========== CLEANED TEXT ==========\n")
    print(cleaned_text)
    print("\n==================================")