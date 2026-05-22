# Research: sources/arch-packaging/devtools/config/pacman/extra-testing-x86_64_v3.conf

## Purpose
x86_64_v3-oriented testing profile for `extra`/`core` without staged repos.

## Important symbols/config
- `Architecture = x86_64_v3 x86_64`.
- Active repos: `core-testing`, `core`, `extra-testing`, `extra`.
- Maintains strict package signature checks and noninteractive-oriented output options.

## Dependencies
- Mirrorlist entries for testing and stable channels.
- Pacman keyring setup and valid signatures.

## Integration role
Used when validating testing-tier packages while keeping environment narrower than staging.

## Risks
- Testing packages may introduce transient regressions.
- v3-first behavior can hide baseline-x86_64 performance/compatibility issues.

## Study notes
Semantically aligned with `core-testing-x86_64_v3.conf`; file name indicates extra-track usage.
