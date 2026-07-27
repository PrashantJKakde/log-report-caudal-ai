import json
import re
from collections import Counter

def main():
    path_counts = Counter()
    ip_counts = Counter()
    unique_ips = set()
    total_404 = 0
    total = 0

    log_pattern = re.compile(r'^(\S+) \S+ \S+ \[.*?\] "(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) \S+" (\d+) \d+$')

    with open("/app/access.log", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            m = log_pattern.match(line)
            if not m:
                continue
            
            total += 1
            ip = m.group(1)
            path = m.group(2)
            status = int(m.group(3))
            
            unique_ips.add(ip)
            ip_counts[ip] += 1
            path_counts[path] += 1
            
            if status == 404:
                total_404 += 1

    with open("/app/report.json", "w") as out:
        json.dump(
            {
                "total_requests": total,
                "unique_ips": len(unique_ips),
                "top_path": path_counts.most_common(1)[0][0] if path_counts else "",
                "404_count": total_404,
                "top_ip": ip_counts.most_common(1)[0][0] if ip_counts else "",
            },
            out,
        )
    print("wrote /app/report.json")

if __name__ == "__main__":
    main()
