# Research: sources/base-system/bash/tests/vredir3.sub

## Purpose
Checks that `exec {v}>&-` does not trigger nounset failures under `set -u` when varredir name is unset.

## Important symbols/config
- `unset v`, `set -u`, then `exec {v}>&-`.
- Prints `after` and exits 0.
- Comment documents intentional compatibility behavior.

## Dependencies
- Bash nounset mode and varredir special handling.

## Integration role
Guards backward-compatibility behavior of varredir name allocation/close under strict-unset mode.

## Risks
- Behavior intentionally diverges from ordinary unbound-variable expansion expectations; easy to regress.

## Study notes
- Expected output is minimal (`after`) unless shell changes diagnostic policy.
