# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-155151-bad-block-group-offset.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=155151.
- Observed issue classes: hang/endless-loop.
- Version markers in note: btrfs-progs v4.7-42-g56e9586..

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Availability risk: pathological images can stall checker progress without watchdog limits.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=155151.
- Reported against versions: btrfs-progs v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
- Use timeout guards in regression harnesses to prevent indefinite test hangs.
