"""Built-in role library: required skills, weights, and learning metadata.

Weight = importance for the role (1-5). Each skill also carries a category,
difficulty (1-3), estimated weeks to learn to a job-ready level, and the
resource *types* that work best for it (docs, courses, projects...).
"""
from __future__ import annotations

# skill -> (category, difficulty 1-3, weeks, [resource types])
SKILL_CATALOG: dict[str, dict] = {}
def _s(name, category, difficulty, weeks, resources):
    SKILL_CATALOG[name] = {"category": category, "difficulty": difficulty,
                           "weeks": weeks, "resources": resources}

DOCS, COURSE, PROJECT, PRACTICE, BOOK = "official docs", "online course", "hands-on project", "practice platform", "book"
_s("Python", "Programming", 1, 4, [COURSE, PRACTICE, PROJECT])
_s("SQL", "Data", 1, 3, [COURSE, PRACTICE])
_s("Git & GitHub", "Tools", 1, 1, [DOCS, PRACTICE])
_s("Linux & CLI", "Tools", 1, 2, [COURSE, PRACTICE])
_s("Data Structures & Algorithms", "Programming", 2, 8, [PRACTICE, BOOK])
_s("REST APIs", "Backend", 1, 2, [DOCS, PROJECT])
_s("FastAPI", "Backend", 2, 2, [DOCS, PROJECT])
_s("Docker", "DevOps", 2, 2, [DOCS, PROJECT])
_s("Cloud (AWS/GCP/Azure)", "DevOps", 2, 4, [COURSE, PROJECT])
_s("CI/CD", "DevOps", 2, 2, [DOCS, PROJECT])
_s("Machine Learning", "AI/ML", 2, 8, [COURSE, PROJECT, BOOK])
_s("Deep Learning", "AI/ML", 3, 8, [COURSE, PROJECT])
_s("PyTorch", "AI/ML", 3, 5, [DOCS, COURSE, PROJECT])
_s("scikit-learn", "AI/ML", 2, 3, [DOCS, PROJECT])
_s("NLP", "AI/ML", 3, 6, [COURSE, PROJECT])
_s("LLMs & Prompt Engineering", "GenAI", 2, 3, [DOCS, PROJECT])
_s("RAG", "GenAI", 3, 4, [DOCS, PROJECT])
_s("Vector Databases", "GenAI", 2, 2, [DOCS, PROJECT])
_s("LangChain / LlamaIndex", "GenAI", 2, 3, [DOCS, PROJECT])
_s("AI Agents", "GenAI", 3, 4, [DOCS, PROJECT])
_s("MLOps", "AI/ML", 3, 5, [COURSE, PROJECT])
_s("Statistics", "Data", 2, 6, [COURSE, BOOK])
_s("Pandas & NumPy", "Data", 1, 3, [DOCS, PRACTICE, PROJECT])
_s("Data Visualisation", "Data", 1, 2, [DOCS, PROJECT])
_s("A/B Testing", "Data", 2, 3, [COURSE, BOOK])
_s("System Design", "Engineering", 3, 6, [BOOK, PRACTICE])
_s("Testing & Debugging", "Engineering", 1, 2, [DOCS, PRACTICE])
_s("Communication & Stakeholders", "Soft Skills", 1, 2, [PROJECT, BOOK])
_s("Problem Solving / Product Thinking", "Soft Skills", 2, 3, [PROJECT, BOOK])
_s("JavaScript / TypeScript", "Programming", 2, 5, [COURSE, PROJECT])
_s("Databases (PostgreSQL)", "Backend", 2, 3, [DOCS, PROJECT])
_s("Model Evaluation", "AI/ML", 2, 3, [DOCS, PROJECT])

ALIASES = {
    "ml": "Machine Learning", "machine-learning": "Machine Learning",
    "dl": "Deep Learning", "genai": "LLMs & Prompt Engineering",
    "generative ai": "LLMs & Prompt Engineering", "llm": "LLMs & Prompt Engineering",
    "llms": "LLMs & Prompt Engineering", "prompt engineering": "LLMs & Prompt Engineering",
    "retrieval augmented generation": "RAG", "git": "Git & GitHub", "github": "Git & GitHub",
    "aws": "Cloud (AWS/GCP/Azure)", "gcp": "Cloud (AWS/GCP/Azure)", "azure": "Cloud (AWS/GCP/Azure)",
    "cloud": "Cloud (AWS/GCP/Azure)", "pandas": "Pandas & NumPy", "numpy": "Pandas & NumPy",
    "sklearn": "scikit-learn", "scikit learn": "scikit-learn", "dsa": "Data Structures & Algorithms",
    "algorithms": "Data Structures & Algorithms", "js": "JavaScript / TypeScript",
    "javascript": "JavaScript / TypeScript", "typescript": "JavaScript / TypeScript",
    "postgres": "Databases (PostgreSQL)", "postgresql": "Databases (PostgreSQL)",
    "api": "REST APIs", "apis": "REST APIs", "rest": "REST APIs",
    "langchain": "LangChain / LlamaIndex", "llamaindex": "LangChain / LlamaIndex",
    "agents": "AI Agents", "vector db": "Vector Databases", "linux": "Linux & CLI",
    "communication": "Communication & Stakeholders",
}

# role -> {skill: weight 1-5}
ROLES: dict[str, dict] = {
    "AI/ML Engineer": {"description": "Builds and ships machine-learning models and AI features.",
        "skills": {"Python": 5, "Machine Learning": 5, "Deep Learning": 4, "PyTorch": 4,
                   "scikit-learn": 4, "SQL": 3, "Pandas & NumPy": 4, "Statistics": 3,
                   "Model Evaluation": 4, "MLOps": 3, "Docker": 3, "Git & GitHub": 3,
                   "REST APIs": 3, "Cloud (AWS/GCP/Azure)": 3, "Data Structures & Algorithms": 3}},
    "Forward Deployed Engineer": {"description": "Embeds with customers to build and deploy AI solutions fast.",
        "skills": {"Python": 5, "LLMs & Prompt Engineering": 5, "RAG": 4, "REST APIs": 5,
                   "FastAPI": 4, "SQL": 4, "Cloud (AWS/GCP/Azure)": 4, "Docker": 3,
                   "Communication & Stakeholders": 5, "Problem Solving / Product Thinking": 5,
                   "JavaScript / TypeScript": 3, "Git & GitHub": 3, "Linux & CLI": 3,
                   "System Design": 3, "AI Agents": 3}},
    "GenAI Engineer": {"description": "Builds LLM applications: RAG, agents, and evaluation.",
        "skills": {"Python": 5, "LLMs & Prompt Engineering": 5, "RAG": 5, "Vector Databases": 4,
                   "LangChain / LlamaIndex": 4, "AI Agents": 4, "NLP": 4, "FastAPI": 4,
                   "Model Evaluation": 4, "Docker": 3, "Cloud (AWS/GCP/Azure)": 3,
                   "Machine Learning": 3, "Git & GitHub": 3, "REST APIs": 3}},
    "Data Scientist": {"description": "Turns data into decisions with statistics and ML.",
        "skills": {"Python": 5, "SQL": 5, "Statistics": 5, "Pandas & NumPy": 5,
                   "Machine Learning": 4, "scikit-learn": 4, "Data Visualisation": 4,
                   "A/B Testing": 4, "Communication & Stakeholders": 4, "Git & GitHub": 2,
                   "Deep Learning": 2, "Cloud (AWS/GCP/Azure)": 2}},
    "Backend Developer": {"description": "Designs APIs, databases, and reliable services.",
        "skills": {"Python": 4, "REST APIs": 5, "Databases (PostgreSQL)": 5, "SQL": 4,
                   "Docker": 4, "Git & GitHub": 4, "Linux & CLI": 4, "System Design": 4,
                   "Data Structures & Algorithms": 4, "Testing & Debugging": 4,
                   "CI/CD": 3, "Cloud (AWS/GCP/Azure)": 3, "FastAPI": 3}},
    "MLOps Engineer": {"description": "Productionises ML: pipelines, serving, monitoring.",
        "skills": {"Python": 5, "Docker": 5, "Cloud (AWS/GCP/Azure)": 5, "CI/CD": 5,
                   "MLOps": 5, "Linux & CLI": 4, "Machine Learning": 3, "Git & GitHub": 4,
                   "REST APIs": 3, "SQL": 3, "System Design": 4, "Testing & Debugging": 3}},
}

def list_roles() -> list[dict]:
    return [{"name": name, "description": r["description"],
             "skills": [{"skill": s, "weight": w, **SKILL_CATALOG[s]}
                        for s, w in sorted(r["skills"].items(), key=lambda kv: -kv[1])]}
            for name, r in ROLES.items()]

def all_skills() -> list[str]:
    return sorted(SKILL_CATALOG)
