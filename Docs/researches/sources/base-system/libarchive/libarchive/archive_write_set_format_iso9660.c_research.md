# Research: sources/base-system/libarchive/libarchive/archive_write_set_format_iso9660.c

Source group: `group-003638-b5d37e9512b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/libarchive/archive_write_set_format_iso9660.c`

**Purpose**
- Implements libarchive’s ISO9660 writer backend, including registration (`archive_write_set_format_iso9660`) and full image assembly on close.
- Builds ISO images with optional Joliet, Rock Ridge (RRIP/SUSP), El Torito boot support, ISO level variants, and optional zisofs compression.

**Important symbols and configuration**
- Core state structs:
  - `struct iso9660`: global writer state (trees, options, temp file, write buffer, path tables, descriptors, boot/zisofs state).
  - `struct isofile`: per input entry, content extents, basename/parent metadata, hardlink/boot/zisofs metadata.
  - `struct isoent`: tree node for directory/file placement, identifiers, directory-record sizing, RR extra records.
  - `struct iso_option`: parsed format options (`iso-level`, `joliet`, `rockridge`, `boot*`, `zisofs`, identifiers, limits, padding).
- Main lifecycle callbacks:
  - `iso9660_options`, `iso9660_write_header`, `iso9660_write_data`, `iso9660_finish_entry`, `iso9660_close`, `iso9660_free`.
- Block/layout constants:
  - `LOGICAL_BLOCK_SIZE=2048`, descriptor block counts, `MAX_DEPTH=8`, `MULTI_EXTENT_SIZE=4GiB`.
- Option parsing highlights:
  - Handles mkisofs-compatible knobs (`boot`, `boot-catalog`, `rockridge`, `joliet=long`, `iso-level=1..4`, etc.).
  - Enforces size/range checks for metadata fields and numeric options.

**Dependencies**
- Internal libarchive APIs:
  - `archive_write_private.h` callback plumbing.
  - `archive_entry*` metadata access/cloning.
  - `archive_rb.h` RB trees for directory children, hardlink sets, duplicate-name resolver.
  - `archive_string`, charset conversion (`UTF-16BE`) for Joliet.
- Platform/system:
  - temp file I/O (`__archive_mktemp`, `read/write/lseek`), `time`, `uname`.
- Optional zlib (`HAVE_ZLIB_H`):
  - zisofs creation, block-pointer tables, deflate/inflate paths, boot-file zisofs rewind handling.

**Integration role in write pipeline**
- Receives entries incrementally:
  - Normalizes/splits paths, creates virtual dirs, inserts into primary tree, tracks file content in temp storage.
- On close:
  - Finalizes trees, optional boot catalog and boot metadata patching, optional Joliet clone tree, path tables, directory/file extent locations.
  - Emits descriptors in ISO order: system area, PVD/SVD/boot record/terminator, info block, path tables, directory records (+ RR extra records), file data, optional pad.
- Exposes warnings/errors for spec-limit violations (deep dirs, too many dirs, oversized files by ISO level, invalid options).

**Risks and edge cases**
- High structural complexity: many interacting constraints (ISO levels, RR/Joliet coexistence, multi-extent, hardlinks, boot handling).
- Depth/directory limits:
  - strict ISO depth/path-table constraints; RR relocation to `rr_moved` is nontrivial and easy to regress.
- Identifier collision logic:
  - custom resolver and truncation rules differ by ISO level/Joliet; duplicate-heavy trees can hit rename limits.
- Temp-file offset management:
  - shared buffered writer with seek/overwrite behavior (especially zisofs header backfill and boot rewrites) is sensitive to ordering bugs.
- Optional zlib branching:
  - behavior diverges significantly with/without zlib; boot + zisofs path has extra decompression/rewrite complexity.

**Study notes**
- Read in this order for understanding:
  - format registration and defaults (`archive_write_set_format_iso9660`)
  - option parser (`iso9660_options`)
  - entry ingestion (`iso9660_write_header/data/finish_entry`)
  - close-time build orchestration (`iso9660_close`)
  - tree/path table + identifier generation (`isoent_*`, `idr_*`)
  - descriptor emitters (`write_VD`, `write_path_table`, `write_directory_descriptors`, `write_file_descriptors`)
  - optional feature paths (`El Torito`, `zisofs`).
- Key mental model: two-phase build.
  - Phase 1: collect/normalize entries + stage data in temp file.
  - Phase 2: compute ISO layout deterministically, then emit final image sequentially.

