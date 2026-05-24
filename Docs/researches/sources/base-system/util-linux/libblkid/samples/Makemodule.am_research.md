# Research: sources/base-system/util-linux/libblkid/samples/Makemodule.am

Source group: `group-009243-d5a56434838a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/libblkid/samples/.gitignore`
**Purpose**
- Ignores generated sample artifacts in this directory: `mkfs`, `partitions`, `superblocks`, `topology`.

**Important symbols/config**
- Plain filename patterns only; no globs or paths.

**Dependencies**
- Implicitly tied to sample build outputs.

**Integration role**
- Keeps sample build products out of version control noise during local development/tests.

**Risks**
- Names here do not include the `sample-` prefix used in `Makemodule.am`; depending on actual output names/location, ignore rules may be incomplete or legacy.

**Study notes**
- Confirm actual binary names produced in this subtree to verify ignore coverage.

---

## FILE: `sources/base-system/util-linux/libblkid/samples/Makemodule.am`
**Purpose**
- Automake module declaring libblkid sample programs as `check_PROGRAMS`.

**Important symbols/config**
- `check_PROGRAMS += sample-mkfs sample-partitions sample-superblocks sample-topology`
- Per-target source mapping: `sample_*_SOURCES = libblkid/samples/*.c`
- Linking: `sample_*_LDADD = libblkid.la $(LDADD)`
- Includes: `sample_*_CFLAGS = $(AM_CFLAGS) -I$(ul_libblkid_incdir)`

**Dependencies**
- `libblkid.la` and shared project-level `LDADD`, `AM_CFLAGS`, `ul_libblkid_incdir`.
- Automake test/build flow (`make check`).

**Integration role**
- Ensures sample utilities compile in test/build context and link against in-tree libblkid.

**Risks**
- Sample compile health is coupled to libblkid API/ABI changes; these are good canaries but can fail CI if APIs evolve.
- Potential naming mismatch with `.gitignore` patterns.

**Study notes**
- This file is the build-system entry point for sample coverage, not installable programs.

---

## FILE: `sources/base-system/util-linux/libblkid/samples/mkfs.c`
**Purpose**
- Demonstrates mkfs-style preflight checks to avoid overwriting existing filesystem signatures or partition tables.

**Important symbols/config**
- `blkid_new_probe_from_filename(devname)`
- Enables partition probing: `blkid_probe_enable_partitions(pr, TRUE)` (superblocks default on).
- `blkid_do_fullprobe(pr)` result handling:
  - `-1`: probe failure
  - `0`: signatures found; checks `TYPE` and `PTTYPE` and exits with error.
- Topology fetch: `blkid_probe_get_topology(pr)` for alignment/io hints.

**Dependencies**
- libblkid probe/topology APIs.
- `"c.h"` for `err`, `errx`, and `program_invocation_short_name`.

**Integration role**
- Example logic for filesystem-creation tools to gate destructive operations and then consume topology hints.

**Risks**
- Conservative behavior: residual/ambiguous signatures can block legitimate formatting unless caller provides a force path.
- No retry/fallback path for partial probe failures.

**Study notes**
- Key pattern: run full probe first, then consult `TYPE`/`PTTYPE` tags for overwrite safety checks.

---

## FILE: `sources/base-system/util-linux/libblkid/samples/partitions.c`
**Purpose**
- Prints partition-table metadata and per-partition details via libblkid’s partition “binary interface”.

**Important symbols/config**
- `blkid_probe_get_partitions(pr)` -> `blkid_partlist`.
- Root table: `blkid_partlist_get_table(ls)`; emits size/sector/PT type/offset/id.
- Iteration:
  - `blkid_partlist_numof_partitions(ls)`
  - `blkid_partlist_get_partition(ls, i)`
  - Per-partition fields: partno/start/size/type, optional name/uuid/type string.
  - Detects subpartitions by comparing partition table pointer with root table.

**Dependencies**
- libblkid partition APIs.
- `"c.h"` error/usage helpers.

**Integration role**
- Reference implementation for tools needing structured partition introspection (including nested/subpartition cases).

**Risks**
- Assumes returned partition handles are valid; minimal defensive checks in loop.
- Output is human-readable only, not stable machine format.

**Study notes**
- Useful as API map for partition-table traversal and optional metadata extraction.

---

## FILE: `sources/base-system/util-linux/libblkid/samples/superblocks.c`
**Purpose**
- Probes and prints filesystem superblock metadata fields.

**Important symbols/config**
- Enables superblock probing: `blkid_probe_enable_superblocks(pr, TRUE)`.
- Requests broad field set via `blkid_probe_set_superblocks_flags(...)` including label/uuid/type/version/magic/fsinfo.
- Uses `blkid_do_safeprobe(pr)` and prints all returned NAME/value pairs.

**Dependencies**
- libblkid superblock probe APIs.
- `"c.h"` for diagnostics.

**Integration role**
- Demonstrates cautious superblock detection path and generic value enumeration (`blkid_probe_numof_values` + `blkid_probe_get_value`).

**Risks**
- `safeprobe` may return non-success for ambiguous data; caller must handle incomplete detection.
- Comment says “enable topology probing” but code enables superblocks; likely comment drift.

**Study notes**
- Good example of selecting probe flags explicitly instead of relying on defaults.

---

## FILE: `sources/base-system/util-linux/libblkid/samples/topology.c`
**Purpose**
- Shows two ways to read block-device topology: direct binary getters and NAME=value probe interface.

**Important symbols/config**
- Binary interface:
  - `blkid_probe_get_topology(pr)` then getters for alignment/minimum/optimal IO sizes, logical/physical sector sizes, DAX, disk sequence.
- NAME=value interface setup:
  - `blkid_probe_enable_topology(pr, TRUE)`
  - `blkid_probe_enable_superblocks(pr, FALSE)`
  - `blkid_do_fullprobe(pr)` then iterate values.

**Dependencies**
- libblkid topology APIs.
- `"c.h"` diagnostics; `<inttypes.h>` for `uintmax_t` formatting.

**Integration role**
- Demonstrates when to use typed API getters vs generic probe tag enumeration.

**Risks**
- `fullprobe` return code `1` treated as missing topology info; consumers need graceful degradation.
- Output formatting uses `%lu`; portability depends on API return types matching unsigned long.

**Study notes**
- Disabling superblock probing here isolates topology tags and reduces irrelevant probe output.

