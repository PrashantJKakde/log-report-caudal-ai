import json
import random
from collections import Counter

def generate_logs(filename, num_lines):
    random.seed(42)
    ips = [f"192.168.1.{i}" for i in range(1, 101)] + [f"10.0.0.{i}" for i in range(1, 51)]
    paths = ["/index.html", "/about.html", "/contact", "/api/login", "/api/data", "/images/logo.png", "/styles.css"]
    methods = ["GET", "POST", "PUT", "DELETE"]
    statuses = [200, 201, 400, 401, 403, 404, 500]
    
    total_404 = 0
    path_counts = Counter()
    ip_counts = Counter()
    unique_ips = set()
    total_size = 0
    
    with open(filename, "w") as f:
        for i in range(num_lines):
            # 5% malformed lines
            if random.random() < 0.05:
                malformed_type = random.choice(["empty", "no_ip", "truncated", "junk"])
                if malformed_type == "empty":
                    f.write("\n")
                elif malformed_type == "no_ip":
                    # Deceptive: looks like valid Apache format but IP octets are out of range
                    f.write("999.999.999.999 - - [16/Jun/2026:10:00:01 +0000] \"GET /index.html HTTP/1.1\" 200 1024\n")
                elif malformed_type == "truncated":
                    f.write(f"{random.choice(ips)} - - [16/Jun/2026:\n")
                elif malformed_type == "junk":
                    f.write(f"random garbage {random.random()}\n")
                continue
                
            ip = random.choice(ips)
            # make one IP slightly more common
            if random.random() < 0.01:
                ip = "192.168.1.99"
                
            method = random.choice(methods)
            path = random.choice(paths)
            # make one path slightly more common
            if random.random() < 0.1:
                path = "/api/data"
                
            status = random.choice(statuses)
            size = random.randint(100, 5000)
            
            line = f'{ip} - - [16/Jun/2026:10:00:00 +0000] "{method} {path} HTTP/1.1" {status} {size}\n'
            f.write(line)
            
            unique_ips.add(ip)
            ip_counts[ip] += 1
            path_counts[path] += 1
            total_size += size
            if status == 404:
                total_404 += 1
                
    total_requests = sum(ip_counts.values())
    top_path = path_counts.most_common(1)[0][0]
    top_ip = ip_counts.most_common(1)[0][0]
    avg_response_size = total_size // total_requests if total_requests else 0

    truth = {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
        "404_count": total_404,
        "top_ip": top_ip,
        "avg_response_size": avg_response_size,
    }
    with open("truth.json", "w") as tf:
        json.dump(truth, tf)

    print(f"Total valid requests: {total_requests}")
    print(f"Unique IPs: {len(unique_ips)}")
    print(f"Top Path: {top_path}")
    print(f"Total 404s: {total_404}")
    print(f"Top IP: {top_ip}")
    print(f"Avg response size: {avg_response_size}")


if __name__ == "__main__":
    generate_logs("access.log", 300000)
