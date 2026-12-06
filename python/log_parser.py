log_file = "sample_app.log"

total = 0
errors = 0
warnings = 0

try:
    with open(log_file) as f:
        for line in f:
            total += 1
            if "ERROR" in line:
                errors += 1
            elif "WARNING" in line:
                warnings += 1
except FileNotFoundError:
    print(f"Error: log file '{log_file}' not found")
else:
    print("===== Log Summary =====")
    print(f"Total lines:   {total}")
    print(f"ERROR lines:   {errors}")
    print(f"WARNING lines: {warnings}")