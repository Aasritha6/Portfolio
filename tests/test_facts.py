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
    for skill in ["TensorFlow", "MongoDB", "CrewAI", "tRPC", "Redis", "JWT",
                  "Prisma", "Framer Motion", "Weaviate", "WebSockets", "PostgreSQL", "Vite"]:
        assert skill not in PAGE, skill


def test_kept_skills_are_listed():
    for skill in ["Java", "C++", "Node.js"]:
        assert f">{skill}<" in PAGE, skill


def test_axiom_copy_is_gone():
    assert not (ROOT / "axiom").exists()


def test_every_project_has_a_card():
    projects = {
        "LLM Workflow Engine": "llm-workflow-engine",
        "AI Study Assistant": "ai-study-assistant",
        "Customer Support Agent": "customer-support-agent",
        "S&amp;P 500 Volatility Prediction": "sp500-volatility-prediction",
        "Rental Scam Checker": "rental-scam-checker/tree/fix/resume",
    }
    for name, repo in projects.items():
        assert f"name:'{name}'" in PAGE, name
        assert f"gh:'https://github.com/Aasritha6/{repo}'" in PAGE, repo


def test_every_card_links_to_its_live_app():
    for link in ["https://llm-workflow-engine.onrender.com", "https://ai-study-assistant-i1x3.onrender.com",
                 "https://customer-support-agent-44ka.onrender.com", "https://sp500-volatility-prediction.onrender.com",
                 "https://rental-scam-checker.onrender.com"]:
        assert f"live:'{link}'" in PAGE, link
    assert "live:null" not in PAGE


def test_refund_claim_matches_the_live_app():
    assert "even after a restart" not in PAGE


def test_old_project_names_are_gone():
    for name in ["Helix", "StudyChingu", "studychingu", "clouddash", "DataScience"]:
        assert name not in PAGE, name


def test_hero_line():
    assert "Builds AI apps and data projects in Python." in PAGE
    assert "real-time systems" not in PAGE


def test_job_title():
    assert '<div class="hero-eyebrow">AI Engineer</div>' in PAGE
    assert "Full-Stack" not in PAGE
