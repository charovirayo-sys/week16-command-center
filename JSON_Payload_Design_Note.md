@"
# JSON Payload Design Note — Week 16: Remote Command Center

## 1. Endpoint Details
- **URL:** GET http://127.0.0.1:8000/api/metrics/
- **View Function:** system_metrics(request) in api/views.py
- **Response Type:** Django JsonResponse (application/json, HTTP 200 OK)
- **Purpose:** Provides the latest system health information from the Django backend to the Tkinter desktop application. This allows the desktop client to retrieve and display the server's current operational status and metrics.

## 2. JSON Payload Schema
The API returns the following JSON data containing the system's current information:

```json
{
  "system_status": "ONLINE",
  "active_nodes": 8,
  "cpu_usage_percent": 34.5,
  "pending_alerts": 2,
  "last_checked": "2026-12-08 02:36:57"
}