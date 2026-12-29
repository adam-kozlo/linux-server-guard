import platform
import subprocess


def parse_jails(output):
    for line in output.splitlines():
        if "Jail list:" in line:
            value = line.split("Jail list:", 1)[1]

            return [
                jail.strip()
                for jail in value.split(",")
                if jail.strip()
            ]

    return None


def analyze_jails(jails):
    if jails is None:
        print("[ERROR] Unable to parse jail list")
        return

    print(f"[INFO] Active jails: {len(jails)}")

    for jail in jails:
        print(f"       - {jail}")

    if "sshd" in jails:
        print("[PASS] Standard SSH jail is active")
    else:
        print("[WARN] Standard SSH jail is not active")


def check():
    print("\n=== Fail2Ban Security ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    try:
        result = subprocess.run(
            ["fail2ban-client", "status"],
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        print("[PASS] Fail2Ban is responding")

        jails = parse_jails(result.stdout)
        analyze_jails(jails)

    except FileNotFoundError:
        print("[INFO] Fail2Ban client not found")

    except subprocess.CalledProcessError:
        print("[ERROR] Unable to connect to Fail2Ban")
        print("       Check service status and permissions.")

    except subprocess.TimeoutExpired:
        print("[ERROR] Command timed out")