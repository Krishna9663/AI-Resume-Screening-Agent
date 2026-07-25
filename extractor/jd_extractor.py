import re

from extractor.skills_database import TECHNICAL_SKILLS


# Education Keywords
EDUCATION = [
    "B.Tech",
    "Bachelor of Technology",
    "B.E",
    "Bachelor of Engineering",
    "MBA",
    "MCA",
    "BCA",
    "M.Tech"
]


def extract_jd_details(text):

    # Create empty dictionary
    jd = {}

    # --------------------------
    # Extract Skills
    # --------------------------
    skills_found = []

    for skill in TECHNICAL_SKILLS:

        if skill.lower() in text.lower():

            skills_found.append(skill)

    jd["skills"] = skills_found

    # --------------------------
    # Extract Education
    # --------------------------
    education_found = []

    for edu in EDUCATION:

        if edu.lower() in text.lower():

            education_found.append(edu)

    jd["education"] = education_found

    # --------------------------
    # Extract Experience
    # --------------------------
    experience_pattern = r"\d+\+?\s*(?:years?|months?)"

    experience = re.findall(
        experience_pattern,
        text,
        flags=re.IGNORECASE
    )

    jd["experience"] = experience

    # Return extracted information
    return jd