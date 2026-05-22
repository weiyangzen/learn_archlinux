# Research: sources/arch-packaging/devtools/src/lib/valid-tags.sh

## Purpose
Defines valid architecture and repo-tag combinations for release/build metadata.

## Important symbols/config
- `DEVTOOLS_VALID_BINARY_ARCHES=(x86_64)`.
- `DEVTOOLS_VALID_ARCHES=(${DEVTOOLS_VALID_BINARY_ARCHES[@]} any)`.
- `DEVTOOLS_VALID_TAGS`: full matrix of repo+arch tags across core/extra/multilib and unstable channels.

## Dependencies
- Consumed by tag/repo validation logic in other modules.

## Integration role
Canonical tag matrix for validating package artifact targeting.

## Risks
- Hardcoded architecture list may lag future port enablement.
- Missing tag entries can block legitimate flows until updated.

## Study notes
Tags intentionally include `*-any` only where repository policy allows architecture-independent packages.
