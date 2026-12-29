# ServerGuard

**Lightweight Linux Security Auditing Tool**

ServerGuard is an open-source, Python-based security auditing tool designed to help system administrators, DevOps engineers, and cybersecurity enthusiasts identify potential security risks and misconfigurations on Linux servers.

It automates essential security checks, provides visibility into system configuration, and helps identify areas that may require additional hardening.

## Features

| Module | Description |
|---|---|
| System Information | Collects basic operating system and server information. |
| Network Ports | Identifies open ports and listening network services. |
| SSH Security | Audits SSH server configuration. |
| Firewall | Checks firewall status and configuration. |
| System Updates | Checks for available system and package updates. |
| User Accounts | Audits system user accounts and privileges. |
| File Permissions | Analyzes file permissions for potential security risks. |
| Fail2Ban | Checks Fail2Ban availability and status. |
| Login Attempts | Analyzes failed authentication attempts. |
| Running Services | Audits running system services. |

## Key Advantages

- Lightweight and easy to use.
- Modular and extensible architecture.
- Automated security checks.
- Read-only auditing.
- Terminal-based interface.
- Designed for Linux environments.
- Free and open-source.

## Requirements

- Linux operating system
- Python 3
- Root privileges for full access to system configuration and security logs

## Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/serverguard.git
```

Navigate to the project directory:

```bash
cd serverguard
```

## Usage

Run ServerGuard using Python:

```bash
python3 main.py
```

For a more comprehensive security audit, run the tool with elevated privileges:

```bash
sudo python3 main.py
```

ServerGuard executes the available security modules and displays audit findings directly in the terminal.

## Architecture

ServerGuard follows a modular architecture. Each security module is responsible for a specific area of the system, making the project easier to maintain, test, and extend.

New security checks can be introduced independently without redesigning the entire application.

## Security and Privacy

ServerGuard follows a non-invasive, read-only auditing approach.

The tool does not:

- Modify system configuration.
- Change firewall rules.
- Install system updates.
- Modify user accounts or permissions.
- Stop or restart system services.
- Apply security fixes automatically.

All findings should be manually reviewed before taking corrective action.

## Use Cases

- Linux server security assessments.
- Routine system administration.
- Server hardening verification.
- Infrastructure security reviews.
- Cybersecurity education and research.

## Roadmap

- [ ] Security scoring system
- [ ] JSON and HTML report export
- [ ] Scheduled security audits
- [ ] Custom module selection
- [ ] Additional security hardening checks
- [ ] Automated remediation recommendations
- [ ] Improved Linux distribution compatibility

## Project Status

**Current version:** 0.1.0

ServerGuard is currently in early development. Additional modules, improvements, and extended Linux distribution support are planned for future releases.

## Contributing

Contributions, suggestions, and bug reports are welcome.

If you discover an issue or have an idea for a new security module, feel free to open an issue or submit a pull request.

## Disclaimer

ServerGuard is intended for educational purposes, system administration, and authorized security auditing.

It does not guarantee that a system is secure and should not be considered a replacement for a comprehensive professional security assessment.

## License

ServerGuard is released under the MIT License. See the `LICENSE` file for more information.