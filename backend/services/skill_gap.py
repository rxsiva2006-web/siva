
from services.job_parser import normalize_skills


def analyze_skill_gap(candidate_skills, jobs):

    candidate = normalize_skills(candidate_skills)

    required = set()
    preferred = set()

    for job in jobs:

        required.update(
            normalize_skills(job["required_skills"])
        )

        preferred.update(
            normalize_skills(job["preferred_skills"])
        )

    existing = candidate & required

    missing = required - candidate

    preferred_missing = preferred - candidate

    return {
        "existing_skills": sorted(existing),

        "missing_skills": sorted(missing),

        "preferred_missing_skills": sorted(
            preferred_missing
        ),

        "priority_gaps": sorted(missing)
    }
