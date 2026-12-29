import platform
import subprocess
import os


def parse_output(output):
    packages = []

    for line in output.splitlines():
        if line.startswith("Inst "):
            packages.append({
                "name": line.split()[1],
                "security": "-security" in line.lower()
            })

    return packages


def analyze_updates(packages):
    security_updates = [
        package for package in packages
        if package["security"]
    ]

    print(f"[INFO] Pending upgrades: {len(packages)}")
    print(f"[INFO] Detected security upgrades: {len(security_updates)}")

    for package in security_updates:
        print(f"[WARN] Security update: {package['name']}")

    if not packages:
        print("[INFO] No upgrades planned by APT")


def check():
    print("\n=== System Updates ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    try:
        result = subprocess.run(
            ["apt-get", "-s", "upgrade"],
            capture_output=True,
            text=True,
            check=True,
            timeout=60,
            env={**os.environ, "LC_ALL": "C"}
        )

        packages = parse_output(result.stdout)
        analyze_updates(packages)

    except FileNotFoundError:
        print("[SKIP] APT not found")

    except subprocess.CalledProcessError:
        print("[ERROR] Unable to check system updates")

    except subprocess.TimeoutExpired:
        print("[ERROR] Command timed out")