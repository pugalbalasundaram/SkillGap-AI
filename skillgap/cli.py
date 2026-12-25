"""CLI. Examples:
  python -m skillgap.cli --list-roles
  python -m skillgap.cli --role "GenAI Engineer" --skills "Python, RAG, SQL"
  python -m skillgap.cli --demo
"""
from __future__ import annotations
import argparse, sys
from .analyzer import analyze
from .roles import ROLES

def _print(report):
    print(f"\n🎯 {report.role}: {report.match_percent}% match")
    print(report.verdict)
    print("Matched:", ", ".join(m["skill"] for m in report.matched) or "none yet")
    if report.unrecognised: print("Unrecognised (ignored):", ", ".join(report.unrecognised))
    print(f"\nTop gaps (~{report.estimated_weeks} weeks total):")
    for g in report.gaps:
        print(f"  - {g.skill} (weight {g.weight}/5, ~{g.weeks} wks, via {', '.join(g.resources)})")
    for phase in report.roadmap:
        print(f"\n{phase['phase']} (~{phase['weeks']} weeks)")
        for s in phase["skills"]: print(f"  • {s['suggestion']}")

def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="SkillGap AI: role match + learning roadmap")
    p.add_argument("--role", default="AI/ML Engineer", choices=list(ROLES))
    p.add_argument("--skills", default="", help='comma-separated, e.g. "Python, SQL, ml"')
    p.add_argument("--list-roles", action="store_true")
    p.add_argument("--demo", action="store_true")
    args = p.parse_args(argv)
    if args.list_roles:
        for name, r in ROLES.items(): print(f"- {name}: {r['description']}")
        return 0
    if args.demo:
        _print(analyze("Python, LLMs, RAG, FastAPI, Git, SQL", "GenAI Engineer")); return 0
    _print(analyze(args.skills, args.role)); return 0

if __name__ == "__main__": sys.exit(main())
