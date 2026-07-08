Parse the Apache access log located at `/app/access.log`. Analyze the traffic and generate a summary report.

Write your findings to `/app/report.json`. The output must be a valid JSON object containing exactly the following keys:
1. "total_requests": The total number of requests in the log (integer).
2. "unique_ips": The number of unique client IP addresses (integer).
3. "popular_page": The absolute path of the most frequently requested page (string).

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.