# Research: sources/base-system/btrfs-progs/tests/convert-tests.sh

## Purpose
Runner for `convert-tests/*` directories, executing each custom `test.sh` conversion case.

## Important symbols/config
- Bootstraps test environment and sources both `common` and `common.convert`.
- Preconditions: kernel btrfs and reiserfs checks; global prerequisites (`getfacl`, `setfacl`, `md5sum`).
- Supports `TEST` filtering and `TEST_FROM` resume semantics.
- `run_one_test()` handles per-case logging and failure-dump behavior (`tail` capped for large logs).

## Dependencies
- Executable btrfs binaries (`$TOP/btrfs` etc.).
- Conversion helper script logic in `common.convert`.

## Integration role
Category orchestrator for conversion regression coverage and filesystem parity checks.

## Risks
- Hard requirement on executable `test.sh` in each case directory; image-only cases are unsupported here.
- Log tail truncation can hide early failure context in very large logs.

## Study notes
- Unlike fsck runner, convert runner is explicitly custom-script-centric.
