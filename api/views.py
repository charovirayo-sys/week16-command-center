# api/views.py
from django.http import JsonResponse
import datetime

def system_metrics(request):
    payload = {
        "system_status": "ONLINE",
        "active_nodes": 8,
        "cpu_usage_percent": 34.5,
        "pending_alerts": 2,
        "last_checked": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return JsonResponse(payload)