import platform
import subprocess
import ipaddress


DATABASE_PORTS = {
    3306: "MySQL / MariaDB",
    5432: "PostgreSQL",
    1433: "MSSQL",
    1521: "Oracle",
    6379: "Redis",
    27017: "MongoDB"
}


def parse_output(output):
    ports = []

    for line in output.splitlines():
        fields = line.split()

        if len(fields) < 5 or ":" not in fields[4]:
            continue

        protocol = fields[0]
        address, port = fields[4].rsplit(":", 1)

        if not port.isdigit():
            continue

        ports.append({
            "protocol": protocol,
            "address": address.strip("[]"),
            "port": int(port)
        })

    return ports


def analyze_ports(ports):
    for item in ports:
        address = item["address"]
        port = item["port"]
        protocol = item["protocol"]

        try:
            is_local = ipaddress.ip_address(address).is_loopback
        except ValueError:
            is_local = False

        service = DATABASE_PORTS.get(port)

        if service and not is_local:
            print(f"[WARN] {protocol} {service}: {address}:{port}")
            print("       Verify firewall and bind address.")
        else:
            print(f"[INFO] {protocol} {address}:{port}")


def check():
    print("\n=== Listening ports ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    try:
        result = subprocess.run(
            ["ss", "-H", "-lntu"],
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        ports = parse_output(result.stdout)
        analyze_ports(ports)

    except FileNotFoundError:
        print("[ERROR] Command ss not found")

    except subprocess.CalledProcessError:
        print("[ERROR] Unable to check ports")

    except subprocess.TimeoutExpired:
        print("[ERROR] Command timed out")