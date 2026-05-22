# Research: sources/arch-packaging/packages/iptables/empty-raw.rules

## Purpose
Minimal empty rules template for the `raw` table.

## Important symbols/config
- Declares `PREROUTING` and `OUTPUT` built-ins with `ACCEPT` policies.
- Ends with `COMMIT` for restore validity.

## Dependencies
Used by `/usr/lib/systemd/scripts/iptables-flush` when `raw` exists.

## Integration role
Clears raw-table exemptions/conntrack-bypass rules during stop/flush.

## Risks
Removing raw rules may alter conntrack behavior and packet handling assumptions.

## Study notes
Smallest table template in set; only chains native to `raw` are declared.
