import re


def calculate_skill_score(candidate_skills, jd_skills):
    """
    Calculate the percentage of required skills
    that the candidate possesses.
    """

    if not jd_skills:
        return 0

    matched_skills = 0

    # Convert both lists to lowercase for case-insensitive comparison
    candidate_skills = [skill.lower() for skill in candidate_skills]
    jd_skills = [skill.lower() for skill in jd_skills]

    for skill in jd_skills:
        if skill in candidate_skills:
            matched_skills += 1

    score = (matched_skills / len(jd_skills)) * 100

    return round(score, 2)


def calculate_experience_score(candidate_experience, jd_experience):
    """
    Compare candidate experience with required experience.
    """

    if not candidate_experience or not jd_experience:
        return 0

    try:
        candidate_years = int(
            re.search(r"\d+", candidate_experience[0]).group()
        )

        jd_years = int(
            re.search(r"\d+", jd_experience[0]).group()
        )

    except AttributeError:
        return 0

    if candidate_years >= jd_years:
        return 100

    return round((candidate_years / jd_years) * 100, 2)


def calculate_education_score(candidate_education, jd_education):
    """
    Check whether the candidate meets the required education.
    """

    if not candidate_education or not jd_education:
        return 0

    candidate_education = [
        edu.lower() for edu in candidate_education
    ]

    jd_education = [
        edu.lower() for edu in jd_education
    ]

    for education in jd_education:
        if education in candidate_education:
            return 100

    return 0


def calculate_final_score(
    similarity_score,
    skill_score,
    experience_score,
    education_score
):
    """
    Calculate the overall ATS score using weighted scoring.
    """

    final_score = (
        similarity_score * 0.40 +
        skill_score * 0.30 +
        experience_score * 0.20 +
        education_score * 0.10
    )

    return round(final_score, 2)