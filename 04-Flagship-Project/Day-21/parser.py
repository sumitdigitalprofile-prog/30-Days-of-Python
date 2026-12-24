import re

def parse_log(line):
    pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\d+\.\d+\.\d+\.\d+) (\w+)"
    match = re.fullmatch(pattern, line.strip())
    if match:
        return match.groups()
    return None
