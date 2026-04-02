#!/usr/bin/env python3

import dataclasses
import json
import sys
from enum import Enum
from pathlib import Path
from typing import List

class TestStatus(Enum):
    """The test status enum."""
    PASSED = 1
    FAILED = 2
    SKIPPED = 3
    ERROR = 4

@dataclasses.dataclass
class TestResult:
    """The test result dataclass."""
    name: str
    status: TestStatus

### DO NOT MODIFY THE CODE ABOVE ###
### Implement the parsing logic below ###

def parse_test_output(stdout_content: str, stderr_content: str) -> List[TestResult]:
    """
    Parse pytest -v output and extract test results.
    Preserves actual statuses: PASSED, FAILED, SKIPPED, ERROR.
    """
    import re

    results = []
    seen = {}
    combined = stdout_content + "\n" + stderr_content

    # Pattern 1: standard pytest -v line
    # e.g. tests/test_foo.py::TestClass::test_method PASSED [ 10%]
    trailing = re.compile(
        r'^(tests/\S+::\S+)\s+(PASSED|FAILED|ERROR|SKIPPED)',
        re.MULTILINE,
    )

    for match in trailing.finditer(combined):
        test_name = match.group(1).strip()
        status_str = match.group(2)
        seen[test_name] = status_str

    # Pattern 2: summary lines
    # e.g. FAILED tests/test_foo.py::TestClass::test_method - reason
    leading = re.compile(
        r'^(PASSED|FAILED|ERROR|SKIPPED)\s+(tests/\S+::\S+)',
        re.MULTILINE,
    )

    for match in leading.finditer(combined):
        test_name = match.group(2).strip().rstrip(' -')
        status_str = match.group(1)
        if test_name not in seen:
            seen[test_name] = status_str

    # Build results with actual statuses
    for test_name, status_str in seen.items():
        status = TestStatus[status_str]
        results.append(TestResult(name=test_name, status=status))

    return results

### Implement the parsing logic above ###
### DO NOT MODIFY THE CODE BELOW ###

def export_to_json(results: List[TestResult], output_path: Path) -> None:
    json_results = {
        'tests': [
            {'name': result.name, 'status': result.status.name} for result in results
        ]
    }
    with open(output_path, 'w') as f:
        json.dump(json_results, f, indent=2)

def main(stdout_path: Path, stderr_path: Path, output_path: Path) -> None:
    with open(stdout_path) as f:
        stdout_content = f.read()
    with open(stderr_path) as f:
        stderr_content = f.read()

    results = parse_test_output(stdout_content, stderr_content)
    export_to_json(results, output_path)

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print('Usage: python parsing.py <stdout_file> <stderr_file> <output_json>')
        sys.exit(1)

    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
