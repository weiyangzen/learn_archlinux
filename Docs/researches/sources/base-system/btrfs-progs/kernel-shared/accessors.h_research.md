# Research: sources/base-system/btrfs-progs/kernel-shared/accessors.h

## Purpose
Central inline accessor layer for Btrfs on-disk structs, generating typed field getters/setters for extent-buffer-backed and stack-backed objects.

## Important Symbols / Config
- Core generation macros:
  - `BTRFS_SETGET_FUNCS(...)` for extent-buffer addressed fields.
  - `BTRFS_SETGET_HEADER_FUNCS(...)` for direct header access via `eb->data`.
  - `BTRFS_SETGET_STACK_FUNCS(...)` for plain struct pointers.
- Direct read/write macros: `read_eb_member`, `write_eb_member`.
- Key conversion helpers:
  - `btrfs_disk_key_to_cpu`, `btrfs_cpu_key_to_disk`.
  - LE fast-path for little-endian builds via memcpy.
- Structural pointer helpers:
  - `btrfs_item_nr_offset`, `btrfs_item_ptr`, `btrfs_item_ptr_offset`.
  - Node/stripe/raid-stride index helpers.
- Explicit userspace modifications documented in comments:
  - Header access via `eb->data`.
  - removed alignment WARN in `btrfs_set_device_total_bytes`.

## Dependencies
- Includes `extent_io.h`, `uapi/btrfs.h`, `uapi/btrfs_tree.h`, `kerncompat.h`.
- Relies on `btrfs_get_* / btrfs_set_*` from `accessors.c`.

## Integration Role
This is the typed ABI adapter between raw tree blocks and higher-level tree logic (`ctree.c`, `backref.c`, extent/ref code). Most metadata code paths call these helpers instead of manual offset arithmetic.

## Risks
- Macro-heavy surface is hard to audit; subtle type/offset mistakes could affect many call sites.
- Extensive inline API can mask behavior differences from upstream kernel if drift occurs.
- Endianness paths are split; non-LE path gets less runtime coverage on common systems.

## Study Notes
- Treat as a generated API table: locate the relevant on-disk struct and use the corresponding accessor family.
- When adding new fields, maintain parity among extent-buffer and stack accessor variants where applicable.
