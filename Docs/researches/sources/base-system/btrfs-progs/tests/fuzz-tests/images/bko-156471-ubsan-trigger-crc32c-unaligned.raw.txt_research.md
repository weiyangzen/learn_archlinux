# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-156471-ubsan-trigger-crc32c-unaligned.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=156471.
- Observed issue classes: undefined-behavior.
- Version markers in note: btrfs-progs v4.7-42-g56e9586..
- Instrumentation/log context: UBSAN/MSAN-style runtime checks.
- Prominent symbols from traces: root, key, type, __libc_start_main, _start, crc32c_intel, crc32c_le, __csum_tree_block_size.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- UBSAN/MSAN-style undefined-behavior instrumentation logs
- gdb backtrace capture workflow
- CRC32C checksum code path (`crc32c.c`)

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Undefined-behavior risk: sanitizer-flagged operations may be non-portable and unstable.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=156471.
- Reported against versions: btrfs-progs v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
