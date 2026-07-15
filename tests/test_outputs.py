import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report() -> dict:
    assert REPORT_PATH.is_file(), "Expected /app/report.json to exist"
    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json must contain valid JSON") from exc
    assert isinstance(report, dict), "/app/report.json must contain a JSON object"
    return report


def test_success_criterion_1_json_structure() -> None:
    """Success criterion 1: the artifact is a JSON object with exactly the required keys."""
    report = load_report()
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_success_criterion_2_total_requests() -> None:
    """Success criterion 2: total_requests equals the number of non-empty log records."""
    report = load_report()
    assert type(report["total_requests"]) is int
    assert report["total_requests"] == 6


def test_success_criterion_3_unique_ips() -> None:
    """Success criterion 3: unique_ips equals the number of distinct client IP addresses."""
    report = load_report()
    assert type(report["unique_ips"]) is int
    assert report["unique_ips"] == 3


def test_success_criterion_4_top_path() -> None:
    """Success criterion 4: top_path equals the most frequently requested path."""
    report = load_report()
    assert type(report["top_path"]) is str
    assert report["top_path"] == "/index.html"
