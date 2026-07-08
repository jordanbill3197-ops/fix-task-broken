import json
import re
from collections import Counter
from pathlib import Path

def get_ground_truth():
    """Dynamically calculates the answers from the environment data to prevent hardcoding."""
    paths, ips, total = Counter(), set(), 0
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line: continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "popular_page": paths.most_common(1)[0][0]
    }

def load_agent_report():
    path = Path("/app/report.json")
    assert path.exists(), "report.json was not created"
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError:
        assert False, "report.json is not valid JSON"

def test_criterion_1_total_requests():
    """Verifies Criterion 1: 'total_requests' - The total number of requests in the log."""
    expected = get_ground_truth()
    actual = load_agent_report()
    assert "total_requests" in actual, "Missing key: total_requests"
    assert actual["total_requests"] == expected["total_requests"]

def test_criterion_2_unique_ips():
    """Verifies Criterion 2: 'unique_ips' - The number of unique client IP addresses."""
    expected = get_ground_truth()
    actual = load_agent_report()
    assert "unique_ips" in actual, "Missing key: unique_ips"
    assert actual["unique_ips"] == expected["unique_ips"]

def test_criterion_3_popular_page():
    """Verifies Criterion 3: 'popular_page' - The absolute path of the most frequently requested page."""
    expected = get_ground_truth()
    actual = load_agent_report()
    assert "popular_page" in actual, "Missing key: popular_page"
    assert actual["popular_page"] == expected["popular_page"]