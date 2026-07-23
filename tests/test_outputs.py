import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    assert REPORT.exists(), "report.json not found at /app/report.json"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Criterion 1: the report contains the correct total request count (6 log lines)."""
    data = _load()
    assert data.get("total_requests") == 6, (
        f"expected total_requests=6, got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    """Criterion 2: the report contains the correct number of unique client IPs (3)."""
    data = _load()
    assert data.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {data.get('unique_ips')!r}"
    )


def test_top_path():
    """Criterion 3: the report identifies /index.html as the most-requested path."""
    data = _load()
    assert data.get("top_path") == "/index.html", (
        f"expected top_path='/index.html', got {data.get('top_path')!r}"
    )
