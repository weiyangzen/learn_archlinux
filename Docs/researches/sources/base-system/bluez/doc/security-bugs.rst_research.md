# File Research: sources/base-system/bluez/doc/security-bugs.rst

## Purpose
Defines BlueZ project policy for reporting, handling, embargoing, and coordinating security vulnerabilities.

## Important Symbols / Config
- Contact channel: `security@bluez.org`.
- Embargo guidance: preferred fast release; optional delay up to 7 days (exceptional 14).
- Coordination path with private `linux-distros@vs.openwall.org` for sensitive issues.
- Clarifies confidentiality expectations and CVE assignment stance.

## Dependencies
- Process-level dependency on distro security coordination practices and reporter cooperation.

## Integration Role
Governance document for maintainers/contributors, not runtime behavior.

## Risks
- Teams ignoring this process may disclose prematurely or delay fixes improperly.
- No NDA support may block some third-party disclosure workflows.

## Study Notes
- Useful to embed in contributor docs and incident response playbooks for downstream packages.
