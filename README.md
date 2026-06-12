<div align="center">

# 🛡️ MODULAR PENETRATION TESTING TOOLKIT

### ⚡ Python-Powered Cybersecurity Assessment Suite ⚡

```
██████╗ ███████╗███╗   ██╗████████╗███████╗███████╗████████╗
██╔══██╗██╔════╝████╗  ██║╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝
██████╔╝█████╗  ██╔██╗ ██║   ██║   █████╗  ███████╗   ██║
██╔═══╝ ██╔══╝  ██║╚██╗██║   ██║   ██╔══╝  ╚════██║   ██║
██║     ███████╗██║ ╚████║   ██║   ███████╗███████║   ██║
╚═╝     ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚══════╝   ╚═╝
```

### 🔍 Scan • Enumerate • Analyze • Authenticate • Audit 🔐

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-Toolkit-red?style=for-the-badge)
![CLI](https://img.shields.io/badge/Interface-CLI-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

</div>

---

# 📖 Overview

The **Modular Penetration Testing Toolkit** is a Python-based cybersecurity project that combines multiple penetration testing utilities into a single, menu-driven application.

The toolkit simulates the initial stages of a security assessment by providing modules for:

🔎 Network Reconnaissance

📡 Service Enumeration

🔐 Cryptographic Hashing

👤 Authentication Verification

🎯 Password Auditing Simulation

Designed using a modular architecture, each security utility operates independently while being integrated through a centralized controller.

---

# 🎯 Project Objective

To develop a lightweight cybersecurity toolkit that demonstrates fundamental penetration testing concepts while showcasing:

* Python Programming
* Socket Programming
* Cryptographic Hashing
* Authentication Mechanisms
* Modular Software Design
* Security Assessment Workflows

---

# 🏗️ System Architecture

```text
                    ┌─────────────────┐
                    │     User        │
                    └────────┬────────┘
                             │
                             ▼
                 ┌──────────────────────┐
                 │      main.py         │
                 │   Menu Controller    │
                 └────────┬─────────────┘
                          │
      ┌───────────────────┼───────────────────┐
      │                   │                   │
      ▼                   ▼                   ▼

┌────────────┐    ┌────────────┐    ┌────────────┐
│ Port       │    │ Banner     │    │ Hash       │
│ Scanner    │    │ Grabber    │    │ Generator  │
└────────────┘    └────────────┘    └────────────┘

      │                   │
      ▼                   ▼

Open Ports       Service Information


      ┌───────────────────┼───────────────────┐
      │                                       │
      ▼                                       ▼

┌────────────┐                      ┌────────────┐
│ Auth       │                      │ Dictionary │
│ Tester     │                      │ Simulator  │
└────────────┘                      └────────────┘

      │                                       │
      ▼                                       ▼

 Login Status                     Password Audit Results
```

---

# ⚙️ Toolkit Modules

## 🔎 Port Scanner

Scans a specified TCP port range and identifies active/open ports.

### Use Cases

* Service Discovery
* Network Reconnaissance
* Initial Enumeration

### Example Output

```text
[OPEN] Port 80
[OPEN] Port 443
[OPEN] Port 3306
```

---

## 📡 Banner Grabber

Attempts to connect to a service and retrieve identifying banner information.

### Example

```text
220 FTP Server Ready
```

### Use Cases

* Service Identification
* Version Discovery
* Enumeration

---

## 🔐 Hash Generator

Generates cryptographic hashes using:

* MD5
* SHA-256

### Example

```text
Input : CyberSecurity

MD5:
4d9a9f...

SHA256:
0f7a41...
```

---

## 👤 Authentication Tester

Simulates credential validation against a predefined authentication system.

### Example

```text
Username : admin
Password : password123

Login Successful
```

---

## 🎯 Dictionary Attack Simulator

Demonstrates how weak passwords can be discovered using a predefined password list in a controlled environment.

### Example

```text
Attempt 1 : admin
Attempt 2 : welcome
Attempt 3 : password123

PASSWORD FOUND
```

### Demonstrates

* Password Auditing
* Credential Security Concepts
* Dictionary Attack Methodology

---

# 🔄 Workflow

```text
Start
  │
  ▼
Launch Toolkit
  │
  ▼
Display Main Menu
  │
  ▼
Select Module
  │
  ├── Port Scanner
  │
  ├── Banner Grabber
  │
  ├── Hash Generator
  │
  ├── Authentication Tester
  │
  └── Dictionary Simulator
  │
  ▼
Execute Module
  │
  ▼
Display Results
  │
  ▼
Return to Menu
  │
  ▼
Exit
```

---

# 📂 Project Structure

```text
pentest_toolkit/
│
├── main.py
│
├── modules/
│   ├── __init__.py
│   ├── port_scanner.py
│   ├── banner_grabber.py
│   ├── hash_generator.py
│   ├── auth_tester.py
│   └── brute_forcer.py
│
├── wordlist.txt
│
└── README.md
```

---

# 🚀 Getting Started

### Clone Repository

```bash
git clone <repository-url>
cd pentest_toolkit
```

### Run Application

```bash
python main.py
```

---

# 🧠 Skills Demonstrated

| Domain               | Concepts                         |
| -------------------- | -------------------------------- |
| Networking           | TCP Communication, Port Scanning |
| Cybersecurity        | Enumeration, Service Discovery   |
| Cryptography         | MD5, SHA-256                     |
| Authentication       | Credential Verification          |
| Security Assessment  | Password Auditing                |
| Software Engineering | Modular Architecture             |

---

# 📈 Future Enhancements

* Multi-threaded Port Scanner
* Vulnerability Scanner Module
* Network Packet Analyzer
* PDF Report Generation
* GUI Dashboard
* Logging & Audit Reports
* Real-Time Monitoring
* Export Scan Results

---

# ⚠️ Educational Disclaimer

This toolkit was developed solely for educational, research, and cybersecurity learning purposes. The password auditing module operates exclusively against a locally simulated authentication system and is intended to demonstrate password security concepts in a controlled environment.

---
