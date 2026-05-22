# Research: sources/arch-packaging/packages/iptables/empty-filter.rules

## Purpose
Template ruleset representing an empty `filter` table with ACCEPT defaults.

## Important symbols/config
- Declares `*filter` and built-in chains `INPUT/FORWARD/OUTPUT` with `ACCEPT` policy.
- Ends with required `COMMIT` for `iptables-restore` format.

## Dependencies
Consumed by flush scripts through `/usr/share/iptables/empty-filter.rules`.

## Integration role
Selective table reset artifact when flushing currently loaded tables.

## Risks
ACCEPT defaults are permissive; accidental manual application may remove intended filtering controls.

## Study notes
One of multiple per-table empties allowing targeted flush rather than blanket one-file assumptions.
