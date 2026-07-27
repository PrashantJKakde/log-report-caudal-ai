import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    assert REPORT.exists(), "report.json not found at /app/report.json"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Criterion 1: the report contains the correct total valid request count."""
    data = _load()
    assert data.get("total_requests") == 285106, (
        f"expected total_requests=285106, got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    """Criterion 2: the report contains the correct number of unique client IPs."""
    data = _load()
    assert data.get("unique_ips") == 150, (
        f"expected unique_ips=150, got {data.get('unique_ips')!r}"
    )


def test_top_path():
    """Criterion 3: the report identifies the most-requested path."""
    data = _load()
    assert data.get("top_path") == "/api/data", (
        f"expected top_path='/api/data', got {data.get('top_path')!r}"
    )


def test_404_count():
    """Criterion 4: the report contains the correct count of 404 responses."""
    data = _load()
    assert data.get("404_count") == 40395, (
        f"expected 404_count=40395, got {data.get('404_count')!r}"
    )


def test_top_ip():
    """Criterion 5: the report identifies the IP that made the most requests."""
    data = _load()
    assert data.get("top_ip") == "192.168.1.99", (
        f"expected top_ip='192.168.1.99', got {data.get('top_ip')!r}"
    )
