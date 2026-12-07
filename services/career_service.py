from services.resume_service import extract_skills, estimate_resume_sections


def analyze_resume(text):
    skills = extract_skills(text)
    sections = estimate_resume_sections(text)

    present = sum(sections.values())
    score = round((present / len(sections)) * 100) if sections else 0

    suggestions = []
    for section, exists in sections.items():
        if not exists:
            suggestions.append(f"Consider adding a clear {section} section.")

    if len(skills) < 5:
        suggestions.append("Add relevant technical skills that you can confidently explain.")

    if len(text or "") < 500:
        suggestions.append("Your resume text looks short. Check whether all pages were extracted correctly.")

    return {
        "skills": skills,
        "sections": sections,
        "score": score,
        "suggestions": suggestions
    }


def calculate_skill_gap(user_skills, required_skills):
    user_set = {s.strip().lower() for s in (user_skills or []) if s.strip()}
    required_set = {s.strip().lower() for s in (required_skills or []) if s.strip()}

    matched = sorted(user_set & required_set)
    missing = sorted(required_set - user_set)

    percentage = round(len(matched) / len(required_set) * 100) if required_set else 0

    return {
        "matched": matched,
        "missing": missing,
        "percentage": percentage
    }


def ats_analysis(resume_text, job_description):
    resume_words = set((resume_text or "").lower().split())
    keywords = sorted({
        word.strip(".,:;()[]{}!?")
        for word in (job_description or "").lower().split()
        if len(word.strip(".,:;()[]{}!?")) > 2
    })

    matched = [word for word in keywords if word in resume_words]
    missing = [word for word in keywords if word not in resume_words]

    # Limit the keyword list to keep the analysis readable.
    keywords = keywords[:40]
    matched = [word for word in keywords if word in resume_words]
    missing = [word for word in keywords if word not in resume_words]

    score = round(len(matched) / len(keywords) * 100) if keywords else 0

    return {
        "score": score,
        "matched": matched,
        "missing": missing,
        "total": len(keywords)
    }


def generate_interview_questions(role, skills):
    role = role or "your target role"
    skills = skills or ["problem solving", "communication"]

    questions = [
        f"Tell me about yourself and why you are interested in {role}.",
        f"What do you understand about the responsibilities of a {role}?",
        "Describe a project you have worked on and explain your contribution.",
        "Tell me about a technical problem you faced and how you solved it.",
        "How do you approach learning a tool or technology you have never used?"
    ]

    for skill in skills[:5]:
        questions.append(
            f"Explain {skill} and describe how you have used it in a project."
        )

    questions.extend([
        "What are your strengths and what skill are you currently improving?",
        "How do you handle deadlines when working on multiple tasks?",
        "Why should we consider you for this role?"
    ])

    return questions