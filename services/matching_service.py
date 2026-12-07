
import math
import re

from services.resume_service import extract_skills


def _words(value):
    return {
        item.strip().lower()
        for item in re.split(r"[,;\n]", value or "")
        if item.strip()
    }


def _similarity(left, right):
    stop_words = {
        "a", "an", "and", "are", "as", "at", "be", "for",
        "from", "in", "is", "of", "on", "or", "the", "to", "with"
    }

    def frequencies(text):
        words = re.findall(r"[a-z0-9+#]+", (text or "").lower())
        result = {}

        for word in words:
            if word not in stop_words:
                result[word] = result.get(word, 0) + 1

        return result

    a = frequencies(left)
    b = frequencies(right)

    if not a or not b:
        return 0

    dot = sum(value * b.get(word, 0) for word, value in a.items())

    length_a = math.sqrt(sum(v * v for v in a.values()))
    length_b = math.sqrt(sum(v * v for v in b.values()))

    if not length_a or not length_b:
        return 0

    return dot / (length_a * length_b)


def match_jobs(user, jobs):
    profile_skills = _words(user.skills)

    profile_skills.update(
        skill.lower()
        for skill in extract_skills(user.resume_text or "")
    )

    profile = " ".join([
        user.target_role or "",
        user.skills or "",
        user.resume_text or ""
    ])

    results = []

    for job in jobs:
        required = _words(job.required_skills)

        matched = sorted(required & profile_skills)
        missing = sorted(required - profile_skills)

        skill_score = (
            len(matched) / len(required) if required else 0
        )

        role_score = (
            1 if user.target_role and
            user.target_role.lower() in (job.title or "").lower()
            else 0
        )

        location_score = (
            1 if user.preferred_location and
            user.preferred_location.lower() in
            (job.location or "").lower()
            else 0
        )

        job_text = " ".join([
            job.title or "",
            job.description or "",
            job.required_skills or ""
        ])

        text_score = _similarity(profile, job_text)

        score = (
            skill_score * 0.55
            + text_score * 0.30
            + role_score * 0.10
            + location_score * 0.05
        )

        results.append({
            "job": job,
            "score": round(min(score, 1) * 100),
            "matched": matched,
            "missing": missing
        })

    return sorted(
        results,
        key=lambda item: item["score"],
        reverse=True
    )
