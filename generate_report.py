import json
import os
import xml.etree.ElementTree as ET

root = ET.parse("test-results.xml").getroot()
s = root if root.tag == "testsuite" else root.find("testsuite")
t, f, e, k = (int(s.get(x, 0)) for x in ("tests", "failures", "errors", "skipped"))
cases = []
for c in s.iter("testcase"):
    bad = c.find("failure") is not None or c.find("error") is not None
    cases.append({"name": c.get("name"), "result": "failed" if bad else "passed"})
report = {
    "job": os.environ.get("JOB_NAME"),
    "build_number": os.environ.get("BUILD_NUMBER"),
    "agent": os.environ.get("NODE_NAME"),
    "total": t, "passed": t - f - e - k, "failed": f + e, "skipped": k,
    "status": "FAILED" if f + e else "PASSED",
    "tests": cases,
}
json.dump(report, open("report.json", "w"), indent=2)
print(json.dumps(report, indent=2))
