from datetime import datetime, timedelta
import random

LOG_FILE = "auth.log"

ips = [
    "192.168.1.100",
    "192.168.1.101",
    "10.0.0.5"
]

now = datetime.now()

with open(LOG_FILE, "w", encoding="utf-8") as f:
    for i in range(7):
        time = now - timedelta(minutes=7 - i)
        month = time.strftime("%b")
        day = time.day
        hour = time.strftime("%H:%M:%S")

        ip = random.choice(ips)

        log_line = (
            f"{month} {day} {hour} server sshd[1234]: "
            f"Failed password for invalid user test from {ip} port 22 ssh2\n"
        )

        f.write(log_line)

print("Test auth.log olusturuldu (fake failed login).")
