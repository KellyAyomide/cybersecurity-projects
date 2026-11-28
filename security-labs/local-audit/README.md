# Local security configuration audit

Scope: your own computer or explicitly authorized VM. No network scanning is needed.

Run `python audit.py` with Python 3 to collect basic OS and runtime information. Review OS updates, firewall status, disk encryption, backups, account privileges and screen-lock settings manually through system settings. Record only sanitized findings. Prioritize risks and verify remediation. The script is an inventory helper, not a vulnerability scanner.