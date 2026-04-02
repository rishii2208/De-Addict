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
    Parse pytest -v output lines of the form:
        tests/test_foo.py::TestClass::test_method PASSED  [ XX%]
    """
    import re

    results = []
    seen = {}
    combined = stdout_content + "\n" + stderr_content

    trailing_status_pattern = re.compile(
        r"^(tests/.+?)\s+(PASSED|FAILED|ERROR|SKIPPED)",
        re.MULTILINE,
    )

    leading_status_pattern = re.compile(
        r"^(PASSED|FAILED|ERROR|SKIPPED)\s+(tests/.+?)(?:\s+-.*)?$",
        re.MULTILINE,
    )

    def normalize_status(status_str: str) -> TestStatus:
        if status_str in ("ERROR", "SKIPPED"):
            status_str = "FAILED"
        return TestStatus[status_str]

    for pattern, name_group, status_group in (
        (trailing_status_pattern, 1, 2),
        (leading_status_pattern, 2, 1),
    ):
        for match in pattern.finditer(combined):
            test_name = match.group(name_group).strip()
            status = normalize_status(match.group(status_group))
            seen[test_name] = status

    for test_name, status in seen.items():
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