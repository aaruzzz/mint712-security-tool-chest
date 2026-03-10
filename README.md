# 🧰 Aarush's IT Tool Chest

### Python Network Utility Suite (MINT 712 - University of Alberta)

A modular **network diagnostics and analysis toolkit** developed in Python for the **MINT 712** course at the **University of Alberta**.

This project implements several classic networking tools **from scratch using socket programming** including a **threaded TCP port scanner**, **UDP-based ping**, **ICMP traceroute**, **DNS lookup** and a **WHOIS client**.

The goal of this assignment was to understand **how real network tools operate internally** rather than relying on existing utilities.

---

## 🚀 Features

| Tool                   | Description                                                          |
| ---------------------- | -------------------------------------------------------------------- |
| 🔍 **Port Scanner**    | Multi-threaded TCP port scanner supporting IP ranges and port ranges |
| 📡 **UDP Ping**        | Sends UDP probes and listens for ICMP Port Unreachable responses     |
| 🌍 **ICMP Traceroute** | Discovers network path using TTL-limited ICMP Echo Requests          |
| 🔎 **NSLookup**        | Performs forward and reverse DNS lookups                             |
| 📜 **WHOIS Lookup**    | Queries WHOIS servers to retrieve domain/IP registration data        |

---

## ⚙️ Technical Highlights

* Implemented using **low-level Python socket programming**
* **Threaded TCP scanning** using Python threading
* **Raw ICMP sockets** for network probing
* **TTL manipulation** for traceroute
* **DNS resolution** via system resolver
* **WHOIS queries** via TCP port 43
* Modular architecture with reusable utilities
* Input validation and error handling

---

## 🧱 Project Structure

```
mint712-network-tool-chest
│
├── main.py                # CLI entry point and menu system
├── port_scanner.py        # Threaded TCP port scanner
├── udp_ping.py            # UDP ping implementation
├── traceroute_icmp.py     # ICMP traceroute utility
├── nslookup.py            # DNS lookup tool
├── whois_lookup.py        # WHOIS client
├── utils.py               # Shared helper functions
│
└── README.md
```

---

## 🖥️ Example CLI Interface

```
--------- Aarush's IT Tool Chest ---------
--------------- Main Menu ----------------
1) Port Scanner
2) UDP Ping
3) ICMP Traceroute
4) NSLookup
5) WHOIS
6) Under Development
0) Exit
```

---

# 📸 Screenshots

### Starting the Tool

![Program Start](screenshots/start.png)

```
python3 main.py
```

---

### Running Port Scanner

![Port Scanner](screenshots/port_scanner.png)

---

### UDP Ping (Requires sudo)

![UDP Ping](screenshots/udp_ping.png)

```
sudo python3 main.py
```

---

### ICMP Traceroute (Requires sudo)

![Traceroute](screenshots/traceroute.png)

---

### DNS Lookup

![NSLookup](screenshots/nslookup.png)

---

### WHOIS Lookup

![WHOIS](screenshots/whois.png)

---

# 🛠️ Installation

Clone the repository:

```bash
git clone https://github.com/aaruzzz/mint712-security-tool-chest.git
cd mint712-network-tool-chest
```

Run the application:

```bash
python3 main.py
```

---

# 🔐 Administrator Privileges

Some tools require **raw socket access** which typically needs administrator privileges.

These include:

* UDP Ping
* ICMP Traceroute

Run with sudo:

```bash
sudo python3 main.py
```

---

# 🧠 Networking Concepts Demonstrated

This project demonstrates understanding of:

* TCP connection scanning
* UDP probing
* ICMP message types
* TTL-based routing discovery
* DNS resolution
* WHOIS protocol
* Socket programming
* Threading and concurrency
* Network diagnostics

---

# 📚 Academic Context

This project was developed as **Assignment for MINT 712**:

**Course:** Internet Security
**University:** University of Alberta
**Instructor:** Leonard Rogers

The assignment required implementing **custom network tools from scratch** using Python.

---

# 🧑‍💻 Author

**Aarush Timalsina**

MSc Internetworking (MINT)
University of Alberta

* LinkedIn: *https://www.linkedin.com/in/aaruzzz/*
* GitHub: *https://github.com/aaruzzz/*

---

# 🔮 Future Improvements

Planned extensions for this toolkit:

* ICMP Ping implementation
* DNS record query tool
* Banner grabbing
* OS fingerprinting
* Parallel IP scanning
* IPv6 support

---

# ⭐ Why This Project Matters

Many popular networking tools (e.g. **nmap**, **traceroute**, **ping**) are built on the same fundamental principles implemented here.

Building these tools from scratch helps understand:
* **how network diagnostics actually work**
* **how operating systems handle sockets**
* **how packets move through networks**

---

# 📜 License

This project is intended for **educational and academic purposes**.

---

# 💡 Final Notes

If you are studying networking or security, try extending this tool with additional features such as:
* packet crafting
* vulnerability scanning
* DNS record enumeration
* network mapping
