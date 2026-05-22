# Research: sources/arch-packaging/packages/iptables/arptables.service

## Purpose
Systemd oneshot unit to load and maintain ARP table rules at boot and on reload.

## Important symbols/config
- Runs before `network-pre.target` and wants that target.
- `ExecStart/ExecReload`: `arptables-restore < /etc/arptables.conf`.
- `ExecStop`: clears rules using `arptables-restore < /dev/null`.
- `RemainAfterExit=yes` keeps service active state after command completion.

## Dependencies
Requires `arptables-restore` binary and persistent config file `/etc/arptables.conf` (created as backup-managed empty file by package).

## Integration role
Complements iptables/ip6tables units by handling L2 ARP firewall rules for nft package output.

## Risks
Missing/invalid `/etc/arptables.conf` can fail startup; stop action intentionally flushes all ARP table rules.

## Study notes
Service is installed only in `package_iptables` (nft flavor), not legacy split package.
