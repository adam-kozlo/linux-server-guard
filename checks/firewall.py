import platform
import subprocess
import json
import os


def run_command(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
            env={**os.environ, "LC_ALL": "C"}
        )

        return result.stdout

    except FileNotFoundError:
        print(f"[SKIP] {command[0]} not found")

    except subprocess.CalledProcessError:
        print(f"[ERROR] Unable to check {command[0]}")

    except subprocess.TimeoutExpired:
        print(f"[ERROR] {command[0]} timed out")

    return None


def check_ufw():
    output = run_command(["ufw", "status", "verbose"])

    if output is None:
        return

    if "Status: active" in output:
        print("[INFO] UFW is active")
    elif "Status: inactive" in output:
        print("[INFO] UFW is inactive")
    else:
        print("[WARN] Unknown UFW status")


def check_nftables():
    output = run_command(["nft", "-j", "list", "ruleset"])

    if output is None:
        return

    try:
        ruleset = json.loads(output)

        chains = [
            item["chain"]
            for item in ruleset.get("nftables", [])
            if "chain" in item
            and item["chain"].get("hook") == "input"
            and item["chain"].get("type") == "filter"
        ]

        if not chains:
            print("[WARN] No nftables input filter chains found")
            return

        for chain in chains:
            print(
                f"[INFO] nftables: {chain['family']} "
                f"{chain['name']} "
                f"policy={chain.get('policy', 'accept')}"
            )

    except json.JSONDecodeError:
        print("[ERROR] Unable to parse nftables ruleset")


def check():
    print("\n=== Firewall Security ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    check_ufw()
    check_nftables()