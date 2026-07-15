Analyze the Apache-style access log at `/app/access.log` and save a traffic summary as JSON at `/app/report.json`.

1. Create `/app/report.json` as a valid JSON object containing exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
2. Set `total_requests` to the number of non-empty request records in `/app/access.log`, represented as a JSON integer.
3. Set `unique_ips` to the number of distinct client IP addresses in `/app/access.log`, represented as a JSON integer.
4. Set `top_path` to the request path that appears most often in `/app/access.log`, represented as a JSON string.
