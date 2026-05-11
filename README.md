# 🔐 Failed Login Detector

A Python-based cybersecurity project that detects suspicious failed SSH login attempts from Linux authentication logs (`auth.log`).

The project analyzes log files, counts repeated failed login attempts from the same IP address within a specific time window, and reports suspicious activity.

---

## 🚀 Project Overview

This project includes:

1. **Failed Login Detector**

   * Reads Linux authentication logs
   * Detects repeated failed SSH login attempts
   * Identifies suspicious IP addresses

2. **Fake Log Generator**

   * Generates sample `auth.log` files
   * Useful for testing the detector without a real server

---

## 📂 Project Files

```bash
failed_login_detector.py
generate_fake_logs.py
auth.log
README.md
```

---

## ⚙️ Technologies Used

* Python 3
* Regular Expressions (`re`)
* Collections (`defaultdict`)
* Datetime module

---

# 🛡️ Failed Login Detector

## 📌 Features

✅ Detects failed SSH login attempts
✅ Extracts attacker IP addresses
✅ Time-window based analysis
✅ Configurable thresholds
✅ Reports suspicious IPs
✅ Lightweight and beginner-friendly

---

## 🔍 How It Works

The detector searches for log entries like:

```text
Jun 10 12:45:01 server sshd[1234]: Failed password for invalid user admin from 192.168.1.10 port 22 ssh2
```

Using Regex, it extracts:

* Date and time
* IP address
* Failed login attempts

If an IP exceeds the configured failed login threshold within a time window, it is marked as suspicious.

---

## ⚙️ Configuration

Inside `failed_login_detector.py`:

```python
FAILED_LIMIT = 5
TIME_WINDOW_MIN = 10
```

* `FAILED_LIMIT`

  * Minimum failed attempts before an IP becomes suspicious

* `TIME_WINDOW_MIN`

  * Time interval in minutes

---

## ▶️ Running the Detector

### Step 1 — Generate Fake Logs

```bash
python generate_fake_logs.py
```

This creates a fake `auth.log` file for testing.

---

### Step 2 — Run the Detector

```bash
python failed_login_detector.py
```

---

## 📊 Example Output

```text
SUPHELI BASARISIZ GIRIS DENEMELERI:

IP: 192.168.1.100 | Basarisiz Deneme: 6
IP: 10.0.0.5 | Basarisiz Deneme: 5
```

---

# 🧪 Fake Log Generator

The fake log generator creates realistic SSH failed login records.

Example generated log:

```text
May 11 14:21:03 server sshd[1234]: Failed password for invalid user test from 192.168.1.100 port 22 ssh2
```

---

## 🎯 Purpose of Fake Logs

* Test the detector safely
* Simulate brute-force attacks
* Learn log analysis
* Practice cybersecurity concepts

---

# 🧠 Detection Logic

The project:

1. Reads all failed login attempts
2. Groups them by IP address
3. Checks how many attempts occurred within the configured time window
4. Flags suspicious IPs

---

# 📈 Possible Improvements

You can extend this project with:

* 🔴 Real-time monitoring (`tail -f`)
* 📧 Email alerts
* 📱 Telegram/Discord notifications
* 🚫 Automatic IP blocking using `iptables`
* 🌍 GeoIP location lookup
* 📊 Web dashboard with Flask
* 💾 SQLite or MongoDB storage
* 🧠 Machine Learning anomaly detection

---

# 🔐 Cybersecurity Concepts Used

* Log Analysis
* SSH Security
* Brute Force Detection
* Regex Parsing
* Incident Monitoring
* Threat Detection

---

# 🛠 Example Use Cases

* Linux server monitoring
* Cybersecurity learning projects
* SIEM practice
* SOC analyst portfolio project
* Intrusion detection basics

---

# 📄 License

This project is open-source and available under the MIT License.

---

# 👨‍💻 Author

Developed by **[Doğa Kartay]**
