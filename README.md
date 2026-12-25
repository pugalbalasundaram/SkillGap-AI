# 🎯 SkillGap-AI

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)
![Tests](https://img.shields.io/badge/tests-unittest-orange)

**Know exactly how far you are from your target role — and what to learn next, in what order.**

Pick a target role, tick (or type) your current skills, and SkillGap AI returns a
**weighted match %**, a **prioritised gap report**, a **category breakdown**, and a
**phased learning roadmap** with time estimates and resource types per skill.
Pure Python standard library — no API key, no pip installs.

## 🎯 Problem Statement

Job descriptions list 15+ skills with no sense of priority: is Docker as important
as Python for an AI/ML role? What should a fresher learn first, and how long will it
take? SkillGap AI encodes roles as **weighted skill sets** (weight 1–5) plus per-skill
difficulty and learning-time metadata, then turns the difference between "you" and
"the role" into a concrete, ordered plan instead of a vague to-do list.

## ✨ Features

- 🗂 **Built-in role library** — AI/ML Engineer, Forward Deployed Engineer, GenAI Engineer, Data Scientist, Backend Developer, MLOps Engineer
- ⚖️ **Weighted match %** — core skills count more than nice-to-haves, with a plain-English verdict
- 🔍 **Gap report** — missing skills ranked by priority (importance, difficulty, time-to-learn)
- 🗺 **Phased roadmap** — Foundations → Core Role Skills → Advanced, each phase with week estimates and resource types (docs / course / project / practice / book)
- 📊 **Category breakdown** — see whether you're weak in AI/ML, Data, DevOps, or Soft Skills
- ⌨️ **Forgiving input** — aliases like `ml`, `sklearn`, `aws`, `dsa` are normalised automatically; unknown skills are reported, not silently dropped
- 🌐 **Web UI + JSON API** via `http.server`, plus a **CLI**; 🧪 unit-tested with `unittest`

## 🛠 Tech Stack

| Layer | Choice |
|---|---|
| Language | Python 3.10+ (standard library only) |
| Data model | Weighted role library + skill catalog (category, difficulty, weeks, resources) |
| Scoring | Weighted coverage, priority ranking, phased roadmap generation |
| Web | `http.server` (ThreadingHTTPServer) + vanilla HTML/JS |
| Tests | `unittest` |

## 🏗 Architecture

```mermaid
flowchart LR
    A[User skills<br/>chips / free text / CLI] --> B[analyzer.py<br/>normalise aliases]
    C[roles.py<br/>role library + skill catalog] --> D[Weighted match %]
    B --> D
    D --> E[Gap ranking<br/>priority score]
    E --> F[Phased roadmap<br/>foundations → core → advanced]
    F --> G[Web UI / JSON API<br/>server.py]
    F --> H[CLI report<br/>cli.py]
```

## 🚀 Setup & Run

No installation needed — just Python 3.10+.

```bash
git clone https://github.com/pugalbalasundaram/SkillGap-AI.git
cd SkillGap-AI

# 1) CLI demo
python -m skillgap.cli --demo

# 2) Analyse yourself (aliases like ml / sklearn / aws work)
python -m skillgap.cli --role "Forward Deployed Engineer" --skills "Python, SQL, RAG, Git"

# 3) See all roles
python -m skillgap.cli --list-roles

# 4) Web UI (then open http://127.0.0.1:8001)
python -m skillgap.server --port 8001

# 5) Run the tests
python -m unittest discover -s tests -v
```

### JSON API

```bash
curl http://127.0.0.1:8001/api/roles
curl -X POST http://127.0.0.1:8001/api/analyze -H "Content-Type: application/json" \
  -d '{"role": "GenAI Engineer", "skills": ["Python", "RAG", "SQL"]}'
```

### Use as a library

```python
from skillgap import analyze
report = analyze("Python, SQL, ml", "AI/ML Engineer")
print(report.match_percent, [g.skill for g in report.gaps[:3]])
```

## 📁 Project Structure

```
SkillGap-AI/
├── skillgap/
│   ├── roles.py      # role library, skill catalog, aliases
│   ├── analyzer.py   # normalisation, weighted match, gaps, roadmap
│   ├── server.py     # web UI + JSON API (http.server)
│   └── cli.py        # demo / analyse / list-roles CLI
├── tests/            # unittest suite
├── README.md
└── LICENSE
```

## 🔮 Future Scope

- Parse a real job description / resume (PDF) and extract skills automatically with NLP
- Skill proficiency levels (beginner → expert) instead of binary have / don't-have
- Live course/project links per skill and progress tracking over time
- More roles (Frontend, Data Engineer, Product Manager) and community-contributed role packs

## 👤 Author

**Pugal Balasundaram** — AI/ML Engineer (LLMs, RAG, NLP, Python)
GitHub: [github.com/pugalbalasundaram](https://github.com/pugalbalasundaram)

## 📄 License

MIT © 2026 Pugal Balasundaram — see [LICENSE](LICENSE).
