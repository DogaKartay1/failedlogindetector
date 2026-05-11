# Failed Login Detector
# Amac: Log dosyasindan basarisiz giris denemelerini tespit etmek
# ve supheli IP adreslerini raporlamak

# -*- coding: utf-8 -*-
import re
from collections import defaultdict
from datetime import datetime

# -----------------------------
# Ayarlar
# -----------------------------
LOG_FILE = "auth.log"      # Linux auth log ornegi
FAILED_LIMIT = 5           # Kac basarisiz deneme supheli sayilacak
TIME_WINDOW_MIN = 10       # Dakika bazli zaman araligi

# -----------------------------
# Regex: basarisiz login satirlarini yakalar
# Ornek satir:
# Jun 10 12:45:01 server sshd[1234]: Failed password for invalid user admin from 192.168.1.10 port 22 ssh2
# -----------------------------
FAILED_REGEX = re.compile(
    r"(?P<month>\w+)\s+(?P<day>\d+)\s+(?P<time>\d+:\d+:\d+).*Failed password.*from (?P<ip>\d+\.\d+\.\d+\.\d+)"
)

# -----------------------------
# Yardimci fonksiyonlar
# -----------------------------

def parse_time(month, day, time_str):
    """Log zamanini datetime objesine cevirir (yil varsayilan: 2025)"""
    return datetime.strptime(
        f"2025 {month} {day} {time_str}",
        "%Y %b %d %H:%M:%S"
    )

# -----------------------------
# Ana analiz
# -----------------------------

def detect_failed_logins():
    attempts = defaultdict(list)  # {ip: [datetime, datetime, ...]}

    with open(LOG_FILE, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            match = FAILED_REGEX.search(line)
            if match:
                log_time = parse_time(
                    match.group("month"),
                    match.group("day"),
                    match.group("time")
                )
                ip = match.group("ip")
                attempts[ip].append(log_time)

    suspicious_ips = {}

    for ip, times in attempts.items():
        times.sort()
        for i in range(len(times)):
            start = times[i]
            count = 1

            for t in times[i + 1:]:
                diff = (t - start).total_seconds() / 60
                if diff <= TIME_WINDOW_MIN:
                    count += 1
                else:
                    break

            if count >= FAILED_LIMIT:
                suspicious_ips[ip] = count
                break

    return suspicious_ips

# -----------------------------
# Calistirma
# -----------------------------

if __name__ == "__main__":
    results = detect_failed_logins()

    if results:
        print("SUPHELI BASARISIZ GIRIS DENEMELERI:\n")
        for ip, count in results.items():
            print(f"IP: {ip} | Basarisiz Deneme: {count}")
    else:
        print("Supheli bir durum tespit edilmedi.")

"""
NASIL KULLANILIR?
1) auth.log dosyasini ayni klasore koy
2) python failed_login_detector.py

PROJEYI GELISTIRME FIKIRLERI:
- Gercek zamanli izleme (tail -f)
- Email veya Telegram alarmi
- IP blacklist (iptables)
- Basarili login olunca sayaci sifirlama
"""
