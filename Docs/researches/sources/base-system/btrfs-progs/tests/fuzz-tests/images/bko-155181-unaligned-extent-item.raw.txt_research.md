# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-155181-unaligned-extent-item.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=155181.
- Observed issue classes: abort.
- Version markers in note: btrfs-progs v4.7-42-g56e9586..
- Prominent symbols from traces: abort, btrfsck, in, add_tree_backref.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Invariant-handling risk: hard abort/assert paths may bypass graceful error reporting.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=155181.
- Reported against versions: btrfs-progs v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
