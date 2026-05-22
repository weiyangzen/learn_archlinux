# Research: sources/base-system/btrfs-progs/tests/fuzz-tests/images/bko-154021-invalid-drop-level.raw.txt

## Purpose
Human-readable crash/fuzz provenance note for a malformed Btrfs test image, capturing repro context, observed failure, and stack evidence.

## Important Symbols/Config
- Primary reference URL: https://bugzilla.kernel.org/show_bug.cgi?id=154021.
- Observed issue classes: segmentation-fault.
- Version markers in note: btrfs-progs
v4.7-42-g56e9586..
- Instrumentation/log context: ASAN.
- Prominent symbols from traces: __asan_memcpy, __libc_start_main, _start, read_extent_buffer, btrfs_node_key, check_fs_root, check_fs_roots, cmd_check.

## Dependencies
- `btrfs check` / `btrfsck` checker path
- `btrfs-progs` userspace codebase
- AddressSanitizer-enabled build/runtime
- gdb backtrace capture workflow

## Integration Role
Acts as provenance and expected-failure documentation consumed by maintainers while triaging or preserving regression inputs in `tests/fuzz-tests/images`.

## Risks
- Reliability risk: malformed input can crash filesystem checking routines.

## Study Notes
- Upstream issue reference recorded: https://bugzilla.kernel.org/show_bug.cgi?id=154021.
- Reported against versions: btrfs-progs
v4.7-42-g56e9586..
- Text notes indicate an attached malformed filesystem image is the reproducer.
