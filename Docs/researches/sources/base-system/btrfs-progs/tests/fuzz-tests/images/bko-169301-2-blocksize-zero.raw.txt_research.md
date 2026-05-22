# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-169301-2-blocksize-zero.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=169301.
- Observed issue classes: allocation-failure.
- Instrumentation/log context: ASAN.
- Prominent symbols from traces: extent, btrfs, dev, block, __asan, __sanitizer, length, offset.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- AddressSanitizer-enabled build/runtime
- gdb backtrace capture workflow
- qgroup verification code path (`qgroup-verify.c`)

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Invariant-handling risk: hard abort/assert paths may bypass graceful error reporting.
- Resource-exhaustion risk: crafted metadata can force excessive memory allocation attempts.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=169301.
- Memory pressure behavior appears input-amplified; cap memory in fuzz regression runners.
- Assertion-triggering paths suggest missing defensive validation before invariants are checked.
