# OSINT Multi-Tool v1.0

A modular command-line OSINT & Network Reconnaissance tool written in Python. Built for educational purposes to automate basic intelligence gathering.

## Features
- **[1] Domain Recon:** Resolves IP addresses (`A` records) and fetches domain registration data (`WHOIS`).
- **[2] Username Multi-Checker:** Searches for target profiles across GitHub, Telegram, Steam, and Reddit with false-positive filtering.
- **[3] TCP Port Scanner:** Scans common TCP ports and performs banner grabbing on open services.
- **Auto-Reporting:** Automatically organizes and saves all scan results into structured folders (`domain_reports`, `osint_reports`, `scan_results`) in `.txt` and `.json` formats.

## Installation & Usage

1. Clone the repository or download the source code.
2. Install the required external libraries:
```bash
pip install requests python-whois
```
3. Run the main menu:
```bash
python main.py
```

## ⚠️ Disclaimer
This tool is created strictly for educational purposes and authorized security testing. Always obtain permission before scanning targets you do not own.
