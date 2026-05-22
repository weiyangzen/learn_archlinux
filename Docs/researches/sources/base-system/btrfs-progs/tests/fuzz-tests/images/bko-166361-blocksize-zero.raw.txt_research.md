# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-166361-blocksize-zero.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=166361.
- Observed issue classes: segmentation-fault.
- Version markers in note: btrfs-progs v4.7.1-17-g2076992.
- Instrumentation/log context: ASAN, gdb signal/backtrace evidence.
- Prominent symbols from traces: extent, __libc_start_main, _start, dev, btrfs_qgroup_status_flags, block, length, offset.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- AddressSanitizer-enabled build/runtime
- gdb backtrace capture workflow
- qgroup verification code path (`qgroup-verify.c`)

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Reliability risk: malformed input can crash filesystem checking routines.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=166361.
- Reported against versions: btrfs-progs v4.7.1-17-g2076992.
- Text notes indicate an attached malformed filesystem image is the reproducer.
