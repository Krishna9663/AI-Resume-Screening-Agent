"""
Prompt template used for Resume Screening AI Agent.
"""

PROMPT_TEMPLATE = """
You are an experienced HR Recruiter.

Analyze the following candidate based on the provided Job Description.

-------------------------------
Candidate Details
-------------------------------

Candidate Name:
{name}

Skills:
{skills}

Education:
{education}

Experience:
{experience}

-------------------------------
Job Description
-------------------------------

Required Skills:
{job_skills}

Required Education:
{job_education}

Required Experience:
{job_experience}

-------------------------------
Scores
-------------------------------

Similarity Score:
{similarity_score}%

Final Score:
{final_score}%

-------------------------------
Instructions
-------------------------------

Provide your response in the following format:

1. Candidate Summary

2. Strengths

3. Weaknesses

4. Missing Skills

5. Hiring Recommendation

6. Interview Recommendation

Keep your response professional, concise, and easy to understand.
"""