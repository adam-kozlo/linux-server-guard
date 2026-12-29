import platform
import pwd
import grp


def check_root_accounts(users):
    root_accounts = [
        user.pw_name
        for user in users
        if user.pw_uid == 0
    ]

    if root_accounts == ["root"]:
        print("[PASS] Only root account has UID 0")
    else:
        print(f"[WARN] Unexpected UID 0 accounts: {root_accounts}")


def check_group(group_name, users):
    try:
        group = grp.getgrnam(group_name)

        members = set(group.gr_mem)

        for user in users:
            if user.pw_gid == group.gr_gid:
                members.add(user.pw_name)

        print(f"[INFO] Group {group_name}: {len(members)} members")

        for member in sorted(members):
            print(f"       - {member}")

    except KeyError:
        print(f"[INFO] Group {group_name} does not exist")


def check():
    print("\n=== User Security ===")

    if platform.system() != "Linux":
        print("[SKIP] Linux required")
        return

    try:
        users = pwd.getpwall()

        print(f"[INFO] Total user accounts: {len(users)}")

        check_root_accounts(users)
        check_group("sudo", users)
        check_group("wheel", users)

    except OSError:
        print("[ERROR] Unable to read system accounts")