import platform
import subprocess


SSH_RULES = {
    "permitrootlogin": "no",
    "passwordauthentication": "no",
    "permitemptypasswords": "no",
    "kbdinteractiveauthentication": "no"
}


def parse_output(output):
    config = {}

    for line in output.splitlines():
        fields = line.split(maxsplit=1)

        if len(fields) == 2:
            config[fields[0]] = fields[1]

    return config


def analyze_config(config):
    for key, expected in SSH_RULES.items():
        current = config.get(key)

        if current is None:
            print(f"[ERROR] {key}: unknown")
        elif current == expected:
            print(f"[PASS] {key}: {current}")
        else:
            print(f"[WARN] {key}: {current}")
            print(f"       Expected: {expected}")


def check():
    print("\n=== SSH Security ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    try:
        result = subprocess.run(
            ["/usr/sbin/sshd", "-T"],
            capture_output=True,
            text=True,
            check=True,
            timeout=10
        )

        config = parse_output(result.stdout)
        analyze_config(config)

    except FileNotFoundError:
        print("[SKIP] OpenSSH server not found")

    except subprocess.CalledProcessError:
        print("[ERROR] Unable to read SSH configuration")
        print(result_error_message())

    except subprocess.TimeoutExpired:
        print("[ERROR] Command timed out")


def result_error_message():
    return "Check permissions and SSH configuration."