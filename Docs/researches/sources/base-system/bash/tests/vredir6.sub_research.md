# Research: sources/base-system/bash/tests/vredir6.sub

## Purpose
Validates behavior when fd limits are constrained and varredir allocation/duplication may fail.

## Important symbols/config
- Opens/validates fd: `exec {v}</dev/null`; checks `(( v >= 10 ))`.
- Closes `v`, then `ulimit -n 6` to reduce max descriptors.
- Reopens stdin `exec </dev/null`, unsets `v`, retries `exec {v}</dev/null`, prints `${v-unset}`.

## Dependencies
- Shell builtin `ulimit`, `/dev/null`, varredir fd allocation.

## Integration role
Stress test for error paths under low file-descriptor ceilings.

## Risks
- Environment-dependent: if `ulimit` change is disallowed, behavior differs.
- Error strings may vary by OS kernel/libc.

## Study notes
- Golden output expects an invalid-argument redirection error followed by `unset`.
