# Research: sources/arch-packaging/archinstall/archinstall/applications/firewall.py

## Purpose
Installs and enables the selected firewall backend (`ufw` or `firewalld`) and applies a UFW default activation tweak.

## Important Symbols / Config
- `FirewallApp.ufw_packages`: `['ufw']`.
- `FirewallApp.fwd_packages`: `['firewalld']`.
- `FirewallApp.ufw_services`: `['ufw.service']`.
- `FirewallApp.fwd_services`: `['firewalld.service']`.
- `FirewallApp.install(install_session, firewall_config)`: enum-dispatch on `firewall_config.firewall`.
  - `Firewall.UFW`: installs package, enables service, rewrites `/etc/ufw/ufw.conf` from `ENABLED=no` to `ENABLED=yes`.
  - `Firewall.FWD`: installs/enables `firewalld`.

## Dependencies
- `archinstall.lib.models.application.Firewall`, `FirewallConfiguration`.
- `Installer` API: `add_additional_packages`, `enable_service`, and `target` path.
- `debug` logging.

## Integration Role
Converts installer firewall selection into backend-specific package/service setup and default state mutation in target filesystem.

## Risks / Caveats
- UFW config rewrite assumes exact token `ENABLED=no` exists; if upstream format changes, activation may silently fail.
- No error handling around file read/write on `/etc/ufw/ufw.conf`.
- No fallback for unexpected enum values.

## Study Notes
- Only module in this set that directly edits a config file in target root.
- Naming `fwd_*` is shorthand for firewalld, not forwarding.
