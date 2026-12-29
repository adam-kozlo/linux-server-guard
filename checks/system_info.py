import platform
import socket
import os


def get_distribution():
    system = platform.system()

    if system == "Linux":
        try:
            info = platform.freedesktop_os_release()
            return info.get("PRETTY_NAME", "Unknown Linux")
        except OSError:
            return "Unknown Linux"

    if system == "Darwin":
        return f"macOS {platform.mac_ver()[0]}"

    return "Unknown"


def check():
    print(f"Hostname: {socket.gethostname()}")
    print(f"System: {platform.system()}")
    print(f"Distribution: {get_distribution()}")
    print(f"Kernel: {platform.release()}")
    print(f"Architecture: {platform.machine()}")
    print(f"Running as root: {os.geteuid() == 0}")