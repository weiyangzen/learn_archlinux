# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-155621-bad-block-group-offset.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=155621.
- Observed issue classes: hang/endless-loop.
- Version markers in note: btrfs-progs v4.7-42-g56e9586..
- Instrumentation/log context: gdb signal/backtrace evidence.
- Prominent symbols from traces: update_space_info, btrfs_read_block_groups, btrfs_setup_all_roots, __open_ctree_fd, open_ctree_fs_info, cmd_check, main, __find_space_info.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- gdb backtrace capture workflow

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Availability risk: pathological images can stall checker progress without watchdog limits.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=155621.
- Reported against versions: btrfs-progs v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
- Use timeout guards in regression harnesses to prevent indefinite test hangs.
