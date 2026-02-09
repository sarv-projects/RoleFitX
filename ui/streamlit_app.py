import requests
import streamlit as st

API_BASE = "http://localhost:8000"  # change after deploy


def upload_resume(file):
    response = requests.post(
        f"{API_BASE}/index-resume",
        files={"file": file},
        timeout=120
    )
    if response.status_code != 200:
        raise RuntimeError(response.json().get("detail", "Resume upload failed"))


def analyze_job(job_description):
    response = requests.post(
        f"{API_BASE}/analyze",
        json={"job_description": job_description},
        timeout=120
    )
    if response.status_code != 200:
        raise RuntimeError(response.json().get("detail", "Analysis failed"))
    return response.json()




def main():
    st.set_page_config(
        page_title="RoleFitX",
        page_icon="🧠",
        layout="wide"
    )

    st.title("RoleFitX ")
    st.caption("Helps to generate tailored cover letters, recruiter emails, and skill gap analysis")

    st.markdown("---")
    st.subheader("📄 Upload Resume")
    resume_file = st.file_uploader("Upload your resume (PDF or TXT)",type=["pdf", "txt"])
    if resume_file:
        with st.spinner("Indexing resume..."):
            try:
               upload_resume(resume_file)
               st.success("Resume indexed successfully")
            except Exception as e:
               st.error(str(e))
               st.error(str(e))


    # Job description input
    st.subheader("📄 Job Description")
    job_description = st.text_area(
        "Paste the full job description here",
        height=250,
        placeholder="e.g.  Intern role requiring  REST APIs, PostgreSQL..."
    )

    st.markdown("---")

    # Generate button
    generate = st.button("🚀 Generate Career Artifacts", use_container_width=True)

    if generate:
        if not job_description.strip():
            st.warning("Please paste a job description.")
            return

        with st.spinner("Analyzing job and tailoring content..."):
            try:
                result = analyze_job(job_description)
            except Exception as e:
                st.error(str(e))
                return

        st.success("Done")

        # Results
        tab1, tab2, tab3 = st.tabs(
            ["✉️ Cover Letter", "📧 Recruiter Email", "🧩 Skill Gaps"]
        )

        with tab1:
            st.subheader("Tailored Cover Letter")
            st.text_area(
                label="",
                value=result["cover_letter"],
                height=400
            )

        with tab2:
            st.subheader("Recruiter Outreach Email")
            st.text_area(
                label="",
                value=result["recruiter_email"],
                height=300
            )

        with tab3:
            st.subheader("Skill Gap Analysis")
            st.text_area(
                label="",
                value=result["skill_gaps"],
                height=300
            )

        st.markdown("---")
        st.caption(
            f"Retrieved resume sections: {', '.join(result['retrieved_sections'])}"
        )


if __name__ == "__main__":
    main()
