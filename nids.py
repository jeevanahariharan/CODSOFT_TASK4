# Simple Network Intrusion Detection System
# Educational demo using sample network events

suspicious_events = [
    "Multiple failed login attempts",
    "Unknown device connection",
    "Normal web browsing",
    "Unusual network traffic"
]

for event in suspicious_events:
    print("\nEvent:", event)

    if event in [
        "Multiple failed login attempts",
        "Unknown device connection",
        "Unusual network traffic"
    ]:
        print("ALERT: Suspicious activity detected!")
    else:
        print("STATUS: Normal activity")