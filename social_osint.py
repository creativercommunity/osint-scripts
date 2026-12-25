import os
import json
import requests


def check_nickname():
    base_folder = "osint_reports"
    if not os.path.exists(base_folder):
        os.mkdir(base_folder)

    sites = {
        "GitHub": {
            "url": "https://github.com" + "{}",
            "error_text": "Not Found"
        },
        "Telegram": {
            "url": "https://t.me" + "{}",
            "error_text": "If you have Telegram, you can contact"
        },
        "Steam": {
            "url": "https://steamcommunity.com" + "{}",
            "error_text": "The specified profile could not be found"
        },
        "Reddit": {
            "url": "https://reddit.com" + "{}",
            "error_text": "Sorry, nobody on Reddit goes by that name"
        }
    }

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"
    }

    username = input("\nEnter target username: ").strip()

    user_folder = os.path.join(base_folder, username)
    if not os.path.exists(user_folder):
        os.mkdir(user_folder)

    found_profiles = {}
    print(f"\n[*] Searching digital footprint for '{username}'...\n")

    for site_name, data in sites.items():
        url = data["url"].format(username)
        error_text = data["error_text"]

        try:
            response = requests.get(url, headers=headers, timeout=5)

            if response.status_code == 200 and error_text not in response.text:
                print(f"[+] {site_name}: FOUND -> {url}")
                found_profiles[site_name] = url
            else:
                print(f"[-] {site_name}: not found")

        except requests.exceptions.RequestException:
            print(f"[!] {site_name}: connection error")

    report_path = os.path.join(user_folder, "report.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(found_profiles, f, ensure_ascii=False, indent=4)

    print(f"\n[✔] Scan complete! Accounts found: {len(found_profiles)}")
    print(f"[✔] Report saved to: {report_path}")
