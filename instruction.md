You have an Apache-style access log at `/app/access.log`. Parse every non-empty line and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these fields:

- `total_requests` — integer, the total number of log entries
- `unique_ips` — integer, the number of distinct client IP addresses
- `top_path` — string, the URL path that appears most often in the log (use the request path only, e.g. `/index.html`)

Success criteria:

1. `/app/report.json` exists and contains valid JSON with `total_requests`, `unique_ips`, and `top_path` fields.
2. `total_requests` equals the exact number of non-empty lines in the log.
3. `unique_ips` equals the exact number of distinct IP addresses seen across all log lines.
4. `top_path` equals the URL path with the highest request count in the log.
