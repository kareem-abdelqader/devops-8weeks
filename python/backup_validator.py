filename = input("Enter backup filename: ").strip()

try:
    if filename == "":
        raise ValueError("filename cannot be empty")
    if not filename.endswith((".sql",".sql.gz")):
        raise ValueError("filename must end with .sql or .sql.gz")
except ValueError as error:
    print(f"Error: {error}")
else:
    print(f"Valid backup file: {filename}")
finally:
    print("Validation finished")