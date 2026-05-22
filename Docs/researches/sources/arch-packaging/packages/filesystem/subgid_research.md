# Research: sources/arch-packaging/packages/filesystem/subgid

## Purpose
Seed file for subordinate group ID allocations (user namespaces).

## Important symbols/config
- Empty file (0 bytes).

## Dependencies
- Managed by shadow tools (`usermod/newgidmap` ecosystem) when subgid ranges are assigned.

## Integration role
Pre-creates expected file path so tooling can append ranges safely.

## Risks
- Missing file can confuse automation expecting existence; incorrect entries impact container/userns isolation.

## Study notes
- Marked as backup and copied from factory when absent by tmpfiles.
