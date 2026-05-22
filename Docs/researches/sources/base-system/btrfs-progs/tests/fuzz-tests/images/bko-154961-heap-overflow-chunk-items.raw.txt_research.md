# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-154961-heap-overflow-chunk-items.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=154961.
- Observed issue classes: heap-buffer-overflow.
- Version markers in note: btrfs-progs v4.7-42-g56e9586..
- Instrumentation/log context: ASAN.
- Prominent symbols from traces: __libc_start_main, _start, btrfs_stripe_offset, btrfs_stripe_offset_nr, btrfs_new_chunk_record, process_chunk_item, run_next_block, deal_root_from_list.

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
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=154961.
- Reported against versions: btrfs-progs v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
