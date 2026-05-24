# Research: sources/base-system/exfatprogs/mkfs/Makefile.am

Source group: `group-002026-1cea954bfca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/exfatprogs/mkfs/Android.bp`

**Purpose**
Defines Android Soong build for the `mkfs.exfat` userspace formatter binary.

**Important symbols/configuration**
- `cc_binary { name: "mkfs.exfat" }`
- `srcs`: `mkfs.c`, `upcase.c`
- `defaults`: `exfatprogs-defaults` (shared compile/link settings from project)
- `static_libs`: `libexfat`

**Dependencies**
- Build-time dependency on `libexfat` and whatever `exfatprogs-defaults` injects.

**Integration role**
Android build-system counterpart to `Makefile.am`; ensures same formatter code is produced in Android trees.

**Risks**
- Divergence risk from non-Android build config if sources/flags change in one file only.

**Study notes**
- Keep this file synchronized with `Makefile.am` source list and linkage model.

---

## `sources/base-system/exfatprogs/mkfs/Makefile.am`

**Purpose**
Automake definition for building `mkfs.exfat` in non-Soong environments.

**Important symbols/configuration**
- `AM_CFLAGS`: includes generated `config.h`, project includes, `-Wall`, `-fno-common`
- `sbin_PROGRAMS = mkfs.exfat`
- `mkfs_exfat_SOURCES = mkfs.c upcase.c mkfs.h`
- `mkfs_exfat_LDADD = $(top_builddir)/lib/libexfat.a`

**Dependencies**
- Static archive `libexfat.a` from top-level `lib/`.
- Requires autotools-generated `config.h`.

**Integration role**
Primary GNU/autotools packaging entry for the mkfs utility.

**Risks**
- Hard static link to `libexfat.a` can hide ABI/link issues that would appear with shared linking.
- Build-flag drift vs Android Soong config.

**Study notes**
- Compare this with `Android.bp` when auditing portability/build reproducibility.

---

## `sources/base-system/exfatprogs/mkfs/mkfs.c`

**Purpose**
Main exFAT formatter implementation: parses CLI, computes layout, writes on-disk metadata (boot records, FAT, bitmap, upcase, root dir), optionally verifies read-back.

**Important symbols/configuration**
- Global state: `struct exfat_mkfs_info finfo`
- Layout/build pipeline:
  - `exfat_build_mkfs_info`
  - `exfat_create_volume_boot_record` (main + backup)
  - `exfat_create_fat_table`
  - `exfat_create_bitmap`
  - `exfat_create_upcase_table`
  - `exfat_create_root_dir`
- CLI options via `getopt_long`:
  - label/guid: `-L/-U`
  - sizing/alignment: `-s/-c/-b`
  - behavior: `--pack-bitmap`, `-f` (full format), `-C` (verify), `-K` (no discard), `-q/-v`
- Size parsing: `parse_size` supports raw bytes or `K/M` suffix.
- Boot/FAT writes use little-endian conversions (`cpu_to_leXX`).

**Dependencies**
- Internal headers: `exfat_ondisk.h`, `libexfat.h`, `mkfs.h`
- External libc/syscalls: `pwrite`, `fsync`, `clock_gettime`, `ioctl` path through helper APIs.
- Helper APIs from libexfat: device discovery/write/verify/discard/logging/version/UTF conversion helpers.

**Integration role**
Core executable logic for `mkfs.exfat`; orchestrates both device I/O and exFAT metadata correctness.

**Risks**
- `exfat_pack_bitmap(ui)` return value is ignored; pack failure silently falls back without explicit notice.
- `write_fat_entry` checks `nbyte != sizeof(int)` instead of `sizeof(__le32)`; same on common targets, but brittle style.
- `version_only` path exits with `EXIT_FAILURE` after `show_version()`, which is semantically surprising for a successful info request.
- `mkfs.h` guard issue (see below) can increase compile fragility if header inclusion patterns change.
- `finfo.root_byte_len` is set to `3` dentries, while root writer emits `4` dentries; currently likely same cluster usage, but logically inconsistent.

**Study notes**
- Trace `main()` call flow to understand ordering guarantees and failure handling.
- Focus on `finfo` layout fields; they are reused across boot sector, FAT, bitmap, upcase, and root directory generation.
- Verify assumptions around cluster sizing/alignment and integer bounds in `exfat_build_mkfs_info`.

---

## `sources/base-system/exfatprogs/mkfs/mkfs.h`

**Purpose**
Shared mkfs-specific constants, layout state struct, and upcase table writer declaration.

**Important symbols/configuration**
- `MIN_NUM_SECTOR = 2048`
- `EXFAT_MAX_CLUSTER_SIZE = 32*1024*1024`
- `struct exfat_mkfs_info` fields define computed filesystem layout and counts.
- `extern struct exfat_mkfs_info finfo`
- `int exfat_create_upcase_table(...)`

**Dependencies**
- Uses types from libexfat/exfat headers (`struct exfat_blk_dev`, `struct exfat_user_input`) via consumers.

**Integration role**
Contract between `mkfs.c` and `upcase.c` for shared computed metadata.

**Risks**
- Include guard is incomplete: `#ifndef _MKFS_H` exists but no matching `#define _MKFS_H`; guard is ineffective.

**Study notes**
- This header is the canonical map of mutable mkfs layout state; useful entry point for understanding cross-function coupling.

---

## `sources/base-system/exfatprogs/mkfs/upcase.c`

**Purpose**
Writes the default exFAT upcase table to the precomputed offset, with optional read-back verification.

**Important symbols/configuration**
- `exfat_create_upcase_table(struct exfat_blk_dev *bd, struct exfat_user_input *ui)`
- Writes `default_upcase_table` of size `EXFAT_UPCASE_TABLE_SIZE` at `finfo.ut_byte_off`.

**Dependencies**
- `upcase_table.h` for table bytes.
- `mkfs.h` for `finfo`.
- `libexfat` verification/logging helpers.

**Integration role**
Called from `make_exfat()` between bitmap creation and root-directory initialization.

**Risks**
- Uses single `pwrite` and checks full-size completion; no retry loop for partial writes.
- Relies on global `finfo` being correctly built before invocation.

**Study notes**
- Small, isolated function; good target for understanding verify-mode behavior (`ui->verify`) before reading larger write paths.

