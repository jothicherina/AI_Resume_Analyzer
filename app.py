import streamlit as st
import tempfile
import os

from resume_parser import extract_resume_text
from text_cleaner import clean_text

from skill_extractor import (
    load_skill_dictionary,
    extract_skills,
    group_skills_by_category
)

from job_matcher import (
    load_job_roles,
    calculate_match_scores
)

from roadmap_generator import (
    find_skill_gaps,
    generate_learning_roadmap
)

# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    /* Main page */
    .main {
        padding-top: 2rem;
    }

    /* Main title */
    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    /* Subtitle */
    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }

    /* Section headings */
    .section-title {
        font-size: 28px;
        font-weight: bold;
        margin-top: 25px;
        margin-bottom: 15px;
    }

    /* Job cards */
    .job-card {
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #dddddd;
        margin-bottom: 10px;
    }

    /* Skill cards */
    .skill-card {
        padding: 10px;
        border-radius: 8px;
        border: 1px solid #dddddd;
        margin-bottom: 8px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# =========================================================
# TITLE
# =========================================================

st.markdown(
    '<div class="main-title">🤖 AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Smart Resume Analysis • Skill Detection • '
    'Job Recommendation'
    '</div>',
    unsafe_allow_html=True
)

st.info(
    "📄 Upload your resume to analyze your skills, "
    "find suitable job roles, identify skill gaps, "
    "and generate a personalized learning roadmap."
)

# =========================================================
# LOAD DATA
# =========================================================

skill_dictionary = load_skill_dictionary(
    "data/skill_dictionary.csv"
)

job_roles = load_job_roles(
    "data/job_roles.csv"
)

# =========================================================
# RESUME UPLOAD
# =========================================================

st.markdown(
    '<div class="section-title">📄 Upload Your Resume</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf", "docx"]
)

# =========================================================
# MAIN APPLICATION
# =========================================================

if uploaded_file is not None:

    st.success(
        f"✅ File uploaded successfully: "
        f"{uploaded_file.name}"
    )

    # -----------------------------------------------------
    # Get file extension
    # -----------------------------------------------------

    file_extension = os.path.splitext(
        uploaded_file.name
    )[1]

    # -----------------------------------------------------
    # Temporary file path
    # -----------------------------------------------------

    temp_file_path = None


    try:

        # =================================================
        # CREATE TEMPORARY FILE
        # =================================================

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=file_extension
        ) as temp_file:

            temp_file.write(
                uploaded_file.getbuffer()
            )

            temp_file_path = temp_file.name

        # =================================================
        # STEP 1 — EXTRACT RESUME TEXT
        # =================================================

        resume_text = extract_resume_text(
            temp_file_path
        )

        # =================================================
        # STEP 2 — CLEAN RESUME TEXT
        # =================================================

        cleaned_text = clean_text(
            resume_text
        )

        # =================================================
        # STEP 3 — EXTRACT SKILLS
        # =================================================

        found_skills = extract_skills(
            cleaned_text,
            skill_dictionary
        )


        grouped_skills = group_skills_by_category(
            found_skills
        )

        # =================================================
        # STEP 4 — JOB MATCHING
        # =================================================

        results = calculate_match_scores(
            cleaned_text,
            job_roles
        )

        # =================================================
        # SUMMARY INFORMATION
        # =================================================

        best_job = results.iloc[0]["job_role"]

        best_score = float(
            results.iloc[0]["match_score"]
        )

        # Count detected skills safely
        if isinstance(found_skills, dict):

            total_skills = 0

            for value in found_skills.values():

                if isinstance(value, list):

                    total_skills += len(value)

                else:

                    total_skills += 1

        elif isinstance(found_skills, list):

            total_skills = len(found_skills)

        else:

            total_skills = 0

        # =================================================
        # SUMMARY CARDS
        # =================================================

        st.markdown(
            '<div class="section-title">📌 Resume Summary</div>',
            unsafe_allow_html=True
        )


        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "🏆 Best Job Match",
                best_job
            )


        with col2:

            st.metric(
                "📊 Best Match Score",
                f"{best_score:.2f}%"
            )


        with col3:

            st.metric(
                "🛠 Skills Detected",
                total_skills
            )

        # =================================================
        # EXTRACTED RESUME TEXT
        # =================================================

        st.markdown(
            '<div class="section-title">'
            '📄 Extracted Resume Text'
            '</div>',
            unsafe_allow_html=True
        )


        with st.expander(
            "Click here to view the complete resume text"
        ):

            st.text_area(
                "Resume Content",
                resume_text,
                height=350
            )

        # =================================================
        # SKILLS FOUND
        # =================================================

        st.markdown(
            '<div class="section-title">'
            '🛠 Skills Found'
            '</div>',
            unsafe_allow_html=True
        )


        if grouped_skills:

            for category, skills in grouped_skills.items():

                st.write(
                    f"### 📌 {category}"
                )


                if isinstance(skills, list):

                    for skill in skills:

                        st.write(
                            f"✓ {skill}"
                        )

                else:

                    st.write(
                        f"✓ {skills}"
                    )

        else:

            st.warning(
                "No skills were detected in this resume."
            )

        # =================================================
        # JOB MATCH SCORES
        # =================================================

        st.markdown(
            '<div class="section-title">'
            '📊 Job Match Scores'
            '</div>',
            unsafe_allow_html=True
        )


        for _, row in results.iterrows():

            job_name = row["job_role"]

            score = float(
                row["match_score"]
            )


            st.write(
                f"**{job_name}** — "
                f"{score:.2f}%"
            )


            progress_value = max(
                0,
                min(
                    int(score),
                    100
                )
            )


            st.progress(
                progress_value
            )

        # =================================================
        # MATCH SCORE CHART
        # =================================================

        st.write("### 📈 Match Score Overview")


        chart_data = results[
            ["job_role", "match_score"]
        ].copy()


        chart_data = chart_data.set_index(
            "job_role"
        )


        st.bar_chart(
            chart_data
        )

        # =================================================
        # TOP 3 JOB RECOMMENDATIONS
        # =================================================

        st.markdown(
            '<div class="section-title">'
            '🏆 Top 3 Recommended Jobs'
            '</div>',
            unsafe_allow_html=True
        )


        top_three = results.head(3)


        for index, (_, row) in enumerate(
            top_three.iterrows(),
            start=1
        ):

            job_name = row["job_role"]

            score = float(
                row["match_score"]
            )


            st.write(
                f"### 🥇 {index}. {job_name}"
            )


            progress_value = max(
                0,
                min(
                    int(score),
                    100
                )
            )


            st.progress(
                progress_value
            )


            st.write(
                f"Match Score: "
                f"{score:.2f}%"
            )

        # =================================================
        # TARGET JOB ROLE
        # =================================================

        st.markdown(
            '<div class="section-title">'
            '🎯 Select Your Target Job Role'
            '</div>',
            unsafe_allow_html=True
        )


        role_list = job_roles[
            "job_role"
        ].tolist()


        selected_role = st.selectbox(
            "Choose a job role:",
            role_list
        )

        # =================================================
        # FIND SELECTED JOB
        # =================================================

        selected_job = job_roles[
            job_roles["job_role"] == selected_role
        ]


        if not selected_job.empty:

            # =================================================
            # REQUIRED SKILLS
            # =================================================

            required_skills_data = selected_job.iloc[0][
                "required_skills"
            ]


            required_skills = []


            if isinstance(
                required_skills_data,
                str
            ):

                required_skills = [
                    skill.strip()
                    for skill in
                    required_skills_data.split(",")
                    if skill.strip()
                ]


            elif isinstance(
                required_skills_data,
                list
            ):

                for skill in required_skills_data:

                    if isinstance(
                        skill,
                        dict
                    ):

                        for value in skill.values():

                            if isinstance(
                                value,
                                str
                            ):

                                required_skills.append(
                                    value.strip()
                                )

                                break

                    else:

                        required_skills.append(
                            str(skill).strip()
                        )


            else:

                required_skills = [
                    str(
                        required_skills_data
                    ).strip()
                ]


            required_skills = [
                skill
                for skill in required_skills
                if skill
            ]

            # =================================================
            # CONVERT RESUME SKILLS TO STRINGS
            # =================================================

            def collect_skill_names(data):

                collected = []


                if isinstance(
                    data,
                    str
                ):

                    if data.strip():

                        collected.append(
                            data.strip()
                        )


                elif isinstance(
                    data,
                    list
                ):

                    for item in data:

                        collected.extend(
                            collect_skill_names(item)
                        )


                elif isinstance(
                    data,
                    dict
                ):

                    for value in data.values():

                        collected.extend(
                            collect_skill_names(value)
                        )


                return collected


            resume_skill_names = collect_skill_names(
                found_skills
            )


            resume_skill_names = [
                skill
                for skill in resume_skill_names
                if skill
            ]


            # Remove duplicate skills
            resume_skill_names = list(
                dict.fromkeys(
                    resume_skill_names
                )
            )

            # =================================================
            # SKILL GAP ANALYSIS
            # =================================================

            skills_found, missing_skills = find_skill_gaps(
                resume_skill_names,
                required_skills
            )

            # =================================================
            # SKILL GAP DISPLAY
            # =================================================

            st.markdown(
                '<div class="section-title">'
                '🔍 Skill Gap Analysis'
                '</div>',
                unsafe_allow_html=True
            )


            gap_col1, gap_col2 = st.columns(2)

            # -------------------------------------------------
            # SKILLS YOU HAVE
            # -------------------------------------------------

            with gap_col1:

                st.success(
                    "### ✅ Skills You Have"
                )


                if skills_found:

                    for skill in skills_found:

                        st.write(
                            f"✓ {skill}"
                        )

                else:

                    st.info(
                        "No matching skills found."
                    )

            # -------------------------------------------------
            # MISSING SKILLS
            # -------------------------------------------------

            with gap_col2:

                if missing_skills:

                    st.error(
                        "### ❌ Missing Skills"
                    )


                    for skill in missing_skills:

                        st.write(
                            f"✗ {skill}"
                        )

                else:

                    st.success(
                        "🎉 You have all the required skills!"
                    )

            # =================================================
            # LEARNING ROADMAP
            # =================================================

            st.markdown(
                '<div class="section-title">'
                '📚 Personalized Learning Roadmap'
                '</div>',
                unsafe_allow_html=True
            )


            roadmap = generate_learning_roadmap(
                missing_skills
            )


            if roadmap:

                for number, item in enumerate(
                    roadmap,
                    start=1
                ):

                    st.write(
                        f"📌 **Step {number}:** {item}"
                    )

            else:

                st.success(
                    "🎉 No additional learning is required!"
                )

        # =================================================
        # PROJECT FOOTER
        # =================================================

        st.divider()

        st.caption(
            "🤖 AI Resume Analyzer | "
            "Resume Analysis • Skill Detection • "
            "Job Recommendation • Skill Gap Analysis"
        )

    # =====================================================
    # ERROR HANDLING
    # =====================================================

    except Exception as e:

        st.error(
            f"❌ Error while analyzing the resume: {e}"
        )

    # =====================================================
    # DELETE TEMPORARY FILE
    # =====================================================

    finally:

        if (
            temp_file_path is not None
            and os.path.exists(temp_file_path)
        ):

            os.remove(
                temp_file_path
            )