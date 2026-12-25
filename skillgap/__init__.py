"""SkillGap AI — weighted role matching and prioritised learning roadmaps."""
from .analyzer import Gap, Report, analyze, normalize_skill, parse_skills
from .roles import ROLES, SKILL_CATALOG, all_skills, list_roles
__all__ = ["Gap", "Report", "analyze", "normalize_skill", "parse_skills",
           "ROLES", "SKILL_CATALOG", "all_skills", "list_roles"]
__version__ = "1.0.0"
