# 🔍 Service Enumeration Tool

A professional CLI-based Service Enumeration Tool built using Python and Nmap.
This tool helps identify open ports, running services, and versions on a target system.

---

## 🚀 Features

* ✅ Menu-driven CLI interface
* 🎨 Colored output for readability
* 🔍 Multiple scan modes:

  * Basic Scan
  * Service Version Detection
  * Vulnerability Scan (NSE)
* 📄 Report saving (TXT format)
* ⚡ Fast and efficient scanning

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/service-enum-tool.git
cd service-enum-tool
```

### 2. Create virtual environment

```bash
python3 -m venv enumenv
source enumenv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Nmap

```bash
sudo apt install nmap
```

---

## ▶️ Usage

```bash
python3 enum_tool.py
```

Then:

* Enter target IP/domain
* Choose scan type

---

## 📊 Example Output

```
Host: 192.168.1.1
State: up

Port: 22
Service: ssh
Product: OpenSSH
Version: 8.2p1
```

---

## ⚠️ Disclaimer

This tool is intended for:

* Educational purposes
* Authorized penetration testing

Do NOT use this tool on networks without permission.

---

## 👨‍💻 Author

Muhammed Riswan EP
(Pentest Intern)

---

## 📜 License

This project is licensed under the MIT License.
