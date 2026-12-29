import platform
import os
import stat
import grp
import glob


FILE_RULES = {
    "/etc/passwd": 0o644,
    "/etc/shadow": 0o640,
    "/etc/group": 0o644,
    "/etc/gshadow": 0o640,
    "/etc/sudoers": 0o440
}


def check_file(path, allowed_mode):
    try:
        info = os.lstat(path)

        if not stat.S_ISREG(info.st_mode):
            print(f"[WARN] {path}: not a regular file")
            return

        mode = stat.S_IMODE(info.st_mode)
        issues = []

        if info.st_uid != 0:
            issues.append("Owner is not root")

        if mode & ~allowed_mode:
            issues.append("Permissions are too broad")

        if path in ("/etc/shadow", "/etc/gshadow"):
            if mode & stat.S_IRGRP:
                try:
                    group = grp.getgrgid(info.st_gid).gr_name

                    if group not in ("root", "shadow"):
                        issues.append(f"Unexpected group: {group}")

                except KeyError:
                    issues.append("Unknown group")

        if issues:
            print(f"[WARN] {path}: {mode:04o}")

            for issue in issues:
                print(f"       {issue}")
        else:
            print(f"[PASS] {path}: {mode:04o}")

    except FileNotFoundError:
        print(f"[INFO] {path}: not found")

    except OSError:
        print(f"[ERROR] Unable to inspect {path}")


def check():
    print("\n=== File Permissions ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    for path, allowed_mode in FILE_RULES.items():
        check_file(path, allowed_mode)

    for path in glob.glob("/etc/ssh/ssh_host_*_key"):
        check_file(path, 0o600)