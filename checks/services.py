import platform
import subprocess
import re


REVIEW_SERVICES = {
    "telnet": "Legacy remote access",
    "rsh": "Legacy remote access",
    "rlogin": "Legacy remote access",
    "vsftpd": "FTP server",
    "proftpd": "FTP server",
    "tftpd-hpa": "TFTP server",
    "rpcbind": "RPC service",
    "cups": "Printing service",
    "avahi-daemon": "Network discovery",
    "smbd": "SMB file sharing",
    "nmbd": "NetBIOS service"
}


KNOWN_SERVICES = {
    "apache2": "Apache web server",
    "httpd": "Apache web server",
    "nginx": "Nginx web server",
    "mysql": "MySQL database",
    "mysqld": "MySQL database",
    "mariadb": "MariaDB database",
    "postgresql": "PostgreSQL database",
    "redis-server": "Redis server",
    "redis": "Redis server",
    "memcached": "Memory cache",
    "supervisor": "Process manager",
    "supervisord": "Process manager",
    "meilisearch": "Search engine",
    "elasticsearch": "Search engine",
    "docker": "Container engine",
    "containerd": "Container runtime",
    "cron": "Task scheduler",
    "ssh": "SSH server",
    "sshd": "SSH server",
    "fail2ban": "Intrusion prevention",
    "jenkins": "CI/CD server"
}


def check():
    print("\n=== Running Services ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    try:
        result = subprocess.run(
            [
                "systemctl",
                "list-units",
                "--type=service",
                "--state=running",
                "--no-legend",
                "--no-pager",
                "--plain"
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=15
        )

        services = []

        for line in result.stdout.splitlines():
            fields = line.split()

            if len(fields) >= 4 and fields[3] == "running":
                services.append(fields[0])

        print(f"[INFO] Running services: {len(services)}")

        for service in sorted(services):
            name = service.split("@")[0].removesuffix(".service")

            if name in REVIEW_SERVICES:
                print(f"[WARN] {service}: {REVIEW_SERVICES[name]}")
                print("       Verify whether this service is necessary.")

            elif name == "php-fpm" or re.fullmatch(r"php\d+\.\d+-fpm", name):
                print(f"[INFO] {service}: PHP FastCGI Process Manager")

            elif name in KNOWN_SERVICES:
                print(f"[INFO] {service}: {KNOWN_SERVICES[name]}")

            else:
                print(f"[INFO] {service}")

    except FileNotFoundError:
        print("[SKIP] systemctl not found")

    except subprocess.CalledProcessError:
        print("[ERROR] Unable to list running services")

    except subprocess.TimeoutExpired:
        print("[ERROR] Service analysis timed out")