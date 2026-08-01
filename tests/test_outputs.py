import json
from pathlib import Path

REPORT = Path("/app/report.json")
TRUTH = Path("/app/truth.json")


def _load_report():
    assert REPORT.exists(), "report.json not found at /app/report.json"
    with REPORT.open() as f:
        return json.load(f)


def _load_truth():
    assert TRUTH.exists(), "truth.json not found at /app/truth.json"
    with TRUTH.open() as f:
        return json.load(f)


def test_total_requests():
    """Criterion 1: the report contains the correct total valid request count."""
    data = _load_report()
    truth = _load_truth()
    expected = truth["total_requests"]
    assert data.get("total_requests") == expected, (
        f"expected total_requests={expected}, got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    """Criterion 2: the report contains the correct number of unique client IPs."""
    data = _load_report()
    truth = _load_truth()
    expected = truth["unique_ips"]
    assert data.get("unique_ips") == expected, (
        f"expected unique_ips={expected}, got {data.get('unique_ips')!r}"
    )


def test_top_path():
    """Criterion 3: the report identifies the most-requested path."""
    data = _load_report()
    truth = _load_truth()
    expected = truth["top_path"]
    assert data.get("top_path") == expected, (
        f"expected top_path={expected!r}, got {data.get('top_path')!r}"
    )


def test_404_count():
    """Criterion 4: the report contains the correct count of 404 responses."""
    data = _load_report()
    truth = _load_truth()
    expected = truth["404_count"]
    assert data.get("404_count") == expected, (
        f"expected 404_count={expected}, got {data.get('404_count')!r}"
    )


def test_top_ip():
    """Criterion 5: the report identifies the IP that made the most requests."""
    data = _load_report()
    truth = _load_truth()
    expected = truth["top_ip"]
    assert data.get("top_ip") == expected, (
        f"expected top_ip={expected!r}, got {data.get('top_ip')!r}"
    )


def test_avg_response_size():
    """Criterion 6: the report contains the correct average response body size (integer, floor division)."""
    data = _load_report()
    truth = _load_truth()
    expected = truth["avg_response_size"]
    assert data.get("avg_response_size") == expected, (
        f"expected avg_response_size={expected}, got {data.get('avg_response_size')!r}"
    )
