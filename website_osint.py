import os
import re
import socket
import requests


def scan_website(domain):
    print(f"\n[*] Starting full OSINT scan for target: {domain}...")

    report_lines = [f"=== FULL OSINT REPORT FOR: {domain} ===\n"]

    try:
        ip_address = socket.gethostbyname(domain)
        print(f"[+] Server IP address: {ip_address}")
        report_lines.append(f"Server IP: {ip_address}")
    except socket.gaierror:
        print("[-] Error: Could not resolve domain. Please check the spelling!")
        return

    try:
        geo_url = f"http://ip-api.com{ip_address}"
        geo_data = requests.get(geo_url, timeout=5).json()

        if geo_data.get("status") == "success":
            country = geo_data.get("country", "Unknown")
            city = geo_data.get("city", "Unknown")
            isp = geo_data.get("isp", "Unknown")

            print(f"[+] Server Location: {country}, {city}")
            print(f"[+] Hosting / ISP: {isp}")

            report_lines.append(f"Location: {country}, {city}")
            report_lines.append(f"ISP: {isp}")
    except requests.exceptions.RequestException:
        print("[!] Failed to retrieve IP geolocation.")

    try:
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        web_response = requests.get(f"https://{domain}", headers=headers, timeout=7)

        email_pattern = r"[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+"

        found_emails = list(set(re.findall(email_pattern, web_response.text)))

        if len(found_emails) > 0:
            print(f"[+] Unique emails found on page: {len(found_emails)}")
            report_lines.append("\nFound Email Addresses:")
            for email in found_emails:
                print(f"    -> {email}")
                report_lines.append(f" - {email}")
        else:
            print("[-] No public email addresses found on the main page.")
            report_lines.append("\nEmail addresses: None found")

    except requests.exceptions.RequestException:
        print("[!] Website blocked scraping or failed to respond over HTTPS.")

    if not os.path.exists("osint_reports"):
        os.mkdir("osint_reports")

    file_path = os.path.join("osint_reports", f"{domain}_report.txt")

    with open(file_path, "w", encoding="utf-8") as file:
        for line in report_lines:
            file.write(line + "\n")

    print(f"\n[✔] Scan complete! Full report saved to: {file_path}")


if __name__ == "__main__":
    print("=== Web Recon OSINT Scanner v1.0 ===")
    target_domain = input("Enter target domain (without https://, e.g. wikipedia.org): ").strip()

    target_domain = target_domain.replace("https://", "").replace("http://", "").split("/")[0]

    if not target_domain:
        print("[!] Domain cannot be empty!")
    else:
        scan_website(target_domain)
