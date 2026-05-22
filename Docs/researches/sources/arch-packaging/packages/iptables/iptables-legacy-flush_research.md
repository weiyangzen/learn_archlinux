# Research: sources/arch-packaging/packages/iptables/iptables-legacy-flush

## Purpose
Stop-time flush helper for legacy xtables backend, clearing only currently present tables.

## Important symbols/config
- Resolves command target as `iptables=ip$1tables` (IPv4 default, IPv6 when arg `6`).
- Validates binary existence with `type -p`.
- Reads table names from `/proc/net/ip$1_tables_names`.
- Maps each discovered table to `/usr/share/iptables/empty-$table.rules` and pipes concatenated content to `$iptables-restore`.

## Dependencies
Depends on procfs table-name interface, empty-table templates, and corresponding `iptables-restore` binary.

## Integration role
Installed as `/usr/lib/systemd/scripts/iptables-flush` in legacy package output and used by iptables/ip6tables services on stop.

## Risks
Assumes matching `empty-<table>.rules` exists for every discovered table; missing template would make restore fail.

## Study notes
Legacy-specific discovery source (`/proc/net/...`) differs from nft variant’s `nft list tables` parsing.
