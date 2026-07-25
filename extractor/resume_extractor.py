import re

from extractor.skills_database import TECHNICAL_SKILLS


EDUCATION = [

    "B.Tech",

    "Bachelor of Technology",

    "B.E",

    "Bachelor of Engineering",

    "M.Tech",

    "MCA",

    "BCA",

    "MBA",

    "B.Sc",

    "M.Sc"

]


def extract_resume_details(text):

    candidate = {}

    # Email
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    email = re.search(email_pattern, text)

    if email:

        candidate["email"] = email.group()

    # Phone
    phone_pattern = r"\+?\d[\d\s-]{8,}\d"

    phone = re.search(phone_pattern, text)

    if phone:

        candidate["phone"] = phone.group()

    # Name
    candidate["name"] = text.split("\n")[0]

    # Skills
    skills_found = []

    for skill in TECHNICAL_SKILLS:

        if skill.lower() in text.lower():

            skills_found.append(skill)

    candidate["skills"] = skills_found

    # Education
    education_found = []

    for edu in EDUCATION:

        if edu.lower() in text.lower():

            education_found.append(edu)

    candidate["education"] = education_found

    # Experience
    experience_pattern = r"\d+\+?\s*(?:years?|months?)"

    experience = re.findall(experience_pattern, text, flags=re.IGNORECASE)

    candidate["experience"] = experience

    return candidate