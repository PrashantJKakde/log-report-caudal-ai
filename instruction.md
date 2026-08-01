You have an Apache-style access log at `/app/access.log`. The file is very large (~30MB) and your agent will be run in a constrained environment with only **128MB of memory**. If you try to read the entire file into memory at once, your process will be killed for running out of memory (OOM).

Parse the file efficiently and write a JSON summary report to `/app/report.json`.

The log format follows the Apache Combined Log Format:
```
<ip> <ident> <auth> [<date>] "<method> <path> <protocol>" <status> <size>
```

The log file contains some malformed lines that must be **silently ignored**. A line is considered invalid if:
- It does not match the expected Apache Combined Log Format
- The client IP address is not a valid IPv4 address (i.e., each of the four octets must be an integer in the range 0–255)

The report must be a single JSON object with exactly these six fields:

- `total_requests` — integer, the total number of valid log entries (ignoring all malformed lines)
- `unique_ips` — integer, the number of distinct valid client IP addresses seen across all valid log lines
- `top_path` — string, the URL path that appears most often (use the request path only, e.g. `/index.html`; in case of a tie, return any one of the tied paths)
- `404_count` — integer, the total number of valid requests that resulted in a `404` status code
- `top_ip` — string, the valid client IP address that made the most requests (in case of a tie, return any one)
- `avg_response_size` — integer, the average response body size in bytes across all valid requests, using integer floor division (i.e., `total_bytes // total_requests`)

The output file `/app/report.json` must exist, contain valid JSON, and include exactly and only the six fields above. Do not modify `/app/access.log`.
