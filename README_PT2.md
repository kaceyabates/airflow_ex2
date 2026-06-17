# Airflow Mini-Project (Project 2): log_analyzer

## What the Script Does

`log_analyzer.py` is a standalone Python utility that analyzes Airflow log files to extract and report error messages.

The script:
- Recursively scans a directory for all `.log` files
- Searches each log file for lines containing "ERROR"
- Collects and counts all errors found
- Prints the total error count
- Lists each error message line-by-line for review

## How to Run

Navigate to the project directory and run:

```bash
python3 log_analyzer.py /home/kacey/airflow/logs/dag_id=marketvol
```

Use the full path to the Airflow logs folder you want to analyze.

## Example Command

```bash
python3 log_analyzer.py ~/airflow/logs/dag_id=marketvol
```

This command analyzes all `.log` files in the marketvol DAG's log directory and any subdirectories.

## Expected Output

If no errors are found:

```
Total number of errors: 0
Here are all the errors:
```

If the directory does not exist or is not provided:

```
Usage: python3 log_analyzer.py /path/to/log_directory
```

or

```
Directory does not exist: /home/kacey/airflow/logs/does_not_exist
```

## Notes

- The script uses UTF-8 encoding with error handling to safely read log files.
- If a log file cannot be read, an error message is printed and counted.
- The script is recursive, so it will find `.log` files in all subdirectories.
