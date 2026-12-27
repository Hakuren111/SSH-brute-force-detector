def get_failed(file_name):
    failed_connections = []
    with open(file_name) as file:
        for line in file:
            if ("Failed password") in line:
                failed_connections.append(line.strip())
    return failed_connections


if __name__ == "__main__":
    path = "sample.log"
    lines = get_failed(path)

    for line in lines:
        print(line)
