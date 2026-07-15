An Apache-style access log is located at `/app/access.log`. Analyze it and write a

JSON summary report.



Success criteria:



1\. Create the file `/app/report.json` containing a single valid JSON object.

2\. The object must have an integer field `"total\_requests"`: the total number of

&#x20;  request lines in the log.

3\. The object must have an integer field `"unique\_ips"`: the number of distinct

&#x20;  client IP addresses appearing in the log.

4\. The object must have a string field `"top\_path"`: the request path that appears

&#x20;  most frequently in the log.



All values must be computed from `/app/access.log` as it exists in the container.



Example of the required shape (values are illustrative only):



&#x20;   {"total\_requests": 42, "unique\_ips": 7, "top\_path": "/home.html"}

