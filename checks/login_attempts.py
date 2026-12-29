import platform
import subprocess
import re
import json
import ipaddress

from collections import Counter


def check():
    print("\n=== Failed SSH Login Attempts ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    try:
        result = subprocess.run(
            [
                "journalctl",
                "--since=7 days ago",
                "--lines=10000",
                "--identifier=sshd",
                "--identifier=sshd-session",
                "--output=json",
                "--output-fields=MESSAGE",
                "--no-pager"
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=30
        )

        attempts = Counter()
        lines = result.stdout.splitlines()

        if not lines:
            print("[WARN] No SSH journal entries available")
            return

        if len(lines) >= 10000:
            print("[WARN] Journal analysis limited to 10000 entries")

        if result.stderr.strip():
            print("[WARN] Journal access may be incomplete")

        for line in lines:
            try:
                entry = json.loads(line)
            except json.JSONDecodeError:
                continue

            message = entry.get("MESSAGE", "")

            if not isinstance(message, str):
                continue

            match = re.search(
                r"Failed \S+ for .+? from (\S+) port \d+",
                message
            )

            if match:
                try:
                    address = str(ipaddress.ip_address(match.group(1)))
                    attempts[address] += 1
                except ValueError:
                    continue

        print(f"[INFO] Detected failures: {sum(attempts.values())}")
        print(f"[INFO] Unique IP addresses: {len(attempts)}")

        for address, count in attempts.most_common(5):
            status = "WARN" if count >= 10 else "INFO"

            print(f"[{status}] {address}: {count} failures")

    except FileNotFoundError:
        print("[SKIP] journalctl not found")

    except subprocess.CalledProcessError:
        print("[ERROR] Unable to read SSH journal")

    except subprocess.TimeoutExpired:
        print("[ERROR] Journal analysis timed out")