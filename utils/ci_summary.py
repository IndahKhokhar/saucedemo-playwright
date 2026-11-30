"""Turns a pytest JUnit XML file into a Markdown table row for the GitHub Actions run summary.
Usage: python utils/ci_summary.py reports/junit-chromium.xml chromium"""
import sys
import xml.etree.ElementTree as ET
from datetime import datetime

path, browser = sys.argv[1], sys.argv[2]
root = ET.parse(path).getroot()
suite = root if root.tag == "testsuite" else root.find("testsuite")

total = int(suite.get("tests", 0))
failed = int(suite.get("failures", 0)) + int(suite.get("errors", 0))
skipped = int(suite.get("skipped", 0))
passed = total - failed - skipped
duration = float(suite.get("time", 0))
started = suite.get("timestamp", "")
try:
    started = datetime.fromisoformat(started).strftime("%d-%m-%Y %H:%M UTC")
except ValueError:
    pass

print(f"### Run summary – {browser}")
print("| Date / time | Browser | Total | Passed | Failed | Skipped | Duration |")
print("|---|---|---|---|---|---|---|")
print(f"| {started} | {browser} | {total} | {passed} | {failed} | {skipped} | {duration:.1f} s |")
