# Research: sources/base-system/btrfs-progs/tests/misc-tests/051-warning-rw-subvol-received-uuid/subvol-rw-recv.img

## Purpose
This file is a crafted binary Btrfs filesystem image used by the paired test script to reproduce a specific metadata state: a read-write subvolume with `received_uuid` set, which should trigger a warning in `btrfs subvolume show`.

## Provenance and Metadata
- Path: `sources/base-system/btrfs-progs/tests/misc-tests/051-warning-rw-subvol-received-uuid/subvol-rw-recv.img`
- Size: `4096` bytes
- File type (`file`): `data` (non-text/binary)
- Permissions: `-rw-r--r--`
- Timestamp observed: `May 22 12:21:01 2026`

## Binary Characteristics
- First bytes are non-ASCII and structured (not random text), indicating serialized filesystem/tool test fixture content.
- A hexdump preview shows mostly zero padding after initial structured bytes, consistent with a tiny crafted fixture rather than a full disk image dump.
- Content is not human-readable and should be treated as immutable test input.

## Dependencies
- Consumed by `test.sh` through `extract_image "subvol-rw-recv.img"`.
- Requires the btrfs test harness helper stack (from sourced `common`) that can mount and exercise extracted images.

## Integration Role
- Acts as deterministic seed data for the first phase of the test, validating warning behavior on known on-disk subvolume metadata states that are difficult to create via normal CLI-only workflows.

## Risks
- Any byte-level change can invalidate the fixture semantics and silently change expected warning/no-warning behavior.
- If fixture generation assumptions drift with newer btrfs-progs/kernel behavior, test may fail for environment reasons rather than logic regressions.

## Study Notes
- Treat this fixture together with `test.sh`; meaning is encoded by how the script mounts and inspects `subvol1` and `snap1`.
- If deeper analysis is needed, inspect via specialized Btrfs metadata tooling rather than manual editing.
