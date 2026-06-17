# Import req'd libraries:
import sys
from pathlib import Path

def analyze_file(file_path):
    error_count = 0
    error_lines = []

    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                 if "ERROR" in line:
                    error_count += 1
                    error_lines.append(line.strip())
    except Exception as e:
        # If the file can't be read, throw error and increment the error count..
        error_count += 1
        error_lines.append(f"Could not read file {file_path}: {e}")

    return error_count, error_lines

def main():
    # 1. Make sure the user passed a directory
    if len(sys.argv) < 2:
        print("Usage: python3 log_analyzer.py <log_directory>")
        sys.exit(1)

    log_dir = sys.argv[1]
    log_path = Path(log_dir)

    if not log_path.exists():
        print(f"Directory does not exist: {log_dir}")
        sys.exit(1)

    total_errors = 0
    all_error_lines = []

    # 2. Recursively find all .log files
    for file in log_path.rglob("*.log"):
        count, errors = analyze_file(file)
        total_errors += count
        all_error_lines.extend(errors)

    # 3. Print results
    print(f"Total number of errors: {total_errors}")
    print("Here are all the errors:")
    for line in all_error_lines:
        print(line)
        
if __name__ == "__main__":
    main()