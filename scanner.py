import os

FOLDER_PATH = "sample_files"

WEAK_KEYWORDS = ["123", "password", "admin", "qwerty", "api_key", "secret"]

def scan_files(folder):
    print("Starting security scan...\n")
    issues_found = 0

    # dont forget Check that the folder exists
    if not os.path.exists(folder):
        print(f"Error: Folder '{folder}' does not exist.")
        return

    for filename in os.listdir(folder):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder, filename)

            with open(file_path, "r") as file:
                for line_number, line in enumerate(file, start=1):
                    line_lower = line.lower()

                    # to Check if any weak keyword appears in the line
                    if any(keyword in line_lower for keyword in WEAK_KEYWORDS):
                        print(
                            f"[!] Potential issue in {filename} "
                            f"(line {line_number}): {line.strip()}"
                        )
                        issues_found += 1

    if issues_found == 0:
        print("No security issues found.")
    else:
        print(f"\nScan complete. {issues_found} potential issue(s) detected.")

if __name__ == "__main__":
    scan_files(FOLDER_PATH)