# Research: sources/arch-packaging/packages/iptables/empty-security.rules

## Purpose
Empty template for `security` table cleanup.

## Important symbols/config
- Defines `INPUT`, `FORWARD`, `OUTPUT` chains with `ACCEPT` policy under `*security`.
- Standard `iptables-restore` grammar with terminal `COMMIT`.

## Dependencies
Selected by flush script when `security` table is detected.

## Integration role
Resets LSM/security-mark related filtering hooks to neutral defaults.

## Risks
Flushing can disable mandatory security-table policies expected by hardened setups.

## Study notes
Included to avoid incomplete flushes on systems enabling security table extensions.
