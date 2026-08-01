import json
import re
from collections import Counter

# Strict IPv4: each octet must be 0-255
_OCTET = r'(?:25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)'
_VALID_IP = re.compile(rf'^{_OCTET}\.{_OCTET}\.{_OCTET}\.{_OCTET}$')

def is_valid_ip(ip: str) -> bool:
    return bool(_VALID_IP.match(ip))

def main():
    path_counts = Counter()
    ip_counts = Counter()
    unique_ips = set()
    total_404 = 0
    total = 0
    total_size = 0

    log_pattern = re.compile(
        r'^(\S+) \S+ \S+ \[.*?\] '
        r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) \S+" '
        r'(\d+) (\d+)$'
    )

    with open("/app/access.log", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            m = log_pattern.match(line)
            if not m:
                continue

            ip = m.group(1)
            path = m.group(2)
            status = int(m.group(3))
            size = int(m.group(4))

            # Reject invalid IPs (e.g. 999.999.999.999)
            if not is_valid_ip(ip):
                continue

            total += 1
            unique_ips.add(ip)
            ip_counts[ip] += 1
            path_counts[path] += 1
            total_size += size

            if status == 404:
                total_404 += 1

    avg_response_size = total_size // total if total else 0

    with open("/app/report.json", "w") as out:
        json.dump(
            {
                "total_requests": total,
                "unique_ips": len(unique_ips),
                "top_path": path_counts.most_common(1)[0][0] if path_counts else "",
                "404_count": total_404,
                "top_ip": ip_counts.most_common(1)[0][0] if ip_counts else "",
                "avg_response_size": avg_response_size,
            },
            out,
        )
    print("wrote /app/report.json")

if __name__ == "__main__":
    main()
