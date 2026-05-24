# Research: sources/base-system/lvm2/lib/format_text/import-export.h

Source group: `group-003809-69b4c29f659c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/lib/format_text/archive.c`
- Purpose: Implements archive file lifecycle for VG metadata snapshots (`<vg>_<index>-<rand>.vg`), including scanning, listing, display, and expiry pruning.
- Important symbols/config: `_split_vg`, `_scan_archive`, `_remove_expired`, `archive_vg`, `archive_list`, `archive_list_file`, `backup_list`; retention controls are `retain_days` and `min_archives`.
- Dependencies: text import/export (`text_vg_export_file`, `text_read_metadata_file`), filesystem ops (`scandir`, `stat`, `unlink`, `rename`), dm list/pool helpers, command context format instance creation.
- Integration role: Called by higher-level archiver flow before/after metadata changes; also powers user-facing archive listing/inspection.
- Risks: Filename parsing assumptions (`*.vg`, underscore index), TOCTOU around `stat`/`unlink` (partially acknowledged), archive count/size can grow large, and temp/rename failure path still returns success at end of `archive_vg`.
- Study notes: Archive ordering is by parsed numeric index (not mtime), and expiry walk iterates oldest first via reverse list traversal.

### `sources/base-system/lvm2/lib/format_text/archiver.c`
- Purpose: Orchestrates archive/backup policy, initialization, execution, restore, and “current backup” consistency checks.
- Important symbols/config: `archive_init/enable/exit`, `backup_init/enable/exit`, `_archive`, `backup_locally`, `backup_restore_vg`, `backup_restore_from_file`, `check_current_backup`.
- Dependencies: locking/signal/memlock helpers, text format read/write paths, lvmcache, PV/VG write/commit routines, filesystem access checks.
- Integration role: Main control plane invoked by command execution flow around VG mutation (pre-change archive, post-change backup).
- Risks: Read-only FS handling differs by compulsory/non-compulsory mode, restore path has thin-volume force caveat, and PV restore logic is sensitive to cache/device resolution.
- Study notes: `check_current_backup` compares seqno+VG ID; if stale/missing it archives old/new then writes backup, while suppressing noisy logs.

### `sources/base-system/lvm2/lib/format_text/archiver.h`
- Purpose: Public API contract for archive/backup subsystem.
- Important symbols/config: archive/backup init/enable/run/list/remove/restore function declarations; `check_current_backup`.
- Dependencies: metadata exported types (`cmd_context`, `volume_group`, `pv_create_args`).
- Integration role: Header boundary used by command and metadata layers.
- Risks: No policy in header itself; correctness depends on callers honoring archive-before/backup-after sequencing.
- Study notes: Comments clearly distinguish archive (historical, many files) vs backup (single current copy).

### `sources/base-system/lvm2/lib/format_text/export.c`
- Purpose: Serializes in-memory VG/PV/LV/historical-LV structures into LVM text metadata format (file or raw buffer).
- Important symbols/config: `formatter` abstraction, `text_vg_export_file`, `text_vg_export_raw`, `_text_vg_export`, `out_*` helpers, `_print_vg/_print_pvs/_print_lvs`.
- Dependencies: metadata model, segtype export hooks, flag printers, radix tree for PV name indexing, config tree conversion.
- Integration role: Core writer used by archive/backup and raw metadata commit path.
- Risks: Buffer growth and formatting failures must be handled carefully; compatibility logic (e.g., `WRITE_LOCKED`, segtype flags) is subtle and affects old/new reader behavior.
- Study notes: Export supports comment-rich file output and compact raw output; raw mode auto-resizes buffer and is later parsed back for validation in write path.

### `sources/base-system/lvm2/lib/format_text/flags.c`
- Purpose: Maps status bitmasks to/from textual arrays in metadata.
- Important symbols/config: `_vg_flags/_pv_flags/_lv_flags`, `print_flags`, `read_flags`, `read_lvflags`, `print_segtype_lvflags`.
- Dependencies: metadata flag constants, config value parsing, string emit helpers.
- Integration role: Shared encoding/decoding utility used by import/export.
- Risks: Unknown flags can hard-fail reads; transitional compatibility case (`CACHE_VOL`) is handled specially; leftover bits trigger inconsistency warnings.
- Study notes: Segtype flags are intentionally parsed from LV `type` suffix (`+FLAG`) to enforce incompatibility for older code.

### `sources/base-system/lvm2/lib/format_text/format-text.c`
- Purpose: Implements text format backend for reading/writing VG metadata in files and on-disk raw metadata areas (MDA), including commit/precommit mechanics and PV layout operations.
- Important symbols/config: `text_fid_context`, raw MDA header I/O (`raw_read_mda_header`, `_raw_write_mda_header`), `_vg_write_raw`, `_vg_precommit_raw`, `_vg_commit_raw`, `_vg_revert_raw`, `create_text_format`.
- Dependencies: device I/O, CRC, endian translation, label/lvmcache subsystems, config parse/export paths, metadata area ops tables.
- Integration role: Central format handler (`format_handler`) plugged into LVM; bridges high-level VG operations with low-level metadata persistence.
- Risks: Complex circular-buffer math (wrap/alignment/overlap), strict max metadata sizing, multi-step atomicity depends on precommit/commit sequence, and cache/header mismatch paths can drop bad MDAs.
- Study notes: Two-slot `raw_locn` design is key: slot1 precommit, slot0 committed. New text is written first; pointers are switched in later phases.

### `sources/base-system/lvm2/lib/format_text/format-text.h`
- Purpose: Public declarations/constants for text format module.
- Important symbols/config: `FMT_TEXT_*` constants, `archive_*`/`backup_list` declarations, `text_context`, `create_text_format`, metadata area helpers, `preserve_text_fidtc/free_text_fidtc`.
- Dependencies: metadata core types.
- Integration role: Shared interface between format core, archiver, label code, and callers.
- Risks: API consumers must pair context lifecycle calls correctly.
- Study notes: Documents max MDAs per PV (`2`) and file-based metadata context (`path_live/path_edit/desc`).

### `sources/base-system/lvm2/lib/format_text/import-export.h`
- Purpose: Shared import/export contract and format constants.
- Important symbols/config: `CONTENTS_FIELD/VALUE`, `FORMAT_VERSION_*`, `pv_vg_lv_e`, mask kinds (`COMPATIBLE_FLAG/STATUS_FLAG/SEGTYPE_FLAG`), `text_vg_version_ops`.
- Dependencies: config, metadata, lvmcache types.
- Integration role: Glue header for parser/writer/versioned reader implementations.
- Risks: Version-op table correctness is critical; wrong check/read implementation can mis-parse metadata.
- Study notes: Defines both full metadata read and summary read APIs, enabling fast scan paths.

### `sources/base-system/lvm2/lib/format_text/import.c`
- Purpose: Dispatch layer for text metadata import; initializes version handlers, reads summaries/full VGs, and supports config-tree import.
- Important symbols/config: `_text_vsn_list`, `_init_text_import`, `text_read_metadata_summary`, `text_read_metadata`, `import_vg_from_config_tree`.
- Dependencies: config reader, versioned ops (`import_vsn1`), checksum-assisted skip-parse optimization.
- Integration role: Used by scan/read paths and restore logic to materialize VG objects.
- Risks: Skip-parse optimization relies on checksum+size consistency; stale assumptions could hide parsing issues if not validated by checksum path.
- Study notes: Full read caches checksum/size in `cached_vg_fmtdata` so subsequent device reads can avoid reparsing identical metadata.

### `sources/base-system/lvm2/lib/format_text/import_vsn1.c`
- Purpose: Version-1 metadata parser for VG/PV/LV/historical-LV structures and summaries.
- Important symbols/config: `_vsn1_check_version`, `_read_vg`, `_read_pv`, `_read_lvnames`, `_read_lvsegs`, `text_import_areas`, `_read_vgsummary`.
- Dependencies: metadata alloc/link helpers, segtype handlers, flags parser, config tree traversal, lock/profile alloc helpers.
- Integration role: Primary concrete parser behind `text_vg_version_ops`.
- Risks: Many structural validations can fail hard (segment counts, area arrays, IDs, flags), and malformed manual metadata edits are a major failure source.
- Study notes: Parsing is staged: create LV shells first, then parse segments and interconnections; this supports forward references.

### `sources/base-system/lvm2/lib/format_text/layout.h`
- Purpose: Defines on-disk structures and layout constants for PV headers and MDA headers.
- Important symbols/config: `pv_header`, `pv_header_extension`, `raw_locn`, `mda_header`, `RAW_LOCN_IGNORED`, `MDA_HEADER_SIZE`, `FMTT_MAGIC`, `PV_HEADER_EXTENSION_VSN`.
- Dependencies: metadata/config/cache/id headers.
- Integration role: Canonical disk layout contract used by label read/write and raw metadata I/O.
- Risks: Packed struct + endian conversion correctness is essential; layout drift breaks compatibility.
- Study notes: `raw_locn` contains offset/size/checksum/flags and supports ignored MDAs for balancing/repair flows.

### `sources/base-system/lvm2/lib/format_text/text_export.h`
- Purpose: Export-side helper API/macros for formatted metadata output.
- Important symbols/config: macros `outsize`, `outhint`, `outfc`, `outf`, `outnl`; function declarations with `warn_unused_result`.
- Dependencies: formatter/lv_segment/config node forward types.
- Integration role: Lightweight abstraction used heavily by `export.c` and segtype exporters.
- Risks: Macro-driven early returns require caller discipline; misuse can hide control flow.
- Study notes: API explicitly supports comment-bearing and plain output paths.

### `sources/base-system/lvm2/lib/format_text/text_import.h`
- Purpose: Import-side helper declaration for segment area parsing.
- Important symbols/config: `text_import_areas`.
- Dependencies: lv segment and config node/value types.
- Integration role: Called by segtype import code and `import_vsn1` parser to map textual area references to PV/LV objects.
- Risks: Incorrect area ordering/types causes hard parse failure.
- Study notes: Very small header; centralizes one critical parser helper.

### `sources/base-system/lvm2/lib/format_text/text_label.c`
- Purpose: Implements label handler for LVM2 text format: detect/read/write PV label sectors, build cache entries, and scan MDAs for VG summaries.
- Important symbols/config: `_text_ops` (`can_handle/write/read/...`), `label_check_pv_layout`, `_read_mda_header_and_metadata`, `text_labeller_create`, `add_da/add_ba/add_mda`.
- Dependencies: label subsystem, lvmcache, layout structs, raw header readers, summary reader.
- Integration role: Entry point during device scan; seeds lvmcache with PV/VG metadata locations and health status.
- Risks: Corrupt headers/metadata trigger complex fallback and bad-MDA quarantine; duplicate PV handling depends on lvmcache duplicate resolution.
- Study notes: Strong defensive parsing: validates label layout bounds first, then reads each MDA summary, and removes bad MDAs from active use while preserving for repair.

