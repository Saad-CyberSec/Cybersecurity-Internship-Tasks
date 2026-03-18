# Task 1: Basic Network Sniffer (Python)

### Project Overview
This project is a Python-based network sniffer developed using the **Scapy** library. It captures real-time network traffic and analyzes IP packets to help understand how data flows on a network and how network packets are structured.

### Technical Requirements
* **Language:** Python 3.x
* **Library:** Scapy (`pip install scapy`)
* **Driver:** Npcap (Installed in WinPcap API-compatible Mode)
* **Privileges:** Administrative access is required to capture packets.

### Key Features
1. **Packet Capture:** Intercepts live packets from the network interface.
2. **Protocol Identification:** Identifies TCP, UDP, and ICMP protocols.
3. **Traffic Analysis:** Extracts Source/Destination IP addresses and Port numbers.
4. **Payload Preview:** Provides a preview of the Raw data (payload) if available.
5. **Timestamping:** Every packet is logged with the exact time of capture.

### How to Run
1. Run your IDE (VS Code) or Terminal as **Administrator**.
2. Ensure **Npcap** and **Scapy** are installed.
3. Execute the command: `python sniffer.py`
4. Generate traffic by browsing any website.

### Ethical Disclaimer
This tool is for educational and internship purposes only. Unauthorized network sniffing is strictly prohibited and illegal.