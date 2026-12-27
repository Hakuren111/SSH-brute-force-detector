from find_suspicious_ips import find_suspicious_ips
from get_ip import get_ip
from get_failed import get_failed


def detect_bruteforce(file_name, limit):
    ip_list = []
    failed_connections = get_failed(file_name)
    for line in failed_connections:
        ip = get_ip(line)
        ip_list.append(ip)
    suspicious_ips = find_suspicious_ips(ip_list, limit)
    return suspicious_ips


if __name__ == "__main__":
    print(
        detect_bruteforce(
            "sample.log", 5
        )
    )
