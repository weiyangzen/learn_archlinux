# Research: sources/arch-packaging/packages/iptables/empty-mangle.rules

## Purpose
Empty template for `mangle` table reset operations.

## Important symbols/config
- Declares `*mangle` with `PREROUTING`, `INPUT`, `FORWARD`, `OUTPUT`, `POSTROUTING` all set to `ACCEPT`.
- Valid restore format terminates with `COMMIT`.

## Dependencies
Loaded indirectly by `iptables-flush` script when kernel/userspace reports active `mangle` table.

## Integration role
Supports clean teardown of packet-marking/alteration rules on service stop.

## Risks
Can remove traffic-marking logic relied on by QoS/routing if applied unexpectedly.

## Study notes
Table coverage mirrors canonical built-in mangle chains, enabling deterministic reset behavior.
