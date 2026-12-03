services = []

with open("services.conf") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        name, port = line.split(":")
        services.append({"name": name, "port": int(port)})

print(services)