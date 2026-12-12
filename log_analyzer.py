# Detects brute-force attacks from log lines
def analyze(log_lines):
    attempts = {}
    for line in log_lines:
        if "Failed login" in line:
            ip = line.split("from ")[1].strip()
            attempts[ip] = attempts.get(ip, 0) + 1

    print("--- Brute Force Report ---")
    for ip, count in attempts.items():
        status = "BLOCK THIS IP - Attack!" if count >= 3 else "Normal"
        print(f"{ip}: {count} failed logins - {status}")
    return attempts

if __name__ == "__main__":
    sample_logs = [
        "Failed login from 192.168.1.10",
        "Failed login from 192.168.1.10",
        "Failed login from 192.168.1.10",
        "Failed login from 192.168.1.10",
        "Failed login from 192.168.1.20",
        "Successful login from 192.168.1.20",
    ]
    analyze(sample_logs)
