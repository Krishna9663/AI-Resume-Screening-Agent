import streamlit as st

from export.exporter import (
    export_to_csv,
    export_to_json
)

from parser.resume_parser import extract_text

from extractor.resume_extractor import extract_resume_details

from extractor.jd_extractor import extract_jd_details

from embedding.similarity import calculate_similarity

from embedding.scorer import calculate_education_score, calculate_experience_score, calculate_final_score, calculate_skill_score

from ranking.ranking import rank_candidates

from llm.analyzer import analyze_candidate

from logger import logger


st.title("🤖 AI Resume Screening Agent")

st.write(
    "Upload resumes and a job description to analyze candidates using AI."
)

st.divider()

st.header("Upload Files")




# Resume Upload
st.subheader("📄 Upload Resume(s)")

uploaded_resumes = st.file_uploader(
    "Choose Resume Files",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if uploaded_resumes:

    st.success(
        f"{len(uploaded_resumes)} resume(s) uploaded successfully!"
    )

    st.write("Uploaded Resume Files:")

    for resume in uploaded_resumes:

        st.write(f"• {resume.name}")





# Job Description Upload
st.subheader("📋 Upload Job Description")

uploaded_jd = st.file_uploader(
    "Choose Job Description",
    type=["pdf", "docx", "txt"]
)

if uploaded_jd:

    st.success("Job Description uploaded successfully!")

    st.write(f"📄 {uploaded_jd.name}")



# Analyze Button
analyze_button = st.button("🚀 Analyze Candidates")

if analyze_button:

    if not uploaded_resumes:
        st.error("Please upload at least one resume.")

    elif not uploaded_jd:
        st.error("Please upload a Job Description.")

    else:

        try:

            logger.info("Candidate analysis started.")

            with st.status("Starting analysis...", expanded=True) as status:

                results = []

                # ===============================
                # Read Job Description
                # ===============================
                st.write("📄 Reading Job Description...")

                jd_text = extract_text(uploaded_jd)

                st.write("🧠 Extracting Job Description...")

                jd_details = extract_jd_details(jd_text)

                # ===============================
                # Process Each Resume
                # ===============================

                for resume in uploaded_resumes:

                    st.write(f"📄 Processing {resume.name}...")

                    # Read Resume
                    try:

                        resume_text = extract_text(resume)

                    except Exception:

                        logger.error(
                            f"Failed to read {resume.name}"
                        )

                        st.error(
                            f"❌ Unable to read {resume.name}"
                        )

                        continue

                    # Empty Resume Check
                    if not resume_text.strip():

                        st.warning(
                            f"⚠️ {resume.name} is empty or contains no readable text."
                        )

                        continue

                    # Extract Resume Details
                    st.write("🧠 Extracting Resume Information...")

                    candidate = extract_resume_details(
                        resume_text
                    )

                    # Calculate Similarity
                    st.write("📊 Calculating ATS Score...")

                    similarity = calculate_similarity(
                        resume_text,
                        jd_text
                    )

                    skill_score = calculate_skill_score(
                        candidate.get("skills", []),
                        jd_details.get("skills", [])
                    )

                    experience_score = calculate_experience_score(
                        candidate.get("experience", []),
                        jd_details.get("experience", [])
                    )

                    education_score = calculate_education_score(
                        candidate.get("education", []),
                        jd_details.get("education", [])
                    )

                    final_score = calculate_final_score(
                        similarity,
                        skill_score,
                        experience_score,
                        education_score
                    )

                    scores = {
                        "similarity": similarity,
                        "skill": skill_score,
                        "experience": experience_score,
                        "education": education_score,
                        "final": final_score
                    }

                    # AI Analysis
                    st.write("🤖 Generating AI Analysis...")

                    try:

                        analysis = analyze_candidate(
                            candidate,
                            jd_details,
                            scores
                        )

                    except Exception:

                        logger.error(
                            "Groq AI analysis failed."
                        )

                        analysis = (
                            "⚠️ AI analysis is currently unavailable."
                        )

                    # Store Result
                    results.append({

                        "name": candidate.get(
                            "name",
                            "Unknown"
                        ),

                        "similarity": float(similarity),

                        "final_score": float(final_score),

                        "analysis": analysis

                    })

                # ===============================
                # No Valid Resume
                # ===============================

                if not results:

                    st.warning(
                        "⚠️ No valid resumes were available for analysis."
                    )

                    st.stop()

                # ===============================
                # Ranking
                # ===============================

                ranked_results = rank_candidates(results)

                status.update(
                    label="✅ Analysis Completed",
                    state="complete"
                )

            logger.info("Candidate analysis completed.")

            # ====================================
            # Display Results
            # ====================================

            st.success("Analysis completed successfully!")

            st.header("📊 Candidate Ranking")

            total_candidates = len(ranked_results)
            best_candidate = ranked_results[0]["name"]

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "👥 Total Candidates",
                    total_candidates
                )

            with col2:
                st.metric(
                    "🎯 Best Match",
                    best_candidate
                )

            # ====================================
            # Candidate Cards
            # ====================================

            for candidate in ranked_results:

                st.subheader(
                    f"🏆 Rank #{candidate['rank']}"
                )

                left, right = st.columns([2, 1])

                with left:

                    st.write(
                        f"### 👤 {candidate['name']}"
                    )

                    with st.expander(
                        "🤖 AI Analysis",
                        expanded=True
                    ):
                        st.write(candidate["analysis"])

                with right:

                    score = candidate["final_score"]

                    if score >= 80:

                        st.success(
                            f"🟢 ATS Score : {score:.2f}%"
                        )

                    elif score >= 60:

                        st.warning(
                            f"🟠 ATS Score : {score:.2f}%"
                        )

                    else:

                        st.error(
                            f"🔴 ATS Score : {score:.2f}%"
                        )

                    st.write("#### ATS Score")

                    st.progress(
                        min(int(score), 100)
                    )

                    st.write(
                        f"{score:.2f}%"
                    )

                    st.write("#### Similarity")

                    similarity_percent = candidate["similarity"]

                    st.progress(
                        min(int(similarity_percent), 100)
                    )

                    st.write(
                        f"{similarity_percent:.2f}%"
                    )

                st.divider()

            # ====================================
            # Export
            # ====================================

            st.header("📥 Export Results")

            csv_file = export_to_csv(ranked_results)

            st.download_button(
                label="⬇ Download CSV",
                data=csv_file,
                file_name="candidate_ranking.csv",
                mime="text/csv"
            )

            json_file = export_to_json(ranked_results)

            st.download_button(
                label="⬇ Download JSON",
                data=json_file,
                file_name="candidate_ranking.json",
                mime="application/json"
            )

        except Exception as e:

            logger.error(
                f"Unexpected Error: {e}"
            )

            st.error(
                "❌ Something went wrong while analyzing candidates."
            )

            st.exception(e)      
            