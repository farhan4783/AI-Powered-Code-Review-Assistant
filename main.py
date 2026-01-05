from src.analyzer import analyze_code
from src.reporter import generate_report

FILE_TO_ANALYZE = "samples/bad_code.py"
REPORT_PATH = "reports/report.md"

issues, tree = analyze_code(FILE_TO_ANALYZE)
generate_report(issues, tree, REPORT_PATH)

print("✅ Code review completed")
print(f"📄 Report generated at {REPORT_PATH}")
