
from services.job_parser import normalize_skills


def match_job(candidate_skills, job):

    candidate = normalize_skills(candidate_skills)

    required = normalize_skills(job["required_skills"])

    preferred = normalize_skills(job["preferred_skills"])

    matched = candidate & required

    missing = required - candidate

    preferred_matched = candidate & preferred

    required_score = (
        len(matched) / len(required) * 80
        if required else 80
    )

    preferred_score = (
        len(preferred_matched) / len(preferred) * 20
        if preferred else 20
    )

    total_score = round(
        required_score + preferred_score, 2
    )

    return {
        "job_id": job["job_id"],
        "job_title": job["title"],
        "company": job["company"],
        "match_score": total_score,
        "required_score": round(required_score, 2),
        "preferred_score": round(preferred_score, 2),
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "preferred_matched": sorted(preferred_matched),
        "reasons": [
            f"{skill} is matched"
            for skill in sorted(matched)
        ] + [
            f"{skill} is missing"
            for skill in sorted(missing)
        ]
    }

from services.job_parser import normalize_skills


def match_job(candidate_skills, job):

    candidate = normalize_skills(candidate_skills)

    required = normalize_skills(job["required_skills"])

    preferred = normalize_skills(job["preferred_skills"])

    matched = candidate & required

    missing = required - candidate

    preferred_matched = candidate & preferred

    required_score = (
        len(matched) / len(required) * 80
        if required else 80
    )

    preferred_score = (
        len(preferred_matched) / len(preferred) * 20
        if preferred else 20
    )

    total_score = round(
        required_score + preferred_score, 2
    )

    return {
        "job_id": job["job_id"],
        "job_title": job["title"],
        "company": job["company"],
        "match_score": total_score,
        "required_score": round(required_score, 2),
        "preferred_score": round(preferred_score, 2),
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "preferred_matched": sorted(preferred_matched),
        "reasons": [
            f"{skill} is matched"
            for skill in sorted(matched)
        ] + [
            f"{skill} is missing"
            for skill in sorted(missing)
        ]
    }

from services.job_parser import normalize_skills


def match_job(candidate_skills, job):

    candidate = normalize_skills(candidate_skills)

    required = normalize_skills(job["required_skills"])

    preferred = normalize_skills(job["preferred_skills"])

    matched = candidate & required

    missing = required - candidate

    preferred_matched = candidate & preferred

    required_score = (
        len(matched) / len(required) * 80
        if required else 80
    )

    preferred_score = (
        len(preferred_matched) / len(preferred) * 20
        if preferred else 20
    )

    total_score = round(
        required_score + preferred_score, 2
    )

    return {
        "job_id": job["job_id"],
        "job_title": job["title"],
        "company": job["company"],
        "match_score": total_score,
        "required_score": round(required_score, 2),
        "preferred_score": round(preferred_score, 2),
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "preferred_matched": sorted(preferred_matched),
        "reasons": [
            f"{skill} is matched"
            for skill in sorted(matched)
        ] + [
            f"{skill} is missing"
            for skill in sorted(missing)
        ]
    }
