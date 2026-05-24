# Research: sources/base-system/lvm2/libdm/vdo/vdo_reader.c

Source group: `group-003850-617f4e80894c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/libdm/vdo/vdo_parse.c`

- **Purpose**: Shared low-level token parsers used by VDO status/stats parsing code.
- **Important symbols/config**
  - `vdo_parse_eat_space(b,e)`: bounds-safe whitespace skipper.
  - `vdo_parse_tok_eq(b,e,str)`: exact token match against C string.
  - `vdo_parse_uint64(...)`: strict decimal parser with overflow detection; writes `0` on failure.
  - `vdo_parse_operating_mode(...)`: maps token to `enum dm_vdo_operating_mode` via fixed table (`recovering`, `read-only`, `normal`).
- **Dependencies**: `ctype.h` (`isspace`, `isdigit`), `libdm/misc/dmlib.h` logging/macros, `vdo_parse.h`.
- **Integration role**: Reused by both `vdo_status.c` and `vdo_stats.c` to keep parsing behavior consistent.
- **Risks**
  - Numeric parser accepts only unsigned base-10 digits (no signs/hex), so format drift upstream will fail parse.
  - `vdo_parse_uint64` mutates output to `0` on error; caller must check return code to avoid silent semantic confusion.
- **Study notes**: This file defines the canonical token semantics for VDO text parsing; changes here ripple into multiple parsers.

---

## `sources/base-system/lvm2/libdm/vdo/vdo_parse.h`

- **Purpose**: Public header for shared VDO token parsing helpers.
- **Important symbols/config**: Declarations for the four helper functions above; no structs/macros defined here.
- **Dependencies**: Implicitly depends on consumers having appropriate enum/type context for `vdo_parse_operating_mode`/`uint64` targets.
- **Integration role**: Contract between generic parsing helpers and parser implementations (`vdo_status`, `vdo_stats`).
- **Risks**: `void *context` API is flexible but type-unsafe; misuse is compile-time silent.
- **Study notes**: Thin interface layer; behavior lives entirely in `vdo_parse.c`.

---

## `sources/base-system/lvm2/libdm/vdo/vdo_reader.c`

- **Purpose**: Simplified binary parser for VDO on-disk superblock/metadata to extract logical block count (`dm_vdo_parse_logical_size`).
- **Important symbols/config**
  - `_MAGIC_NUMBER = "dmvdo001"` gate for VDO geometry block recognition.
  - Packed on-disk structs (`vdo_header`, `vdo_volume_geometry`, `vdo_component_41_0`, etc.).
  - Endianness decode helpers (`le32toh`/`le64toh`) for selected fields only.
  - Version handling:
    - Geometry format major `4` handled via `vdo_volume_geometry_4`.
    - Geometry format major `5` handled via `vdo_volume_geometry`.
    - Component version check rejects `>41`.
  - Region offset calculation: `(data_region.start_block - bio_offset) * 4096`.
- **Dependencies**: Linux/block APIs (`open`, `ioctl(BLKGETSIZE64)`, `fstat`, `lseek`, `read`), `lib/mm/xlate.h` (endianness), `dmlib` logging/macros.
- **Integration role**: Supplies logical size discovery from raw backend device/file without relying on full VDO library.
- **Risks**
  - Hard-coded 4 KiB block math and simplified struct interpretation may break if on-disk format evolves.
  - `read()` checks only minimum byte counts; partial/short reads beyond threshold are not deeply validated.
  - Packed struct `memcpy` parsing assumes layout compatibility with stored format.
  - Limited version tolerance (`>41` rejected) can block newer metadata.
- **Study notes**: This is intentionally narrow/surgical parsing, not a full metadata validator.

---

## `sources/base-system/lvm2/libdm/vdo/vdo_stats.c`

- **Purpose**: Parses kernel-emitted nested VDO stats string (`{ key : value, ... }`) into structured stats and optional label/value list.
- **Important symbols/config**
  - `MAX_STATS = 250` cap for recorded fields in “full” mode.
  - `_parse_group(...)`: recursive descent walker with `MAX_NESTING_DEPTH = 16`.
  - `_build_label(...)`: converts hierarchical camelCase keys into space-separated labels.
  - `_parse_field(...)`: maps known labels into `struct dm_vdo_stats` fields; stores all pairs when full mode enabled.
  - `dm_vdo_stats_parse(mem, stats_str, flags)`: single allocation containing header + optional fields + stats payload.
  - `DM_VDO_STATS_FULL` flag controls whether `fields[]` collection is materialized.
- **Dependencies**: `vdo_parse.*` helpers, `libdevmapper` types (`dm_vdo_stats_full`, enums/flags), `dmlib` allocators (`dm_zalloc`, pool variants), C stdlib/string/ctype.
- **Integration role**: Bridges kernel text status payloads to typed userspace metrics used by LVM/device-mapper tooling.
- **Risks**
  - Unknown labels are kept only in optional fields list; no strict schema enforcement.
  - Depth and field caps can truncate pathological input coverage.
  - Tokenizer treats punctuation/whitespace as delimiters only; quoted/escaped formats are unsupported.
- **Study notes**: Good example of tolerant parsing: populate known counters, preserve optional observability when requested.

---

## `sources/base-system/lvm2/libdm/vdo/vdo_status.c`

- **Purpose**: Parses space-delimited VDO target status line into `struct dm_vdo_status`.
- **Important symbols/config**
  - Enum token parsers:
    - `_parse_compression_state`: `online|offline`
    - `_parse_recovering`: `recovering|-`
    - `_parse_index_state`: `error|closed|opening|closing|offline|online|unknown`
  - `_parse_field(...)` generic field parser with per-field error messages.
  - `dm_vdo_status_parse(mem, input, result)` expects fixed token order:
    1. device
    2. operating mode
    3. recovering
    4. index state
    5. compression state
    6. used blocks
    7. total blocks
- **Dependencies**: `vdo_parse.*`, `libdevmapper` structs/enums, `dmlib` alloc/pool APIs, libc string/ctype/varargs.
- **Integration role**: Core status parser used by libdm and explicitly noted as shared with VDO `dmeventd` plugin.
- **Risks**
  - Strict positional format; any kernel output reordering/additional tokens causes failure (`too many tokens`).
  - `void*` parse callbacks remain type-unsafe.
  - Error surface is string-only in `result->error` (no structured error codes).
- **Study notes**: This parser is intentionally strict and deterministic versus the more flexible nested stats parser.

---

## `sources/base-system/lvm2/libdm/vdo/vdo_target.c`

- **Purpose**: Validates VDO target parameter ranges and logical size limits before target creation/use.
- **Important symbols/config**
  - Entry point: `dm_vdo_validate_target_params(const struct dm_vdo_target_params *vtp, uint64_t vdo_size)`.
  - Range checks for IO size, cache/memory sizes, era length, slab size, discard size, and multiple thread-count knobs.
  - Write policy whitelist:
    - `SYNC`, `ASYNC`, `ASYNC_UNSAFE`, `AUTO`.
  - Coupled constraint: `hash_zone_threads`, `logical_threads`, `physical_threads` must be all zero or all non-zero.
  - Logical size upper bound: `DM_VDO_LOGICAL_SIZE_MAXIMUM`.
- **Dependencies**: `dmlib` logging + constants/macros/types (`DM_VDO_*`, `DM_SECTOR_SHIFT`, `FMTu64`).
- **Integration role**: Defensive gatekeeper for VDO target configuration sanity in LVM2/libdm workflows.
- **Risks**
  - Validation is tied to compile-time constants; outdated limits can reject valid newer kernel capabilities.
  - Function aggregates failures via logs + boolean return, so caller must inspect return and log stream for detail.
- **Study notes**: Central policy point for parameter admissibility; valuable place to compare userspace vs kernel capability drift.

