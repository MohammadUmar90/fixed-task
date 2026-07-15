import json
from pathlib import Path

REPORT = Path("/app/report.json")


TOTAL = 6
UNIQUE_IPS = 3
TOP_PATHS = {"/index.html"}


def test_report_valid_json():
    """Criterion 1: /app/report.json exists and is a valid JSON object."""
    assert REPORT.exists(), "missing /app/report.json"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict)


def test_required_keys():
    """Criterion 2: object has total_requests, unique_ips, and top_path."""
    data = json.loads(REPORT.read_text())
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing key: {key}"


def test_total_requests():
    """Criterion 3: total_requests equals non-empty lines in access.log."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == TOTAL


def test_unique_ips():
    """Criterion 4: unique_ips equals distinct IPs in the log."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == UNIQUE_IPS


def test_top_path():
    """Criterion 5: top_path is the most-requested path (or a tied top path)."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] in TOP_PATHS
