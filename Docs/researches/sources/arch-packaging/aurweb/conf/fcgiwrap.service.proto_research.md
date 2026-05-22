# Research: sources/arch-packaging/aurweb/conf/fcgiwrap.service.proto

## Purpose
Systemd service unit prototype for running `fcgiwrap`, providing CGI execution support for the web stack.

## Important Symbols and Config
- `[Unit]`:
  - `Description=Simple CGI Server`
  - `After=nss-user-lookup.target`
- `[Service]`:
  - `ExecStart=/usr/sbin/fcgiwrap`
  - `User=aur`
  - `Group=aur`
- `[Install]`:
  - `Also=fcgiwrap.socket` (ties enablement to socket unit)

## Dependencies
- `fcgiwrap` binary at `/usr/sbin/fcgiwrap`.
- Systemd socket unit `fcgiwrap.socket`.
- Existing `aur` user/group.

## Integration Role
Service side of socket-activated CGI handling; paired with `fcgiwrap.socket.proto` to expose a Unix socket consumed by HTTP server components.

## Risks
- Hardcoded user/group and binary path reduce portability.
- Missing hardening directives (sandboxing/capabilities) leaves baseline security to distro defaults.

## Study Notes
- This is intentionally minimal and meant to be combined with socket unit behavior.
- Confirm user/group alignment with web server access model in target deployment.
