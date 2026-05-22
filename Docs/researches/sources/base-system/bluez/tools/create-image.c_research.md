# Research: sources/base-system/bluez/tools/create-image.c

## Purpose
Build utility that generates a minimal `newc` CPIO image, primarily packaging `tools/test-runner` as `/init` and appending `TRAILER!!!`.

## Important Symbols / Config
- `HDR_FMT` + `HDR_MAGIC` (`070701`) implement cpio newc header formatting.
- `file_list[]`: source->target mapping; currently only `{ "tools/test-runner", "init" }`.
- `write_block()`: opens/maps file, writes header/name/data with 4-byte alignment padding.
- CLI: `--output`, `--version`, `--help`.

## Dependencies
- POSIX file APIs + `mmap`.

## Integration Role
- Part of BlueZ test infrastructure for boot/initramfs-like image generation.

## Risks
- Limited error propagation: file-open/fstat/mmap failures fall back to zero-size entries.
- No integrity checks for resulting archive contents.

## Study Notes
- Inode counter starts at `721`; likely chosen for deterministic output behavior in tests.
