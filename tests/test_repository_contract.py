from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_required_governance_documents_exist():
    required = [
        "README.md",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "docs/architecture/overview.md",
        "docs/data-governance/provenance-and-integrity.md",
        "docs/scientific-methodology/validation-scope.md",
        "docs/validation-protocols/software-validation.md",
    ]
    missing = [path for path in required if not (ROOT / path).is_file()]
    assert not missing, f"Missing required repository documents: {missing}"


def test_scientific_scope_explicitly_separates_software_and_experimental_validation():
    scope = (ROOT / "docs/scientific-methodology/validation-scope.md").read_text(
        encoding="utf-8"
    )
    assert "Software unit/integration test" in scope
    assert "Experimental validation" in scope
    assert "synthetic" in scope.lower()
    assert "Not established" in scope


def test_data_policy_excludes_private_and_generated_artifacts():
    ignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    assert "data/raw/" in ignore
    assert "data/private/" in ignore
    assert "reports/generated/" in ignore


def test_ci_workflow_is_present_and_runs_pytest():
    workflow = ROOT / ".github/workflows/python-validation.yml"
    assert workflow.is_file()
    content = workflow.read_text(encoding="utf-8")
    assert "python -m pytest -q" in content
