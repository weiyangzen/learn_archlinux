# Research: sources/arch-packaging/packages/iptables/iptables-nft-flush

## Purpose
Stop-time flush helper for nft backend, clearing xtables-nft managed tables based on nftables state.

## Important symbols/config
- Selects family with `iptables=ip$1tables` (optional `6`).
- Validates target binary via `type -p`.
- Discovers table names from `nft list tables | sed -n "s/table ip$1 //p"`.
- Builds `/usr/share/iptables/empty-$table.rules` list and pipes to `$iptables-restore`.

## Dependencies
Requires `nft` command output format, empty rules templates, and xtables restore binary wrappers.

## Integration role
Installed as shared systemd helper in nft package flavor, enabling clean service stop aligned with nft-visible tables.

## Risks
Parsing depends on `nft list tables` textual format; unexpected output differences may skip or mis-detect tables.

## Study notes
Design avoids flushing nonexistent tables by discovering active ones first, reducing restore noise.
