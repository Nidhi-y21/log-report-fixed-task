Read the Apache-style log file at /app/access.log.
Produce a JSON report at /app/report.json containing exactly these keys:
  - total_requests: the total number of request lines in the log.
  - unique_ips: the number of distinct client IP addresses.
  - top_path: the most frequently requested path (the request target after the HTTP method).
The output must be valid JSON and include only the required report keys.
No additional files or console output are required beyond generating /app/report.json.
