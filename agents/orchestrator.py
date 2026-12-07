from services.matching_service import match_jobs

def profile_agent(profile_text):
    return {"profile_text": (profile_text or "").strip()}

def matching_agent(profile, target_role, jobs):
    return match_jobs(profile["profile_text"], target_role, "", jobs)

def skill_gap_agent(matches):
    counts = {}
    for item in matches[:3]:
        for skill in item["missing"]:
            counts[skill] = counts.get(skill, 0) + 1
    return sorted(counts.items(), key=lambda pair: pair[1], reverse=True)

def run_career_analysis(profile_text, target_role, jobs):
    profile = profile_agent(profile_text)
    matches = matching_agent(profile, target_role, jobs)
    return {"top_matches": matches[:5], "skill_gaps": skill_gap_agent(matches)}
