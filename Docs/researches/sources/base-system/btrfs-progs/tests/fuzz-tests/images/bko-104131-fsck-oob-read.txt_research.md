# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-104131-fsck-oob-read.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=104131.
- Observed issue classes: heap-buffer-overflow.
- Instrumentation/log context: ASAN.
- Prominent symbols from traces: read_tree_block, _start, malloc, btrfsck, btrfs_header_bytenr, check_tree_block, btrfs_setup_chunk_tree_and_device_map, __open_ctree_fd.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- AddressSanitizer-enabled build/runtime
- gdb backtrace capture workflow

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Memory-safety risk: potential out-of-bounds access in parser/checker paths.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=104131.
- Text notes indicate an attached malformed filesystem image is the reproducer.
