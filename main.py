import os
import socket
import whois
import social_osint
import port_scanner


def domain_osint():
    if not os.path.exists("domain_reports"):
        os.mkdir("domain_reports")

    target = input("Enter domain for full recon: ").strip()

    file_path = os.path.join("domain_reports", f"{target}.txt")

    ip = socket.gethostbyname(target)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(f"Target: {target}\n")
        f.write(f"IP-address: {ip}\n")

    domain_info = whois.whois(target)
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(f"Registrar: {domain_info.registrar}\n")
        f.write(f"Creation date: {domain_info.creation_date}\n")
    print(f"[✓] Done! Report saved to {file_path}")
while True:
    print("\n" + "=" * 32)
    print("  OSINT MULTI-TOOL v1.0")
    print("=" * 32)
    print("[1] Domain Recon (IP + WHOIS)")
    print("[2] Username Multi-Checker")
    print("[3] TCP Port Scanner")
    print("[0] Exit")

    choice = input("\nSelect an option: ").strip()

    if choice == "1":
        domain_osint()
    elif choice == "2":
        social_osint.check_nickname()
    elif choice == "3":
        port_scanner.scan_ports()
    elif choice == "0":
        print("Exiting program. Goodbye!")
        break
    else:
        print("[-] Invalid option. Please try again.")