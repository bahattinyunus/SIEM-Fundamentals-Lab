import random
import time
from datetime import datetime

# Configuration
LOG_DIRS = {
    "auth": "logs/auth.log",
    "access": "logs/access.log",
    "syslog": "logs/syslog.log"
}

IPS = ["192.168.1.10", "10.0.0.5", "172.16.0.2", "45.33.22.11", "8.8.8.8"]
USERS = ["admin", "root", "user1", "guest", "db_admin"]
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "curl/7.68.0",
    "Nmap/7.80 ( https://nmap.org )",
    "Wget/1.20.3 (linux-gnu)"
]

def generate_auth_log():
    timestamp = datetime.now().strftime("%b %d %H:%M:%S")
    ip = random.choice(IPS)
    user = random.choice(USERS)
    
    if random.random() > 0.8:
        msg = f"{timestamp} my-server sshd[1234]: Accepted password for {user} from {ip} port 54321 ssh2"
    else:
        msg = f"{timestamp} my-server sshd[1234]: Failed password for {user} from {ip} port 54321 ssh2"
    
    with open(LOG_DIRS["auth"], "a") as f:
        f.write(msg + "\n")

def generate_access_log():
    timestamp = datetime.now().strftime("%d/%b/%Y:%H:%M:%S +0000")
    ip = random.choice(IPS)
    method = random.choice(["GET", "POST", "PUT", "DELETE"])
    path = random.choice(["/", "/login", "/admin", "/api/v1/data", "/config"])
    status = random.choice([200, 201, 403, 404, 500])
    ua = random.choice(USER_AGENTS)
    
    msg = f'{ip} - - [{timestamp}] "{method} {path} HTTP/1.1" {status} {random.randint(100, 5000)} "-" "{ua}"'
    
    with open(LOG_DIRS["access"], "a") as f:
        f.write(msg + "\n")

def simulate_brute_force(target_user="admin"):
    print(f"[*] Simulating Brute Force attack on user: {target_user}")
    attacker_ip = "185.12.34.56"
    for _ in range(10):
        timestamp = datetime.now().strftime("%b %d %H:%M:%S")
        msg = f"{timestamp} my-server sshd[9999]: Failed password for {target_user} from {attacker_ip} port 44332 ssh2"
        with open(LOG_DIRS["auth"], "a") as f:
            f.write(msg + "\n")
        time.sleep(0.1)

if __name__ == "__main__":
    print("[+] Starting Log Simulator...")
    # Generate some initial data
    for _ in range(20):
        generate_auth_log()
        generate_access_log()
    
    # Simulate an attack
    simulate_brute_force()
    print("[+] Initial logs generated in logs/ directory.")
