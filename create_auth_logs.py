
import csv
from datetime import datetime, timedelta

# Name of the CSV file where the logs will be saved
output_file = "logs/auth_logs.csv"

# Columns for the authentication log file
headers = [
    "timestamp",
    "timezone",
    "source",
    "user",
    "event",
    "detail"
]

# Create 10 sample employee email accounts
employees = [
    f"employee{i}@abyssiniacargo.et"
    for i in range(1, 11)
]

# IP addresses used by normal employees
normal_ips = [
    f"198.51.100.{i}"
    for i in range(10, 20)
]

# List to keep all generated login events
events = []

# Starting time for generating normal login records
start_time = datetime(2026, 11, 18, 0, 10, 0)

# Generate 70 successful login events for employees
for i in range(70):
    event_time = start_time + timedelta(minutes=12 * i)

    employee = employees[i % len(employees)]
    ip_address = normal_ips[i % len(normal_ips)]

    events.append({
        "timestamp": event_time.strftime("%Y-%m-%d %H:%M:%S"),
        "timezone": "UTC",
        "source": "identity_provider",
        "user": employee,
        "event": "login_success",
        "detail": f"result=success;ip={ip_address};device=employee_workstation"
    })

# Add the suspicious login from the attacker's IP address
events.append({
    "timestamp": "2026-11-18 02:14:10",
    "timezone": "UTC",
    "source": "identity_provider",
    "user": "finance.lead@abyssiniacargo.et",
    "event": "login_success",
    "detail": "result=success;ip=185.220.101.45;device=unknown"
})

# Arrange all login events by date and time
events.sort(key=lambda event: event["timestamp"])

# Save the generated events into the CSV file
with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=headers)

    writer.writeheader()
    writer.writerows(events)

# Display a message after creating the log file
print("Authentication logs created successfully!")
print(f"Total events: {len(events)}")
print(f"File: {output_file}")
