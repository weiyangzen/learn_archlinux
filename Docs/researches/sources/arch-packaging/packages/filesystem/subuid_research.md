# Research: sources/arch-packaging/packages/filesystem/subuid

## Purpose
Seed file for subordinate user ID allocations (user namespaces).

## Important symbols/config
- Empty file (0 bytes).

## Dependencies
- Populated by account management tooling for rootless/container workflows.

## Integration role
Baseline placeholder enabling predictable user namespace ID mapping management.

## Risks
- Bad mappings can cause privilege/isolation issues in containerized environments.

## Study notes
- Mirrors `subgid` lifecycle and packaging behavior.
