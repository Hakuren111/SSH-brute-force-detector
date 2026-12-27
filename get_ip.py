def get_ip(line):
    words = line.split()
    ip_index = words.index("from") + 1
    return words[ip_index]


if __name__ == "__main__":
    print(get_ip("Failed password for root from 10.0.0.5 port 51234 ssh2"))
    #    10.0.0.5

    print(
        get_ip("Failed password for invalid user admin from 10.0.0.7 port 51240 ssh2")
    )
    # 10.0.0.7
