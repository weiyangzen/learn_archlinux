# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-169301-1-blocksize-zero.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=169301.
- Observed issue classes: heap-use-after-free.
- Version markers in note: btrfs-progs v4.7.2-56-ge8c2013.
- Instrumentation/log context: ASAN.
- Prominent symbols from traces: __libc_start_main, extent, free_extent_buffer, cmd_check, main, _start, dev, block.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- AddressSanitizer-enabled build/runtime
- gdb backtrace capture workflow
- qgroup verification code path (`qgroup-verify.c`)

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Lifetime/ownership risk: use-after-free can lead to crashes or corrupted analysis results.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=169301.
- Reported against versions: btrfs-progs v4.7.2-56-ge8c2013.
- Text notes indicate an attached malformed filesystem image is the reproducer.
