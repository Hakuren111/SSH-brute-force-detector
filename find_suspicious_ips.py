from count_items import count_items


def find_suspicious_ips(ips, limit):
    suspicious_ips = []
    result = count_items(ips)
    for addresses in result:
        if result[addresses] > limit:
            suspicious_ips.append(addresses)
    return suspicious_ips

if __name__ == "__main__":
    ips = ["10.0.0.5", "10.0.0.7", "10.0.0.5", "10.0.0.5", "10.0.0.9", "10.0.0.7"]
    print(find_suspicious_ips(ips, 2))    # ['10.0.0.5']
    print(find_suspicious_ips(ips, 1))    # ['10.0.0.5', '10.0.0.7']
    print(find_suspicious_ips(["10.0.0.5", "10.0.0.7", "10.0.0.5"], 2))
