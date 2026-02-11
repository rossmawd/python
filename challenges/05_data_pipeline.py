"""
╔══════════════════════════════════════════════════════════════╗
║            CHALLENGE 05: DATA PIPELINE                       ║
║                                                              ║
║   After Lesson 5 — Files, JSON & Error Handling              ║
║   Difficulty: 🔥 Flame → 🌋 Inferno                          ║
║   Time: ~40 minutes                                          ║
╚══════════════════════════════════════════════════════════════╝

Build a robust data pipeline that ingests messy CSV data, cleans it,
handles errors gracefully, and outputs clean JSON and CSV.

This is the bread and butter of real-world data work. Every LLM project
starts with dirty data that needs scrubbing before it's useful. You've
seen the patterns in Lesson 5 — now apply them to a gnarly real-ish
dataset with missing values, wrong types, encoding gunk, and surprise
edge cases.

Rules:
  - Only standard library (csv, json, pathlib, logging, etc.)
  - Fill in the functions where marked
  - Run the file to check your pipeline against expected results
  - Hints available via hint(section_name)

The messy data is embedded below as a string constant — your pipeline
will write it to a temp file, process it, and output clean results.
No external data files needed.
"""

import csv
import json
import io
import os
import logging
from pathlib import Path
from datetime import datetime


# ============================================================
# HINT SYSTEM
# ============================================================

def hint(section):
    """Reveal hints for a section: 'parse', 'clean', 'validate', 'transform', 'output', 'logging'"""
    hints = {
        "parse": [
            "csv.DictReader reads rows as dictionaries — much nicer than index-based access.",
            "Wrap the CSV string in io.StringIO() to read it without writing to disk first.",
            "Handle encoding quirks: .encode('utf-8', errors='replace').decode('utf-8')",
        ],
        "clean": [
            "strip() removes leading/trailing whitespace from strings.",
            "For empty strings, decide: is '' the same as a missing value?",
            "Use try/except to attempt type conversions — don't check first, just try.",
        ],
        "validate": [
            "Define validation rules as functions: is_valid_email, is_valid_age, etc.",
            "A basic email check: must contain @ and at least one . after the @.",
            "Collect ALL validation errors per row — don't stop at the first one.",
        ],
        "transform": [
            "Normalize names: title case, strip extra spaces.",
            "Convert date strings to a standard format with datetime.strptime().",
            "Consider: what should the 'default' be when a field is fixable vs. unfixable?",
        ],
        "output": [
            "json.dumps(data, indent=2, ensure_ascii=False) for pretty JSON output.",
            "csv.DictWriter needs fieldnames — extract them from your clean data.",
            "Use 'w' mode with newline='' for CSV to avoid blank row issues on Windows.",
        ],
        "logging": [
            "logging.basicConfig(level=logging.INFO) is the simplest setup.",
            "Use logger.warning() for recoverable issues, logger.error() for skipped rows.",
            "Log the row number so you can trace issues back to the source data.",
        ],
    }
    if section in hints:
        print(f"\n  💡 Hints for {section.upper()}:")
        for i, h in enumerate(hints[section], 1):
            print(f"     {i}. {h}")
        print()
    else:
        print(f"  Available sections: {', '.join(hints.keys())}")


# ============================================================
# THE MESSY DATA
# ============================================================
# This is the raw CSV data your pipeline must process.
# It has ALL the classic problems: missing values, wrong types,
# inconsistent formatting, encoding artifacts, and more.
#
# Problems embedded in this data:
#   - Whitespace padding (Bob, Marketing)
#   - Missing values (Charlie's age, Kevin's rating, Quinn's email)
#   - Invalid email (Diana, Nancy)
#   - Missing name (row 5)
#   - Alternate date format (Edward: DD/MM/YYYY)
#   - Non-numeric types (Fiona: age="thirty-three", salary="abc")
#   - Unicode in name (Hank)
#   - Negative salary (Ivan)
#   - Rating out of range (Julia: 6.5)
#   - ALL-CAPS name and department (Patricia)
#   - Ancient start date (Oscar: 1969)

MESSY_CSV = """name,age,email,department,salary,start_date,rating
Alice Wonderland,32,alice@example.com,Engineering,95000,2021-03-15,4.5
  Bob Builder  ,28,bob@example.com,  Marketing ,72000,2020-07-01,3.8
Charlie Chaplin,,charlie@example.com,Engineering,88000,2019-11-20,4.2
Diana Prince,45,NOT_AN_EMAIL,HR,67000,2022-01-10,4.9
,35,ghost@example.com,Sales,55000,2021-06-30,3.5
Edward Elric,29,edward@example.com,Engineering,91000,15/03/2021,4.1
Fiona Shrek,thirty-three,fiona@example.com,Marketing,abc,2020-09-14,3.9
Grace Hopper,85,grace@example.com,Engineering,150000,2018-01-01,5.0
Hank Scorpio,41,hank@globex.com,Operations,120000,2023-02-28,4.7
Ivan Terrible,38,ivan@example.com,HR,-5000,2022-11-15,4.0
Julia Roberts,33,julia@example.com,Marketing,78000,2021-04-20,6.5
Kevin Hart,27,kevin@example.com,Sales,52000,2020-12-01,
Luna Lovegood,25,luna@hogwarts.edu,Engineering,83000,2023-07-15,4.3
Michael Scott,44,michael@dundermifflin.com,Management,95000,2019-03-01,2.1
Nancy Drew,31,nancy example.com,Investigations,71000,2021-08-12,4.4
Oscar Grouch,99,oscar@sesame.st,Sanitation,45000,1969-01-01,1.0
PATRICIA BATH,55,patricia@example.com,ENGINEERING,105000,2017-06-15,4.8
Quinn Hughes,24,,Defense,68000,2022-09-01,3.7
Rosalind Franklin,37,rosalind@example.com,Research,92000,2020-02-14,4.6
Sam Gamgee,33,sam@example.com,Gardening,48000,2023-01-15,5.0
"""


# ============================================================
# PART 1: PARSE — Read the messy CSV  [⚡ Spark]
# ============================================================
# Parse the MESSY_CSV string into a list of dictionaries.
# Don't clean anything yet — just get the raw data in.
#
# Expected: a list of ~20 dicts, each with keys from the header row.
# Handle encoding issues so the parser doesn't crash.

def parse_csv(csv_string):
    """Parse a CSV string into a list of row dictionaries.

    Args:
        csv_string: Raw CSV data as a string

    Returns:
        List of dicts, one per row, with header values as keys.
        Keys should be stripped of whitespace.
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PART 2: CLEAN — Fix individual field values  [🔥 Flame]
# ============================================================
# Clean each field in a row:
#   - Strip whitespace from all string fields
#   - Normalize empty strings / whitespace-only strings to None
#   - Attempt to convert 'age' to int and 'salary' to int
#   - Attempt to convert 'rating' to float
#   - Normalize department names to title case
#   - Mark unconvertible values as None (don't crash!)

def clean_row(row):
    """Clean a single row dictionary.

    Args:
        row: Dict with raw string values from the CSV

    Returns:
        New dict with cleaned values. Fields that can't be converted
        should be set to None.
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PART 3: VALIDATE — Check business rules  [🔥 Flame]
# ============================================================
# Validate each cleaned row against these business rules:
#   - name: must be non-empty (not None, not "")
#   - age: must be a number between 18 and 120 (inclusive), or None is OK
#   - email: must contain @ and at least one . after the @
#   - salary: must be a positive number
#   - rating: must be between 0.0 and 5.0 (inclusive), or None is OK
#
# Return a list of error strings for each violation found.
# An empty list means the row is valid.

def validate_row(row):
    """Validate a cleaned row against business rules.

    Args:
        row: Dict with cleaned values

    Returns:
        List of error strings (empty if valid).
        Example: ["age: must be between 18-120 (got: -5)",
                  "email: invalid format (got: 'not@email')"]
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PART 4: TRANSFORM — Normalize and enrich  [🔥 Flame]
# ============================================================
# Transform valid rows into a clean, consistent format:
#   - Normalize name to title case ("PATRICIA BATH" -> "Patricia Bath")
#   - Normalize department to title case
#   - Normalize dates to ISO format (YYYY-MM-DD)
#     Handle both "2021-03-15" and "15/03/2021" formats
#   - Add a computed field: "seniority_years" (years since start_date)
#   - Round rating to 1 decimal place
#   - Round salary to nearest integer
#
# For the reference date, use 2025-01-01 (so tests are deterministic).

REFERENCE_DATE = datetime(2025, 1, 1)

def transform_row(row):
    """Transform a valid row into the final clean format.

    Args:
        row: Dict with cleaned values that passed validation

    Returns:
        New dict with normalized and enriched values.
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PART 5: OUTPUT — Write clean results  [🔥 Flame]
# ============================================================
# Write the clean data to both JSON and CSV formats.
# Also generate a summary report.

def write_json(data, filepath):
    """Write a list of dicts to a JSON file.

    Args:
        data: List of clean row dictionaries
        filepath: Path to the output file (string or Path)
    """
    # YOUR CODE HERE
    pass


def write_csv(data, filepath):
    """Write a list of dicts to a CSV file.

    Args:
        data: List of clean row dictionaries
        filepath: Path to the output file (string or Path)
    """
    # YOUR CODE HERE
    pass


def generate_report(clean_data, errors_log):
    """Generate a summary report string.

    Args:
        clean_data: List of clean row dicts (rows that passed)
        errors_log: List of (row_number, row_data, errors) tuples for rejected rows

    Returns:
        A formatted report string with stats like:
          - Total rows processed
          - Rows accepted / rejected
          - Average salary, age
          - Department breakdown
          - List of rejected rows and why
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PART 6: PIPELINE — Wire it all together  [🌋 Inferno]
# ============================================================
# The main pipeline function that orchestrates everything.
# This is where logging ties it all together.

def run_pipeline(csv_string, output_dir="pipeline_output"):
    """Run the full data cleaning pipeline.

    Steps:
        1. Parse the CSV string into raw rows
        2. Clean each row
        3. Validate each cleaned row
        4. Transform valid rows
        5. Write output files (JSON, CSV, report)
        6. Log everything along the way

    Args:
        csv_string: Raw CSV data
        output_dir: Directory to write output files

    Returns:
        Tuple of (clean_data, errors_log)
        - clean_data: list of final clean row dicts
        - errors_log: list of (row_number, original_row, error_messages) tuples
    """
    # Set up logging
    logger = logging.getLogger("pipeline")
    logger.setLevel(logging.INFO)

    # Clear any existing handlers (avoids duplicate output on re-runs)
    logger.handlers.clear()
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("  %(levelname)s | %(message)s"))
    logger.addHandler(handler)

    logger.info("=" * 50)
    logger.info("DATA PIPELINE — Starting")
    logger.info("=" * 50)

    # YOUR CODE HERE — orchestrate the pipeline:
    #
    # 1. Parse
    # raw_rows = parse_csv(csv_string)
    # logger.info(f"Parsed {len(raw_rows)} rows from CSV")
    #
    # 2. Clean + Validate + Transform (loop through rows)
    # For each row:
    #   - clean it
    #   - validate it
    #   - if valid: transform and add to clean_data
    #   - if invalid: add to errors_log and log a warning
    #
    # 3. Write outputs
    # os.makedirs(output_dir, exist_ok=True)
    # write_json(clean_data, Path(output_dir) / "clean_data.json")
    # write_csv(clean_data, Path(output_dir) / "clean_data.csv")
    #
    # 4. Generate and print report
    # report = generate_report(clean_data, errors_log)
    # logger.info(report)
    #
    # 5. Return results

    clean_data = []
    errors_log = []

    # ... your pipeline logic here ...

    return clean_data, errors_log


# ============================================================
# TEST SUITE
# ============================================================

def run_tests():
    """Run tests against the pipeline components."""
    print("=" * 60)
    print("  🧪 PIPELINE TESTS")
    print("=" * 60)

    passed = 0
    failed = 0

    def test(desc, condition):
        nonlocal passed, failed
        if condition:
            passed += 1
            print(f"    ✅ {desc}")
        else:
            failed += 1
            print(f"    ❌ {desc}")

    # --- Parse tests ---
    print("\n  📋 Parse Tests:")
    raw_rows = parse_csv(MESSY_CSV)
    if raw_rows is not None:
        test("Parses rows from CSV", len(raw_rows) >= 18)
        test("Rows are dictionaries", isinstance(raw_rows[0], dict))
        test("Has expected columns", "name" in raw_rows[0] and "email" in raw_rows[0])
        test("Keys are stripped", all(k == k.strip() for row in raw_rows for k in row.keys()))
    else:
        test("parse_csv returns data (got None)", False)

    # --- Clean tests ---
    print("\n  📋 Clean Tests:")
    if raw_rows:
        # Test with Bob's row (has whitespace issues)
        bob_raw = raw_rows[1]  # "  Bob Builder  "
        bob_clean = clean_row(bob_raw)
        if bob_clean is not None:
            test("Strips whitespace from name",
                 bob_clean.get("name") == "Bob Builder")
            test("Strips whitespace from department",
                 bob_clean.get("department") is not None and
                 bob_clean["department"].strip() == bob_clean["department"])
            test("Converts age to number",
                 isinstance(bob_clean.get("age"), (int, float)))
            test("Converts salary to number",
                 isinstance(bob_clean.get("salary"), (int, float)))
        else:
            test("clean_row returns data (got None)", False)

        # Test with Charlie's row (missing age)
        charlie_raw = raw_rows[2]
        charlie_clean = clean_row(charlie_raw)
        if charlie_clean is not None:
            test("Missing age becomes None",
                 charlie_clean.get("age") is None)
        else:
            test("clean_row handles missing values (got None)", False)

        # Test with Fiona's row (non-numeric age and salary)
        fiona_raw = raw_rows[6]
        fiona_clean = clean_row(fiona_raw)
        if fiona_clean is not None:
            test("Non-numeric age becomes None",
                 fiona_clean.get("age") is None)
            test("Non-numeric salary becomes None",
                 fiona_clean.get("salary") is None)
        else:
            test("clean_row handles bad types (got None)", False)

    # --- Validate tests ---
    print("\n  📋 Validate Tests:")
    if raw_rows:
        # Alice should be valid
        alice_clean = clean_row(raw_rows[0])
        if alice_clean:
            alice_errors = validate_row(alice_clean)
            test("Alice is valid (no errors)",
                 alice_errors is not None and len(alice_errors) == 0)

        # Row 4 has no name
        noname_clean = clean_row(raw_rows[4])
        if noname_clean:
            noname_errors = validate_row(noname_clean)
            test("Empty name is flagged",
                 noname_errors is not None and any("name" in e.lower() for e in noname_errors))

        # Ivan has negative salary
        ivan_clean = clean_row(raw_rows[9])
        if ivan_clean:
            ivan_errors = validate_row(ivan_clean)
            test("Negative salary is flagged",
                 ivan_errors is not None and any("salary" in e.lower() for e in ivan_errors))

        # Julia has rating > 5
        julia_clean = clean_row(raw_rows[10])
        if julia_clean:
            julia_errors = validate_row(julia_clean)
            test("Rating > 5 is flagged",
                 julia_errors is not None and any("rating" in e.lower() for e in julia_errors))

        # Nancy has invalid email (no @ sign, it's "nancy example.com")
        nancy_clean = clean_row(raw_rows[14])
        if nancy_clean:
            nancy_errors = validate_row(nancy_clean)
            test("Invalid email is flagged",
                 nancy_errors is not None and any("email" in e.lower() for e in nancy_errors))

    # --- Transform tests ---
    print("\n  📋 Transform Tests:")
    if raw_rows:
        # Alice: straightforward
        alice_clean = clean_row(raw_rows[0])
        if alice_clean:
            alice_transformed = transform_row(alice_clean)
            if alice_transformed is not None:
                test("Name is title case",
                     alice_transformed.get("name") == "Alice Wonderland")
                test("Date is ISO format",
                     alice_transformed.get("start_date") == "2021-03-15")
                test("Seniority computed",
                     "seniority_years" in alice_transformed and
                     isinstance(alice_transformed["seniority_years"], (int, float)))
            else:
                test("transform_row returns data (got None)", False)

        # Patricia: uppercase name and department
        patricia_clean = clean_row(raw_rows[16])
        if patricia_clean:
            patricia_transformed = transform_row(patricia_clean)
            if patricia_transformed is not None:
                test("PATRICIA BATH -> title case",
                     patricia_transformed.get("name") == "Patricia Bath")
                test("ENGINEERING -> title case dept",
                     patricia_transformed.get("department") == "Engineering")
            else:
                test("transform_row handles Patricia (got None)", False)

        # Edward: date in DD/MM/YYYY format
        edward_clean = clean_row(raw_rows[5])
        if edward_clean:
            edward_transformed = transform_row(edward_clean)
            if edward_transformed is not None:
                test("DD/MM/YYYY date normalized",
                     edward_transformed.get("start_date") == "2021-03-15")
            else:
                test("transform_row handles alt date (got None)", False)

    # --- Output tests ---
    print("\n  📋 Output Tests:")
    test_data = [
        {"name": "Test Person", "age": 30, "salary": 80000},
        {"name": "Another One", "age": 25, "salary": 60000},
    ]
    test_dir = Path("pipeline_test_output")
    test_dir.mkdir(exist_ok=True)
    json_path = test_dir / "test.json"
    csv_path = test_dir / "test.csv"

    try:
        write_json(test_data, json_path)
        if json_path.exists():
            with open(json_path) as f:
                loaded = json.load(f)
            test("JSON output is valid", loaded == test_data)
        else:
            test("JSON file created", False)
    except Exception as e:
        test(f"write_json works (got: {e})", False)

    try:
        write_csv(test_data, csv_path)
        if csv_path.exists():
            with open(csv_path) as f:
                reader = csv.DictReader(f)
                csv_rows = list(reader)
            test("CSV output has correct rows", len(csv_rows) == 2)
            test("CSV has correct columns",
                 set(csv_rows[0].keys()) == {"name", "age", "salary"})
        else:
            test("CSV file created", False)
    except Exception as e:
        test(f"write_csv works (got: {e})", False)

    # Cleanup test files
    try:
        json_path.unlink(missing_ok=True)
        csv_path.unlink(missing_ok=True)
        test_dir.rmdir()
    except Exception:
        pass  # Cleanup is best-effort

    # --- Full pipeline test ---
    print("\n  📋 Full Pipeline Test:")
    try:
        clean_data, errors_log = run_pipeline(MESSY_CSV, "pipeline_output")
        test("Pipeline returns clean data", len(clean_data) > 0)
        test("Pipeline returns error log", isinstance(errors_log, list))
        test("Some rows were rejected", len(errors_log) > 0)
        test("Clean data has expected fields",
             len(clean_data) > 0 and "name" in clean_data[0])

        # Check specific expectations:
        clean_names = [r.get("name") for r in clean_data]
        test("Alice passed validation", "Alice Wonderland" in clean_names)
        test("Grace Hopper passed", "Grace Hopper" in clean_names)
        test("Patricia Bath normalized", "Patricia Bath" in clean_names)

        # Check that bad rows were rejected
        rejected_rows = [r for _, r, _ in errors_log]
        rejected_names = [r.get("name", "") for r in rejected_rows]
        has_rejected_noname = any(not n for n in rejected_names)
        test("Nameless row was rejected", has_rejected_noname or
             any("name" in str(errs).lower() for _, _, errs in errors_log))

        # Check output files exist
        output_path = Path("pipeline_output")
        test("JSON output file exists", (output_path / "clean_data.json").exists())
        test("CSV output file exists", (output_path / "clean_data.csv").exists())

    except Exception as e:
        test(f"Pipeline runs without crashing (got: {e})", False)

    # --- Report test ---
    print("\n  📋 Report Tests:")
    try:
        report = generate_report(clean_data, errors_log)
        if report is not None:
            test("Report is a string", isinstance(report, str))
            test("Report mentions row counts", any(
                str(n) in report for n in [len(clean_data), len(errors_log)]
            ))
        else:
            test("generate_report returns a string (got None)", False)
    except Exception as e:
        test(f"Report generation works (got: {e})", False)

    # --- Final results ---
    print()
    print("=" * 60)
    total = passed + failed
    print(f"  🧪 PIPELINE RESULTS: {passed}/{total} tests passed")
    print("=" * 60)

    if failed == 0 and passed > 0:
        print("  🏭 PIPELINE MASTER — Your data is sparkling clean!")
    elif passed >= 20:
        print("  🔧 Almost there — a few edge cases to squash.")
    elif passed >= 15:
        print("  🛠  Solid plumbing — core pipeline is working.")
    elif passed >= 8:
        print("  🪠 Good progress — keep connecting the pipes.")
    else:
        print("  📦 Getting started — work through each section step by step.")
    print()
    print("  Hint available: hint('parse'), hint('clean'), hint('validate'),")
    print("                  hint('transform'), hint('output'), hint('logging')")
    print()


# ============================================================
# RUN EVERYTHING
# ============================================================

if __name__ == "__main__":
    run_tests()
