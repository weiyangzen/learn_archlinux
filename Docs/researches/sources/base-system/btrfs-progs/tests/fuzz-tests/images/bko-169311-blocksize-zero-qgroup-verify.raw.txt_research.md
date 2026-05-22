# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-169311-blocksize-zero-qgroup-verify.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=169311.
- Observed issue classes: heap-buffer-overflow.
- Instrumentation/log context: ASAN.
- Prominent symbols from traces: __libc_start_main, extent, _start, dev, crc32c_intel, read_tree_block_fs_info, read_tree_block, travel_tree.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- AddressSanitizer-enabled build/runtime
- gdb backtrace capture workflow
- qgroup verification code path (`qgroup-verify.c`)
- CRC32C checksum code path (`crc32c.c`)

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Memory-safety risk: potential out-of-bounds access in parser/checker paths.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=169311.
- Text notes indicate an attached malformed filesystem image is the reproducer.
