# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-155181-bad-backref.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=155181.
- Observed issue classes: abort.
- Version markers in note: btrfs-progs v4.7-42-g56e9586..
- Instrumentation/log context: gdb signal/backtrace evidence.
- Prominent symbols from traces: raise, abort, add_tree_backref, process_extent_item, run_next_block, deal_root_from_list, check_chunks_and_extents, cmd_check.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- gdb backtrace capture workflow

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Invariant-handling risk: hard abort/assert paths may bypass graceful error reporting.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=155181.
- Reported against versions: btrfs-progs v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
