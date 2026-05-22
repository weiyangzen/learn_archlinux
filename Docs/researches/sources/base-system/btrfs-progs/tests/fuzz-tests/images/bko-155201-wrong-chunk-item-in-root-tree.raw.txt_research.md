# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-155201-wrong-chunk-item-in-root-tree.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=155201.
- Observed issue classes: floating-point-exception.
- Version markers in note: btrfs-progs
v4.7-42-g56e9586..
- Instrumentation/log context: gdb signal/backtrace evidence.
- Prominent symbols from traces: calc_stripe_length, check_chunk_refs, check_chunks_and_extents, cmd_check, main, offset, btrfsck, length.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- gdb backtrace capture workflow

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Arithmetic validation risk: divide-by-zero/invalid math paths are insufficiently guarded.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=155201.
- Reported against versions: btrfs-progs
v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
