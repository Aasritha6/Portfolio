"""Checks the facts on the page. Reads index.html as text, so it needs no browser."""
from pathlib import Path

ROOT = Path(__file__).parent.parent
PAGE = (ROOT / "index.html").read_text(encoding="utf-8")


def test_linkedin_link_is_correct_everywhere():
    assert "aasritha-kota-930a2b323" not in PAGE
    assert PAGE.count("https://linkedin.com/in/aasrita-kota-930a2b323") == 2


def test_about_section_is_current():
    assert "Third-year student" in PAGE
    assert "Second-year" not in PAGE
    assert ">8.43<" in PAGE and "Sem 4" in PAGE
    assert "2nd Runner-Up" in PAGE
    assert "shipped projects" not in PAGE


def test_removed_projects_are_gone():
    assert "Forge" not in PAGE
    assert "Hoshiko" not in PAGE


def test_unsupported_claims_are_gone():
    for claim in ["Production", "CrewAI", "CSP"]:
        assert claim not in PAGE, claim


def test_unsupported_skills_are_gone():
    for skill in ["TensorFlow", "MongoDB", "CrewAI", "tRPC", "Redis", "JWT"]:
        assert skill not in PAGE, skill


def test_axiom_copy_is_not_deployed():
    ignored = (ROOT / ".vercelignore").read_text().split()
    assert "axiom" in ignored
