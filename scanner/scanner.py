import socket
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from ports import COMMON_PORTS
from banner import grab_banner

def scan_port(ip, port, timeout):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))
        if result == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            banner = grab_banner(ip, port)
            return f"[OPEN] {port}/tcp ({service}) | Banner: {banner}"
        sock.close()
    except:
        pass
    return None

def start_scan(ip, timeout, threads, output_file=None):
    print(f"\n🔍 Starting scan on {ip}")
    print(f"⏱ Timeout: {timeout}s | Threads: {threads}\n")

    results = []

    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = [
            executor.submit(scan_port, ip, port, timeout)
            for port in COMMON_PORTS
        ]

        for future in futures:
            result = future.result()
            if result:
                print(result)
                results.append(result)

    if output_file:
        with open(output_file, "w") as f:
            f.write(f"Scan report for {ip}\n")
            f.write(f"Date: {datetime.now()}\n\n")
            for r in results:
                f.write(r + "\n")

        print(f"\n📄 Report saved in: {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Mini Nmap - Port Scanner in Python")
    parser.add_argument("-t", "--target", required=True, help="Target IP or domain")
    parser.add_argument("--timeout", type=int, default=1, help="Socket timeout")
    parser.add_argument("--threads", type=int, default=50, help="Number of threads")
    parser.add_argument("-o", "--output", help="Save output to file")

    args = parser.parse_args()

    start_scan(
        args.target,
        args.timeout,
        args.threads,
        args.output
    )
