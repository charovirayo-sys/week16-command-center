import tkinter as tk
import requests

API_URL = "http://127.0.0.1:8000/api/metrics/"

def fetch_metrics():
    try:
        response = requests.get(API_URL, timeout=5)
        if response.status_code == 200:
            data = response.json()
            status_var.set(f"System Status: {data['system_status']}")
            nodes_var.set(f"Active Nodes: {data['active_nodes']}")
            cpu_var.set(f"CPU Load: {data['cpu_usage_percent']}%")
            alerts_var.set(f"Pending Alerts: {data['pending_alerts']}")
            time_var.set(f"Last Updated: {data['last_checked']}")
            error_var.set("")
        else:
            error_var.set(f"Server Error: HTTP {response.status_code}")
    except requests.exceptions.ConnectionError:
        status_var.set("System Status: OFFLINE")
        error_var.set("Error: Django server is unreachable.")
    except requests.exceptions.RequestException as e:
        error_var.set(f"Request failed: {e}")

root = tk.Tk()
root.title("Remote Command Center")
root.geometry("380x280")
root.resizable(False, False)

tk.Label(root, text="Remote Command Center", font=("Arial", 14, "bold")).pack(pady=10)

status_var = tk.StringVar(value="System Status: Waiting...")
nodes_var = tk.StringVar(value="Active Nodes: --")
cpu_var = tk.StringVar(value="CPU Load: --")
alerts_var = tk.StringVar(value="Pending Alerts: --")
time_var = tk.StringVar(value="Last Updated: --")
error_var = tk.StringVar(value="")

tk.Label(root, textvariable=status_var, font=("Arial", 11, "bold")).pack(pady=3)
tk.Label(root, textvariable=nodes_var, font=("Arial", 10)).pack(pady=2)
tk.Label(root, textvariable=cpu_var, font=("Arial", 10)).pack(pady=2)
tk.Label(root, textvariable=alerts_var, font=("Arial", 10)).pack(pady=2)
tk.Label(root, textvariable=time_var, font=("Arial", 9, "italic")).pack(pady=5)

tk.Button(root, text="Refresh Data", command=fetch_metrics, width=18, bg="#1f4e78", fg="white").pack(pady=10)
tk.Label(root, textvariable=error_var, fg="red", font=("Arial", 9)).pack()

fetch_metrics()
root.mainloop()