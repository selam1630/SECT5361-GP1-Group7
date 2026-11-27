
import csv
from datetime import datetime, timedelta

# File where the email activity logs will be saved
output_file = "logs/mail_audit.csv"

# Columns used in the CSV file
headers = [
    "timestamp",
    "timezone",
    "source",
    "user",
    "event",
    "detail"
]

# Create sample email accounts for 10 employees
employees = [
    f"employee{i}@abyssiniacargo.et"
    for i in range(1, 11)
]

# Different types of email activities
email_events = [
    "email_received",
    "email_sent",
    "email_opened",
    "attachment_downloaded",
    "email_deleted",
    "email_moved"
]

# List to store all email events
events = []

# Starting time for the email activities
start_time = datetime(2026, 11, 18, 0, 5, 0)

# Generate 70 normal email activities
for i in range(70):
    event_time = start_time + timedelta(minutes=12 * i)

    employee = employees[i % len(employees)]
    email_event = email_events[i % len(email_events)]

    events.append({
        "timestamp": event_time.strftime("%Y-%m-%d %H:%M:%S"),
        "timezone": "UTC",
        "source": "mail_server",
        "user": employee,
        "event": email_event,
        "detail": "result=success;folder=Inbox"
    })

# Add the suspicious mailbox rule created by the attacker
events.append({
    "timestamp": "2026-11-18 02:16:45",
    "timezone": "UTC",
    "source": "mail_server",
    "user": "finance.lead@abyssiniacargo.et",
    "event": "mailbox_rule_created",
    "detail": (
        "condition=subject_contains_invoice_or_payment;"
        "forward_to=billing-verify@aircargo-settlement.com;"
        "move_original_to=Deleted Items;"
        "visibility=hidden"
    )
})

# Arrange all events by their timestamps
events.sort(key=lambda event: event["timestamp"])

# Save all the events in the CSV file
with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=headers)

    writer.writeheader()
    writer.writerows(events)

# Show the result after creating the file
print("Mail audit logs created successfully!")
print(f"Total events: {len(events)}")
print(f"File: {output_file}")
