import json
import re
from collections import Counter
from pathlib import Path

INPUT_PATH = Path("/app/access.log")
OUTPUT_PATH = Path("/app/report.json")
REQUEST_PATTERN = re.compile(r'"[A-Z]+\s+(\S+)\s+HTTP/[^\"]+"')


def main() -> None:
    path_counts: Counter[str] = Counter()
    unique_ips: set[str] = set()
    total_requests = 0

    with INPUT_PATH.open(encoding="utf-8") as access_log:
        for raw_line in access_log:
            line = raw_line.strip()
            if not line:
                continue

            fields = line.split()
            if not fields:
                continue

            total_requests += 1
            unique_ips.add(fields[0])

            match = REQUEST_PATTERN.search(line)
            if match:
                path_counts[match.group(1)] += 1

    if not path_counts:
        raise ValueError("No request paths were found in /app/access.log")

    report = {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": path_counts.most_common(1)[0][0],
    }

    with OUTPUT_PATH.open("w", encoding="utf-8") as output_file:
        json.dump(report, output_file, sort_keys=True)
        output_file.write("\n")


if __name__ == "__main__":
    main()
