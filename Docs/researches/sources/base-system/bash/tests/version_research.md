# Research: sources/base-system/bash/tests/version

## Purpose
Prints runtime/version/platform identification for the current shell under test and warns if run as root.

## Important symbols/config
- Root check: `if (( $UID == 0 ))` emits warning to stderr.
- Uses `${THIS_SH}` label in output.
- Prints: `BASH_VERSION`, `BASH_VERSINFO[@]`, `HOSTTYPE`, `OSTYPE`, `MACHTYPE`.

## Dependencies
- Harness variable `THIS_SH`; Bash special version/platform variables.

## Integration role
Smoke metadata banner used by test suite logs to contextualize subsequent test outputs.

## Risks
- None functionally; mostly observational output.
- Running as root may skew environment and test behavior, hence warning.

## Study notes
- Compare with `version.mini`; only difference is whether `BASH_VERSINFO` is printed.
