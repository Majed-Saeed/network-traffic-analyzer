# 🚀 Network Traffic Analyzer

A Python-based tool for analyzing network traffic captured using Wireshark.
This project demonstrates practical skills in network analysis, packet inspection, and basic cybersecurity concepts.

---

## 🔍 Overview

This tool processes `.pcap` / `.pcapng` files and extracts useful insights such as:

* Most active IP addresses
* Local vs external traffic classification
* DNS queries from captured packets

---

## ⚙️ Features

* 📊 IP traffic analysis (Top talkers)
* 🌐 Local vs External IP detection
* 🔎 DNS query extraction
* 🧠 Clean and readable output for quick analysis

---

## 🛠️ Technologies Used

* Python 3
* Scapy (packet analysis library)
* Wireshark (traffic capture)

---

## ▶️ How to Use

1. Capture traffic using Wireshark
2. Save file as `.pcap` or `.pcapng`
3. Run the script:

```bash
python analyzer.py
```

4. Enter file name:

```
test.pcapng
```

---

## 📌 Example Output

```
[LOCAL] 192.168.x.x
[EXTERNAL] 142.x.x.x

DNS Queries:
- google.com
- discord.com
```

---

▶️ How to Use
Capture traffic using Wireshark
Save file as .pcap or .pcapng
Run the script:
python analyzer.py
Enter file name:
test.pcapng

## ⚠️ Privacy Note

PCAP files are NOT included in this repository to protect privacy and sensitive data.

---

## 📈 Future Improvements

* Suspicious IP detection
* Real-time traffic analysis
* GUI / Web dashboard
* Integration with threat intelligence APIs

---

## 👨‍💻 Author

Aspiring Cybersecurity & Network Engineer
Focused on practical, hands-on learning and real-world tools.

---

## ⭐ Why This Project Matters

This project reflects:

* Understanding of network protocols (IP, DNS, TCP)
* Ability to analyze real traffic data
* Practical cybersecurity mindset

---
