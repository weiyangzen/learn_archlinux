# Research: sources/base-system/dosfstools/manpages/de/mkfs.fat.de.8

Source group: `group-001480-9c35c198070b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dosfstools/manpages/de/fatlabel.de.8`

- **Purpose**: Manpage for `fatlabel(8)` (dosfstools 3.0.28, dated 2015-05-16); describes reading or setting a FAT/MS-DOS volume label on a device.
- **Important symbols/config**: CLI contract is `fatlabel DEVICE [LABEL]`; omitted `LABEL` means read/print current label; label limit is **11 bytes**; options documented are only `-h/--help` and `-V/--version`.
- **Dependencies**: Operates on a block device containing an MS-DOS/FAT filesystem; cross-references `fsck.fat(8)` and `mkfs.fat(8)` as companion tooling.
- **Integration role**: Minimal metadata utility in the dosfstools lifecycle: `mkfs.fat` creates FS, `fatlabel` sets/queries label, `fsck.fat` validates/repairs.
- **Risks/constraints**: Byte-length limit can surprise with multibyte encodings; wrong target `DEVICE` can modify unintended volume label; manpage appears generated via `po4a`, so translation drift is possible if upstream changes.
- **Study notes**: Good quick reference for label semantics; little operational detail beyond syntax and hard length constraint.

## `sources/base-system/dosfstools/manpages/de/fsck.fat.de.8`

- **Purpose**: Manpage for `fsck.fat(8)`; documents consistency checking and optional repair flow for FAT filesystems.
- **Important symbols/config**: Core form is `fsck.fat [OPTIONS] DEVICE`; repair model includes many specific corruption classes (cluster loops, invalid clusters, duplicate entries, size/chain mismatch, orphaned used clusters) and states check order. Key modes: `-a/-p/-y` auto-fix, `-r` interactive, `-n` no-write check, `-w` immediate writes (otherwise changes buffered in memory until end), `-V` verification second pass, `-t` bad-cluster marking.
- **Dependencies**: Requires readable/writable FAT device access; generates recovery files `fsckNNNN.rec` at filesystem top level when salvaging data; interoperates conceptually with `mkfs.fat`/`fatlabel`.
- **Integration role**: Primary integrity gate in maintenance/recovery workflows; can be used pre-mount or in repair pipelines to normalize on-disk FAT metadata.
- **Risks/constraints**: Some operations are destructive (truncate/delete/rename) depending on selected mode; certain issues are detected but not repaired (boot-sector parameter invalidity, missing `.`/`..` in non-root dirs); documented bugs include weak undelete algorithm and incomplete directory cleanup.
- **Study notes**: Exit status is operationally important (`0` no recoverable errors, `1` recoverable/internal inconsistency, `2` usage error). `-w` changes failure semantics/performance by removing deferred-commit behavior.

## `sources/base-system/dosfstools/manpages/de/mkfs.fat.de.8`

- **Purpose**: Manpage for `mkfs.fat(8)`; defines how to create FAT filesystems on devices or image files.
- **Important symbols/config**: Syntax `mkfs.fat [OPTIONS] DEVICE [BLOCK-COUNT]`; high-impact knobs include `-F` (FAT12/16/32), `-s` (sectors/cluster), `-S` (logical sector size), `-R` (reserved sectors), `-f` (number of FATs), `-n` (volume name), `-i` (volume ID), `-C` (create sparse image file; requires block count), `-I` (allow whole-device “superfloppy”), `--invariant` (deterministic metadata for testing).
- **Dependencies**: Consumes block device or regular file target; optional bad block sources via `-c` scan or `-l` file; interacts with platform conventions (Atari mode `-A`, BIOS/media fields `-D`/`-M`).
- **Integration role**: Provisioning entry point for FAT volumes/images; upstream step before label management (`fatlabel`) and integrity validation (`fsck.fat`).
- **Risks/constraints**: Formatting is destructive; non-default geometry/media parameters can create compatibility issues with firmware/OS/devices; disabling alignment (`-a`) may hurt performance on RAID/flash/large-sector disks; bootability is explicitly **not** supported.
- **Study notes**: Manpage captures compatibility-centric details (Atari behavior, hidden sectors for some cameras), and includes deterministic-build/testing affordance via `--invariant`, useful for reproducible test fixtures.

