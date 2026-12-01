
RESOURCES = {
    "python": {
        "resource": "Python Official Tutorial",
        "url": "https://docs.python.org/3/tutorial/",
        "task": "Build a Python mini project",
        "level": "Beginner"
    },

    "fastapi": {
        "resource": "FastAPI Tutorial",
        "url": "https://fastapi.tiangolo.com/tutorial/",
        "task": "Build a REST API using FastAPI",
        "level": "Beginner"
    },

    "sql": {
        "resource": "SQLBolt",
        "url": "https://sqlbolt.com/",
        "task": "Practice SQL queries",
        "level": "Beginner"
    },

    "react": {
        "resource": "React Official Learn",
        "url": "https://react.dev/learn",
        "task": "Build a React dashboard",
        "level": "Beginner"
    },

    "docker": {
        "resource": "Docker Getting Started",
        "url": "https://docs.docker.com/get-started/",
        "task": "Run your application using Docker",
        "level": "Beginner"
    },

    "javascript": {
        "resource": "JavaScript MDN Guide",
        "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide",
        "task": "Build a JavaScript application",
        "level": "Beginner"
    },

    "html": {
        "resource": "MDN HTML Guide",
        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content",
        "task": "Create a personal portfolio page",
        "level": "Beginner"
    },

    "css": {
        "resource": "MDN CSS Guide",
        "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics",
        "task": "Design a responsive webpage",
        "level": "Beginner"
    },

    "git": {
        "resource": "Git Documentation",
        "url": "https://git-scm.com/doc",
        "task": "Upload a project to GitHub",
        "level": "Beginner"
    }
}


def recommend_learning(missing_skills):

    result = []

    for skill in missing_skills:

        key = skill.strip().lower()

        if key in RESOURCES:

            result.append({
                "skill": skill,
                **RESOURCES[key]
            })

        else:

            result.append({
                "skill": skill,
                "resource": "Search official documentation",
                "url": "https://www.google.com/search?q=" + skill.replace(" ", "+") + "+official+tutorial",
                "task": "Learn the basics and build a small practical project",
                "level": "Beginner"
            })

    return result
