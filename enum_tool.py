import nmap
import sys
from colorama import Fore, Style, init

init(autoreset=True)

nm = nmap.PortScanner()

# Banner
def banner():
    print(Fore.CYAN + """
=========================================
   SERVICE ENUMERATION TOOL 🔍
=========================================
    """)

# Scan function
def run_scan(target, scan_type):
    print(Fore.YELLOW + f"\n[+] Scanning {target}...\n")

    if scan_type == "1":
        args = "-sS -T4"
    elif scan_type == "2":
        args = "-sS -sV -T4"
    elif scan_type == "3":
        args = "-sS -sV --script=vuln -T4"
    else:
        print(Fore.RED + "Invalid option!")
        return

    try:
        nm.scan(hosts=target, arguments=args)
    except Exception as e:
        print(Fore.RED + f"Error: {e}")
        return

    output = ""

    for host in nm.all_hosts():
        print(Fore.GREEN + "=" * 50)
        print(Fore.GREEN + f"Host: {host}")
        print(Fore.GREEN + f"State: {nm[host].state()}")
        print(Fore.GREEN + "=" * 50)

        output += f"\nHost: {host}\nState: {nm[host].state()}\n"

        for proto in nm[host].all_protocols():
            print(Fore.BLUE + f"\n[Protocol: {proto}]")
            output += f"\nProtocol: {proto}\n"

            ports = sorted(nm[host][proto].keys())

            for port in ports:
                data = nm[host][proto][port]

                state = data['state']
                service = data['name']
                product = data.get('product', '')
                version = data.get('version', '')

                print(Fore.WHITE + f"\nPort: {port}")
                print(f"State: {state}")
                print(f"Service: {service}")
                print(f"Product: {product}")
                print(f"Version: {version}")

                output += f"\nPort: {port}\nState: {state}\nService: {service}\nProduct: {product}\nVersion: {version}\n"

    # Save report
    save = input(Fore.CYAN + "\nDo you want to save the report? (y/n): ")

    if save.lower() == "y":
        filename = f"report_{target}.txt"
        with open(filename, "w") as f:
            f.write(output)
        print(Fore.GREEN + f"[+] Report saved as {filename}")


# Menu
def menu():
    banner()

    target = input(Fore.CYAN + "Enter Target IP/Domain: ")

    print(Fore.MAGENTA + """
Choose Scan Type:
1. Basic Scan (Fast)
2. Service Version Scan
3. Vulnerability Scan (NSE)
    """)

    choice = input("Enter choice: ")
    run_scan(target, choice)


if __name__ == "__main__":
    menu()
