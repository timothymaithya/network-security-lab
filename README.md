# Network Security Lab

## What this does
Two full Python tools for blue-team defence.

## Files
- port_scanner.py - Finds open ports on a host
- log_analyzer.py - Detects brute-force from logs

## How to run
python port_scanner.py
python log_analyzer.py

## Expected Output
port_scanner: Lists OPEN / closed for 21,22,23,80,443,3306,3389,8080
log_analyzer: 192.168.1.10: 4 failed logins - BLOCK THIS IP - Attack!

## Defence / Hardening Checklist
- Close ports 21 (FTP), 23 (Telnet) - use SSH 22 instead
- Firewall: Allow only 80,443,22
- MFA on all logins
- Fail2Ban / block IP after 3 failed logins
- Change default passwords, disable RDP 3389 if not used
- Keep systems patched, backup weekly

## Skills shown
TCP/IP, Sockets, Log Analysis, Incident Response, Firewall Rules
