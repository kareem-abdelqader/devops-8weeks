# system_report.py - simple server report (Week 1 Python practice)

# ==================== PART 1: FUNCTIONS (the toolbox) ====================

# Print the report header
def show_header():
    print("System Report")
    environment = "dev"
    print(f"Environment: {environment}")
    server_role = "Web Server"
    print(f"Server Role: {server_role}")
    hostname = "EC2-Instance"
    print(f"Hostname: {hostname}")
    ssh_port = 22
    print(f"SSH Port: {ssh_port}")


# Return True if the port is one we expect to be open
def check_expected_port(value):
    expected_ports = [22, 80, 3306]
    if value in expected_ports:
        return True
    else:
        return False


# Read "name:port" lines from a config file, return a list of dictionaries
def load_services(path):
    services = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            name, port = line.split(":")
            services.append({"name": name, "port": int(port)})
    return services


# Print a summary of all services (uses check_expected_port)
def print_summary(services):
    print("===== Summary =====")
    print(f"Total services: {len(services)}")
    for svc in services:
        if check_expected_port(svc["port"]):
            status = "expected"
        else:
            status = "UNEXPECTED"
        print(f"{svc['name']} on port {svc['port']}: {status}")


# ==================== PART 2: MAIN PROGRAM (uses the toolbox) ====================

# 1. Header
show_header()

# 2. Service status check (conditions)
service_name = "apache2"
service_status = "running"
if service_status == "running":
    print(f"Service {service_name} is running")
elif service_status == "stopped":
    print(f"Service {service_name} is stopped")
else:
    print(f"Service {service_name} status is unknown: {service_status}")

# 3. HTTP code check (conditions)
http_code = 200
if http_code == 200:
    print(f"HTTP {http_code}: OK")
elif http_code == 404:
    print(f"HTTP {http_code}: Not Found")
elif http_code == 500:
    print(f"HTTP {http_code}: Server Error")
else:
    print(f"HTTP {http_code}: unknown code")

# 4. Numbered checklist (loop + counter)
service_names = ["apache2", "mysql", "ssh"]
number = 1
for service in service_names:
    print(f"{number}. {service}")
    number += 1

# 5. Summary from the config file (files + functions)
services = load_services("services.conf")
print_summary(services)


