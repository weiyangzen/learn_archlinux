# Research: sources/base-system/libarchive/examples/minitar/minitar.c

Source group: `group-003623-f09058609091`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/examples/minitar/Makefile`

**Purpose**
- Builds the `minitar` example as a small, statically linked-ish test utility around local `libarchive.a`.

**Important symbols/configuration**
- `CFLAGS`:
  - `-DNO_BZIP2_CREATE` disables bzip2 output support at compile time.
  - `-I../../libarchive` points includes at in-tree libarchive headers.
  - `-g` keeps debug symbols during compile.
- `LIBS = -lz -lbz2`: explicit compression libs needed by current build/link setup.
- `LIBARCHIVE = ../../libarchive/libarchive.a`: links against in-tree static libarchive.
- Link rule:
  - `cc -g -o minitar minitar.o $(LIBARCHIVE) $(LIBS)`
  - `strip minitar` then `ls -l minitar` to show final size.

**Dependencies**
- Local static archive: `../../libarchive/libarchive.a`
- System libs: zlib (`-lz`), bzip2 (`-lbz2`)
- Potential platform add-ons noted in comments (example: `-lacl` on some Linux systems).

**Integration role**
- Serves as a reproducible build harness for the example program and size/link-footprint experiments referenced in README/minitar.c comments.

**Risks**
- `strip` always runs, which can hinder debugging unless binary is rebuilt.
- `LIBS` may be incomplete on some systems (ACL/extended attrs/libs).
- Hardcoded relative paths assume specific source tree layout.

**Study notes**
- This Makefile intentionally keeps feature toggles in compile flags, mirroring minitar’s macro-based design for link-pollution and binary-size testing.


### `sources/base-system/libarchive/examples/minitar/README`

**Purpose**
- Documents `minitar` as a minimal-but-practical libarchive usage example and a link-pollution testbed.

**Important symbols/configuration**
- No code symbols; key conceptual toggles:
  - Compile-time feature enabling/disabling.
  - Archive creation/non-tar support/auto-decompression can be selectively compiled.

**Dependencies**
- Implied dependency on `libarchive` APIs; details implemented in `minitar.c`.

**Integration role**
- Defines why this example exists in the repo:
  - educational starter for libarchive consumers,
  - regression/footprint probe for unnecessary linkage.

**Risks**
- README is high-level; does not enumerate exact build-time macros or runtime behavior details, so users must read `minitar.c` and Makefile for authoritative settings.

**Study notes**
- Treat this file as intent and scope; treat `minitar.c` as the canonical behavior reference.


### `sources/base-system/libarchive/examples/minitar/minitar.c`

**Purpose**
- Compact tar-like utility demonstrating libarchive read/write flows with aggressive compile-time feature pruning for small binaries.

**Important symbols/configuration**
- Feature-control macros:
  - Aggregate toggles: `NO_CREATE`, `NO_BZIP2`, `NO_COMPRESS`, `NO_GZIP`.
  - Directional toggles: `*_CREATE` vs `*_EXTRACT`.
  - Format toggle: `NO_TAR_EXTRACT`, `NO_CPIO_EXTRACT`.
  - Identity lookup toggle: `NO_LOOKUP`.
- Macro normalization logic at top enforces equivalence between aggregate and directional flags.
- Runtime option parsing (manual, not `getopt`) to avoid pulling extra libc footprint.
- Core functions:
  - `create(filename, compress, argv)` (guarded by `#ifndef NO_CREATE`)
  - `extract(filename, do_extract, flags)`
  - `copy_data(ar, aw)` block-wise copy loop using libarchive APIs.
  - `msg`, `errmsg`, `usage` lightweight I/O/error helpers.
- Global `verbose` influences listing/extract logging.
- Extract flags start with `ARCHIVE_EXTRACT_TIME`; `-p` adds perms/ACL/fflags restore.

**Dependencies**
- Headers: `<archive.h>`, `<archive_entry.h>`, plus POSIX I/O (`open/read/write/close`, `unistd.h`, etc.).
- Uses both reader/writer and disk APIs:
  - `archive_read_new`, `archive_read_open_filename`, `archive_read_next_header`
  - `archive_write_new`, filters, `archive_write_set_format_ustar`
  - `archive_read_disk_new` for walking source filesystem during create
  - `archive_write_disk_new` for extraction target writes.

**Integration role**
- Example bridge between libarchive APIs and real CLI behavior:
  - creation path: filesystem -> archive
  - extraction/list path: archive -> filesystem/stdout
- Also a measurable artifact for binary size and link dependency experiments in this repo area.

**Risks**
- `create()` file copy path uses `open/read` without robust error checks (e.g., failed `open`, short reads/writes, interrupted syscalls).
- Multiple `exit()` calls inside helpers make library-style reuse/testability lower.
- Manual option parsing is minimal; malformed argument handling is limited.
- Potentially broad extraction effects depend on archive contents and flags; no path sanitization logic is shown here.
- `archive_write_data` return values in create loop are ignored.
- Minor formatting inconsistency near `archive_write_free(ext);` indicates style drift, not functional risk.

**Study notes**
- Good reference for minimal libarchive integration patterns, especially filter/format registration and read->write block transfer.
- The compile-time toggle architecture is central: understand macro folding first, then runtime behavior.

