from checks import (
    system_info,
    ports,
    ssh,
    firewall,
    updates,
    users,
    permissions,
    fail2ban,
    login_attempts,
    services
)


def main():
    print("=== ServerGuard v0.1.0 ===")

    system_info.check()
    ports.check()
    ssh.check()
    firewall.check()
    updates.check()
    users.check()
    permissions.check()
    fail2ban.check()
    login_attempts.check()
    services.check()


if __name__ == "__main__":
    main()