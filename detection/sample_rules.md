# Detection notes

Basic hardening and detection checks for personal lab systems.

## Checks

- PowerShell execution policy set to RemoteSigned
- Encoded command usage logged via Script Block Logging
- Repeated failed SSH logins flagged above threshold 5
- YARA scan run on downloaded samples before execution

## Lab setup

- Isolated VM with host-only network
- Snapshots taken before analysis
- Logs collected and parsed with `triage/log_triage.py`
