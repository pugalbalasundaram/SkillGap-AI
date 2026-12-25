"""Skill-gap analysis: weighted match %, gaps, and a phased roadmap."""
from __future__ import annotations
from dataclasses import dataclass, field
from .roles import ALIASES, ROLES, SKILL_CATALOG

def normalize_skill(raw: str) -> str | None:
    """Map free-text input ('ml', 'sklearn', 'python') to a catalog skill."""
    key = " ".join((raw or "").strip().lower().split())
    if not key: return None
    if key in ALIASES: return ALIASES[key]
    for name in SKILL_CATALOG:
        if name.lower() == key: return name
    return None

def parse_skills(items) -> tuple[list[str], list[str]]:
    """Accept a comma string or list; return (recognised, unrecognised)."""
    if isinstance(items, str): items = items.split(",")
    known, unknown = [], []
    for item in items or []:
        norm = normalize_skill(str(item))
        if norm and norm not in known: known.append(norm)
        elif str(item).strip() and not norm: unknown.append(str(item).strip())
    return known, unknown

@dataclass
class Gap:
    skill: str; weight: int; category: str; difficulty: int
    weeks: int; resources: list[str]; priority: float
    def to_dict(self): return {**self.__dict__, "priority": round(self.priority, 2)}

@dataclass
class Report:
    role: str; match_percent: float; verdict: str
    matched: list[dict]; gaps: list[Gap]; roadmap: list[dict]
    category_breakdown: list[dict]; estimated_weeks: int
    extra_skills: list[str] = field(default_factory=list)
    unrecognised: list[str] = field(default_factory=list)
    def to_dict(self):
        return {"role": self.role, "match_percent": self.match_percent, "verdict": self.verdict,
                "matched": self.matched, "gaps": [g.to_dict() for g in self.gaps],
                "roadmap": self.roadmap, "category_breakdown": self.category_breakdown,
                "estimated_weeks": self.estimated_weeks, "extra_skills": self.extra_skills,
                "unrecognised": self.unrecognised}

def _verdict(pct: float) -> str:
    if pct >= 85: return "Job-ready — polish and apply with confidence."
    if pct >= 65: return "Strong match — close the top gaps and start applying."
    if pct >= 40: return "Getting there — a focused roadmap will make you competitive."
    return "Early stage — build the foundations first, then specialise."

def analyze(skills, role: str) -> Report:
    if role not in ROLES:
        raise ValueError(f"Unknown role '{role}'. Choose one of: {', '.join(ROLES)}")
    known, unknown = parse_skills(skills)
    required: dict[str, int] = ROLES[role]["skills"]
    total_weight = sum(required.values())
    matched_weight = sum(w for s, w in required.items() if s in known)
    pct = round(100 * matched_weight / total_weight, 1) if total_weight else 0.0
    matched = [{"skill": s, "weight": w} for s, w in
               sorted(required.items(), key=lambda kv: -kv[1]) if s in known]
    gaps = []
    for skill, weight in required.items():
        if skill in known: continue
        meta = SKILL_CATALOG[skill]
        # Priority: importance first, quicker wins slightly boosted.
        priority = weight * 2 - meta["difficulty"] * 0.5 - meta["weeks"] * 0.05
        gaps.append(Gap(skill, weight, meta["category"], meta["difficulty"],
                        meta["weeks"], meta["resources"], priority))
    gaps.sort(key=lambda g: -g.priority)
    # Phases: 1 foundations (difficulty 1), 2 core (high weight), 3 advanced.
    phases = [("Phase 1 — Foundations", []), ("Phase 2 — Core Role Skills", []),
              ("Phase 3 — Advanced & Differentiators", [])]
    for gap in gaps:
        idx = 0 if gap.difficulty == 1 else (1 if gap.weight >= 4 else 2)
        phases[idx][1].append(gap)
    roadmap = [{"phase": name, "weeks": sum(g.weeks for g in items),
                "skills": [{"skill": g.skill, "weight": g.weight, "weeks": g.weeks,
                            "resources": g.resources,
                            "suggestion": f"Learn {g.skill} via {' + '.join(g.resources)}; "
                                          f"finish with a small portfolio piece."}
                           for g in items]}
               for name, items in phases if items]
    cats: dict[str, list[int]] = {}
    for skill, weight in required.items():
        bucket = cats.setdefault(SKILL_CATALOG[skill]["category"], [0, 0])
        bucket[1] += weight
        if skill in known: bucket[0] += weight
    breakdown = [{"category": c, "match_percent": round(100 * got / tot, 1)}
                 for c, (got, tot) in sorted(cats.items())]
    return Report(role=role, match_percent=pct, verdict=_verdict(pct), matched=matched,
                  gaps=gaps, roadmap=roadmap, category_breakdown=breakdown,
                  estimated_weeks=sum(g.weeks for g in gaps),
                  extra_skills=[s for s in known if s not in required],
                  unrecognised=unknown)
