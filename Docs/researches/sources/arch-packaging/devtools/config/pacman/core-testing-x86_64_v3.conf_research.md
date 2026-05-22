# Research: sources/arch-packaging/devtools/config/pacman/core-testing-x86_64_v3.conf

## Purpose
Testing-tier pacman profile (without staging repos) for v3-first x86_64 package resolution.

## Important symbols/config
- `Architecture = x86_64_v3 x86_64`.
- Enabled repos: `core-testing`, `core`, `extra-testing`, `extra`.
- Signature and behavior defaults match other devtools profiles.
- Testing repos are explicitly active rather than commented.

## Dependencies
- Mirrorlist entries for testing and stable repos.
- Working pacman keyring and signed repo metadata.

## Integration role
Intermediate validation profile after staging promotion and before stable channel rollout.

## Risks
- Testing repos still carry regressions and ABI churn.
- v3-target preference may hide issues on plain x86_64 runtime targets.

## Study notes
Narrower than staging profiles; excludes `*-staging` repos entirely.
