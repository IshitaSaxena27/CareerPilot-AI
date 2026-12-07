
from services.matching_service import match_jobs
from services.career_service import (
    analyze_resume,
    calculate_skill_gap,
    ats_analysis,
    generate_interview_questions
)


class CareerOrchestrator:

    @staticmethod
    def resume_review(resume_text):
        return analyze_resume(resume_text)

    @staticmethod
    def job_recommendations(user, jobs):
        return match_jobs(user, jobs)

    @staticmethod
    def skill_analysis(user_skills, required_skills):
        return calculate_skill_gap(user_skills, required_skills)

    @staticmethod
    def ats_review(resume_text, job_description):
        return ats_analysis(resume_text, job_description)

    @staticmethod
    def interview_plan(role, skills):
        return generate_interview_questions(role, skills)
