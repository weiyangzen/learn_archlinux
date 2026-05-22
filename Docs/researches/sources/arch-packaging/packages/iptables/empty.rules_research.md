# Research: sources/arch-packaging/packages/iptables/empty.rules

## Purpose
General default empty firewall rules file installed into `/etc/iptables/{ip,ip6}tables.rules`.

## Important symbols/config
- Contains only `filter` table with ACCEPT policies for `INPUT/FORWARD/OUTPUT`.
- Packaged as both installed defaults and symlinked examples in `/usr/share/iptables`.

## Dependencies
Installed by `_package()` and consumed by `iptables.service`/`ip6tables.service` at first boot unless user changes backups.

## Integration role
Provides safe syntactically valid baseline so systemd restore units can start without missing-file failures.

## Risks
Default policy is fully permissive and not a security baseline; users may mistake it for hardened defaults.

## Study notes
Distinct from per-table empties used for flushing; this is a full rules file starter.
