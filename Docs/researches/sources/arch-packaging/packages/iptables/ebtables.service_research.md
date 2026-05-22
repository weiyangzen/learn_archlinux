# Research: sources/arch-packaging/packages/iptables/ebtables.service

## Purpose
Systemd oneshot unit for Ethernet bridge firewall table restore/flush lifecycle.

## Important symbols/config
- Boot ordering: `Before=network-pre.target`, `Wants=network-pre.target`.
- `ExecStart/ExecReload`: `ebtables-restore < /etc/ebtables.conf`.
- `ExecStop`: resets bridge table from `/dev/null`.
- `RemainAfterExit=yes`.

## Dependencies
Needs `ebtables-restore` and `/etc/ebtables.conf` presence (managed as package backup file).

## Integration role
Provides bridge-layer rule persistence alongside iptables/ip6tables services.

## Risks
Configuration parse errors block rule restore; stop operation clears existing bridge filtering state.

## Study notes
Like `arptables.service`, packaged with nft variant where `{arp,eb}tables` frontends are provided.
