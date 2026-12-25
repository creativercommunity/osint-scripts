import os
import socket


def scan_ports():
    folder = "scan_results"
    if not os.path.exists(folder):
        os.mkdir(folder)

    target = input("\nEnter target domain or IP (e.g. scanme.nmap.org): ").strip()

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("[-] Error: could not resolve target host.")
        return

    file_path = os.path.join(folder, f"{target}.txt")
    ports_to_check = (21, 22, 25, 53, 80, 443, 3306, 8080)

    print(f"\n[*] Scanning TCP ports for {target} ({target_ip})...\n")

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(f"TCP Port Scan Report for {target} ({target_ip})\n")
        f.write("-" * 45 + "\n")

    for port in ports_to_check:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.0)
        result = sock.connect_ex((target_ip, port))

        if result == 0:
            print(f"[+] Port {port}: OPEN")
            with open(file_path, "a", encoding="utf-8") as f:
                f.write(f"[+] Port {port}: OPEN\n")

            try:
                banner = sock.recv(1024).decode().strip()
                if banner:
                    print(f"    └── Banner: {banner}")
                    with open(file_path, "a", encoding="utf-8") as f:
                        f.write(f"    └── Banner: {banner}\n")
            except:
                pass
        else:
            print(f"[-] Port {port}: closed")

        sock.close()

    print(f"\n[✔] Scan finished! Results saved to: {file_path}")