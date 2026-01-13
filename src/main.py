from parser import parse_input, normalize_text

def load_documents(resume_path: str, jd_path: str):
    resume_text = normalize_text(parse_input(resume_path))
    jd_text = normalize_text(parse_input(jd_path))
    return resume_text, jd_text

if __name__ == "__main__":
    resume, job_description = load_documents(
        "data/sample_resume.txt",
        "data/sample_job_description.txt"
    )

    print("Resume Text:\n", resume[:500])
    print("\nJob Description Text:\n", job_description[:500])