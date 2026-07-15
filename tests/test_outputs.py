import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def expected():
    """Recompute ground-truth values from /app/access.log at grade time."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def load_report():
    assert REPORT.exists(), "no /app/report.json found"
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json exists and contains a single valid JSON object."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Success criterion 2: total_requests equals the number of request lines in the log."""
    assert load_report().get("total_requests") == expected()["total_requests"]


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IP addresses."""
    assert load_report().get("unique_ips") == expected()["unique_ips"]


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path in the log."""
    assert load_report().get("top_path") == expected()["top_path"]