# Research: sources/base-system/bash/tests/version.mini

## Purpose
Reduced version-information probe for test runs where compact output is preferred.

## Important symbols/config
- Same root warning and `${THIS_SH}`/`BASH_VERSION`/platform outputs as `version`.
- `BASH_VERSINFO` line is intentionally commented out.

## Dependencies
- Same as full version script: Bash runtime identity variables.

## Integration role
Alternative preamble for concise logs while retaining key shell/platform provenance.

## Risks
- Loses detailed version tuple visibility by omitting `BASH_VERSINFO`.

## Study notes
- Useful when comparing baseline output size or minimizing noise in golden files.
