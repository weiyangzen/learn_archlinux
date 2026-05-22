# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-156811-bad-parent-ref-qgroup-verify.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=156811.
- Observed issue classes: undefined-behavior.
- Version markers in note: btrfs-progs v4.7-42-g56e9586..
- Instrumentation/log context: UBSAN/MSAN-style runtime checks.
- Prominent symbols from traces: __libc_start_main, _start, extent, check, dev, cmd_check, main, block.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- UBSAN/MSAN-style undefined-behavior instrumentation logs
- gdb backtrace capture workflow
- qgroup verification code path (`qgroup-verify.c`)
- CRC32C checksum code path (`crc32c.c`)

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Invariant-handling risk: hard abort/assert paths may bypass graceful error reporting.
- Undefined-behavior risk: sanitizer-flagged operations may be non-portable and unstable.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=156811.
- Reported against versions: btrfs-progs v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
- Assertion-triggering paths suggest missing defensive validation before invariants are checked.
