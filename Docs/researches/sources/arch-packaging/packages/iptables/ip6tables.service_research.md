# Research: sources/arch-packaging/packages/iptables/ip6tables.service

## Purpose
Systemd oneshot service that restores IPv6 firewall rules and flushes them on stop.

## Important symbols/config
- Ordered with `After=iptables.service` plus `Before/Wants=network-pre.target`.
- `ExecStart/ExecReload`: `/usr/bin/ip6tables-restore /etc/iptables/ip6tables.rules`.
- `ExecStop`: `/usr/lib/systemd/scripts/iptables-flush 6`.
- `RemainAfterExit=yes`.

## Dependencies
Requires `ip6tables-restore`, packaged flush helper, and `/etc/iptables/ip6tables.rules` backup-managed file.

## Integration role
IPv6 companion to `iptables.service`; explicit `After=` helps establish predictable dual-stack startup order.

## Risks
Invalid rules file blocks service; stop action intentionally removes active IPv6 rules.

## Study notes
The `6` argument selects IPv6 table discovery path in flush scripts (`ip6tables` + `ip6` table namespace).
