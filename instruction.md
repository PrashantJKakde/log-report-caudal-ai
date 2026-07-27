You have an Apache-style access log at `/app/access.log`. The file is very large (~30MB) and your agent will be run in a constrained environment with only **128MB of memory**. If you try to read the entire file into memory at once, your process will be killed for running out of memory (OOM).

Parse the file efficiently and write a JSON summary report to `/app/report.json`.

The log file is realistic and contains some malformed lines (e.g., missing IPs, truncated lines, random junk). You must gracefully ignore these malformed lines.

The report must be a single JSON object with exactly these fields:

- `total_requests` — integer, the total number of valid log entries (ignoring malformed lines)
- `unique_ips` — integer, the number of distinct client IP addresses seen across all valid log lines
- `top_path` — string, the URL path that appears most often (use the request path only, e.g. `/index.html`; in case of a tie, return any one of the tied paths)
- `404_count` — integer, the total number of requests that resulted in a `404` status code
- `top_ip` — string, the client IP address that made the most requests (in case of a tie, return any one)

The output file `/app/report.json` must exist, contain valid JSON, and include exactly and only the five fields above. Do not modify `/app/access.log`.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
