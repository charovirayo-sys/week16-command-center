# Week 16: Remote Command Center (Desktop-to-Web API)

## Project Overview

The **Remote Command Center** is a simple full-stack project that connects a Tkinter desktop application to a Django backend using HTTP requests. The Django backend provides system information in JSON format, while the Tkinter application retrieves and displays that information in a user-friendly interface.

The project demonstrates how a desktop application can communicate with a web API, retrieve updated data, and handle connection problems.

## Project Structure

- **`backend/`** – Contains the main Django project settings and URL configuration.
- **`api/`** – Handles the API endpoint through `views.py` and sends system information as a JSON response.
- **`command_center_gui.py`** – Contains the Tkinter desktop application, which connects to the Django API, retrieves the JSON data, and displays it with connection status and error handling.

## Setup and Running the Project

### 1. Start the Django Backend

First, open PowerShell in your project folder (`command_center_lab`). Run the following command to start the Django development server:

```powershell
py -3.12 manage.py runserver
```

Once the server is running, open your browser and visit the following link to check if the API is working:

`http://127.0.0.1:8000/api/metrics/`

If everything is working correctly, the browser should display the system information in JSON format.

### 2. Run the Tkinter Desktop Application

Open a second PowerShell window in the same project folder. Run this command to launch the desktop application:

```powershell
py -3.12 command_center_gui.py
```

After the application opens, click **Refresh Data** to retrieve the latest information from the Django backend.

You can also test how the application handles connection problems by stopping the Django server using `Ctrl + C`. The desktop application should display a connection error instead of crashing.

## JSON Payload Design

The Django API uses a GET request to provide system information to the Tkinter application.

**API Endpoint:**

`http://127.0.0.1:8000/api/metrics/`

The API returns the following information:

- **`system_status` (string)** – Shows the current server status, such as `"ONLINE"`.
- **`active_nodes` (integer)** – Displays the number of currently active nodes. The sample value is `8`.
- **`cpu_usage_percent` (float)** – Shows the current CPU usage percentage, with a sample value of `34.5`.
- **`pending_alerts` (integer)** – Displays the number of alerts that still need attention. The sample value is `2`.
- **`last_checked` (string)** – Shows the date and time when the system information was last generated, following the `YYYY-MM-DD HH:MM:SS` format.

## Error Handling and Reliability

To make the application more reliable, the Tkinter client checks the server's response before processing the JSON data. It only reads the response when the status code is `200`, which means the request was successful.

It also handles `requests.exceptions.ConnectionError` to detect when the Django server cannot be reached. This allows the application to show an appropriate error message when the backend is offline instead of suddenly closing or crashing.

Overall, this project demonstrates how a desktop application and a web-based backend can work together to exchange information using a simple API.
