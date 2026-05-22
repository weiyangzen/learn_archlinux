# Research: sources/base-system/bluez/tools/check-selftest.c

## Purpose
Tiny polling helper that prints kernel Bluetooth selftest status from debugfs nodes (`selftest_ecdh`, `selftest_smp`).

## Important Symbols / Config
- `check_result(name, pathname)`: retries `stat()` up to 50 times with 25ms sleeps, then reads one line and prints it.
- Hardcoded paths:
- `/sys/kernel/debug/bluetooth/selftest_ecdh`
- `/sys/kernel/debug/bluetooth/selftest_smp`

## Dependencies
- POSIX filesystem/stat APIs only.

## Integration Role
- Sanity-check probe for post-boot or CI environments validating kernel selftest surfaces.

## Risks
- Silent behavior if file never appears (prints only when open/read succeeds).
- Depends on debugfs mount and kernel selftest feature exposure.

## Study Notes
- No argument parsing; behavior is fixed and deterministic.
