
ALIASES = {
    "py": "python",
    "python3": "python",
    "js": "javascript",
    "react.js": "react",
    "reactjs": "react",
    "nodejs": "node.js",
    "fast api": "fastapi"
}


def normalize_skill(skill):
    key = skill.strip().lower()
    return ALIASES.get(key, key)


def normalize_skills(skills):
    return {
        normalize_skill(skill)
        for skill in skills
        if skill.strip()
    }
