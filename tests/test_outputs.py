import json
from pathlib import Path


def load_report():
    path = Path("/app/report.json")
    assert path.exists(), "no report.json found"
    assert path.stat().st_size > 0, "report.json is empty"
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)
    assert isinstance(data, dict), "report.json must contain a JSON object"
    return data


def test_report_keys():
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}, "report.json must contain exactly total_requests, unique_ips, and top_path"


def test_summary_values():
    report = load_report()
    assert report["total_requests"] == 6, "total_requests must be 6"
    assert report["unique_ips"] == 3, "unique_ips must be 3"
    assert report["top_path"] == "/index.html", "top_path must be /index.html"
