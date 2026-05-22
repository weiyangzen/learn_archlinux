# Research: sources/arch-packaging/devtools/src/lib/valid-inspect.sh

## Purpose
Defines accepted modes for post-build/package inspection behavior.

## Important symbols/config
- `DEVTOOLS_VALID_INSPECT_MODES=(never always failure)`.

## Dependencies
- None directly; consumed by higher-level argument validators.

## Integration role
Shared enum list for consistent inspect-mode CLI validation.

## Risks
- Any new mode requires coordinated updates in both validators and user-facing help text.

## Study notes
Simple static list with `shellcheck` global-export suppression.
