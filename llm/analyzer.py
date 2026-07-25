"""
Analyzes a candidate using Groq AI.
"""

from llm.prompts import PROMPT_TEMPLATE
from llm.llm_client import get_llm_response


def analyze_candidate(candidate, jd, scores):
    """
    Generates an AI analysis for a candidate
    using resume data, job description,
    and calculated scores.
    """

    prompt = PROMPT_TEMPLATE.format(

        name=candidate.get("name", "Unknown"),

        skills=", ".join(candidate.get("skills", [])),

        education=", ".join(candidate.get("education", [])),

        experience=", ".join(candidate.get("experience", [])),

        job_skills=", ".join(jd.get("skills", [])),

        job_education=", ".join(jd.get("education", [])),

        job_experience=", ".join(jd.get("experience", [])),

        similarity_score=scores.get("similarity", 0),

        final_score=scores.get("final", 0)

    )

    analysis = get_llm_response(prompt)

    return analysis