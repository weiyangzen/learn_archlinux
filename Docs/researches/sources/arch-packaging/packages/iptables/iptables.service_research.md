# Research: sources/arch-packaging/packages/iptables/iptables.service

## Purpose
Primary IPv4 iptables restore service for boot-time firewall activation.

## Important symbols/config
- Oneshot unit ordered before `network-pre.target`.
- `ExecStart/ExecReload`: `/usr/bin/iptables-restore /etc/iptables/iptables.rules`.
- `ExecStop`: `/usr/lib/systemd/scripts/iptables-flush` (IPv4 mode by default).
- `RemainAfterExit=yes` keeps service active state.

## Dependencies
Requires restore binary, packaged flush helper, and managed rules file at `/etc/iptables/iptables.rules`.

## Integration role
Core runtime entrypoint connecting packaged defaults/user backups to systemd startup semantics.

## Risks
If rules file is malformed, network-pre boot phase may proceed without intended firewall policy.

## Study notes
`ip6tables.service` chains after this unit, so IPv4 restore acts as first firewall stage in dual-stack setups.
