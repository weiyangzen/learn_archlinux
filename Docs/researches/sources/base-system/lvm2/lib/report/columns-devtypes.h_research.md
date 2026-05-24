# Research: sources/base-system/lvm2/lib/report/columns-devtypes.h

Source group: `group-003828-3d5bb18a22ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/lib/report/columns-cmdlog.h`
- **Purpose**: Declares command-log report columns via `FIELD(...)` macro entries (sequence, type/context, object identifiers, message, errno/retcode).
- **Important symbols/config**: `FIELD(CMDLOG, cmd_log_item, ...)`; headings like `Seq`, `LogType`, `ObjID`, `RetCode`; ordering controls help/report output order.
- **Dependencies**: Requires macro definitions from includer (`report.c` / property builders) and `struct cmd_log_item` layout compatibility.
- **Integration role**: Included into report field tables for `CMDLOG` output and command logging APIs.
- **Risks**: Renaming/reordering fields changes user-facing `-o` behavior; mismatched field id/function names can break dispatch.
- **Study notes**: Compare against `struct cmd_log_item` in `report.h` and `report_cmdlog()` population in `report.c`.

## `sources/base-system/lvm2/lib/report/columns-devtypes.h`
- **Purpose**: Defines report columns for `devtypes` command.
- **Important symbols/config**: `FIELD(DEVTYPES, devtype, ...)` for `DevType`, `MaxParts`, `Description`.
- **Dependencies**: Expects `type_devtype` alias and display functions (`_devtype_name_disp`, etc.) from includer context.
- **Integration role**: Drives static field table used when report type includes `DEVTYPES`.
- **Risks**: Field metadata (type/width/name) is user-visible and selection-visible; incorrect sort/data types affect filtering/output.
- **Study notes**: Tie `name` to `/proc/devices` semantics and `max_partitions` interpretation.

## `sources/base-system/lvm2/lib/report/columns.h`
- **Purpose**: Master schema for LVM reportable fields (LVS/LVSINFO/LVSSTATUS/LABEL/PVS/VGS/SEGS/PVSEGS).
- **Important symbols/config**: Massive `FIELD(type, struct, sort_type, heading, struct_field, width, reporting_function, field_id, description, settable)` list; strict grouping comments indicate required ordering by report type.
- **Dependencies**: Consumed by multiple compile units with different `FIELD` macro expansions (enum ids, property tables, report field descriptors).
- **Integration role**: Central contract connecting CLI columns, property accessors, display functions, and selection field IDs.
- **Risks**: Any new field needs synchronized getter/setter/display/reserved-value support; duplicate headings with different ids (e.g., same label text) can confuse maintenance.
- **Study notes**: Trace one field end-to-end (`field_id` -> `_..._disp` -> property getter/setter -> reserved names).

## `sources/base-system/lvm2/lib/report/properties.c`
- **Purpose**: Implements property get/set dispatch for PV/VG/LV/SEG/PVSEG using generated handlers and a `_properties[]` table from `columns.h`.
- **Important symbols/config**:  
  - Macro families `GET_*_PROPERTY_FN`, `SET_*_PROPERTY_FN`.  
  - `_properties[] = { #include "columns.h", sentinel }`.  
  - Public APIs `lv_get_property`, `vg_set_property`, etc.  
  - Many fields mapped to `prop_not_implemented_get/set` placeholders.
- **Dependencies**: `prop_common` macros/functions, metadata/activation helpers (`lv_*`, `vg_*`, `pv_*`), sector-size conversions, dm percent/status APIs.
- **Integration role**: Backend for programmatic property access and limited mutation (notably `vg_mda_copies` set path is implemented).
- **Risks**:  
  - Large read-only surface exposed as “not implemented” setters/getters can surprise callers.  
  - Unit conversions (`* SECTOR_SIZE`) must stay consistent with display/report layers.  
  - Some getters return defaults/0 on unsupported LV types, which may mask state vs “undefined”.
- **Study notes**: Build a matrix of `field_id -> get/set implementation status`; compare semantics with report-side undefined handling.

## `sources/base-system/lvm2/lib/report/properties.h`
- **Purpose**: Public interface for property get/set operations on LV/VG/PV/segments.
- **Important symbols/config**: Function prototypes for `*_get_property` and `*_set_property`; includes `prop_common.h` and report/metadata types.
- **Dependencies**: Depends on `struct lvm_property_type` definition and metadata structs.
- **Integration role**: Stable include boundary between callers and `properties.c` implementation.
- **Risks**: API shape is simple, but behavior depends on many per-field “not implemented” paths.
- **Study notes**: Use alongside `columns.h` and `properties.c` to determine which fields are actually mutable/readable.

## `sources/base-system/lvm2/lib/report/report.c`
- **Purpose**: Core reporting engine wiring for field formatting, selection reserved values, object adapters, report initialization, and row emission (including cmdlog/devtypes).
- **Important symbols/config**:  
  - `_report_types`, `_devtypes_report_types`, `_log_report_types`.  
  - `_fields/_devtypes_fields/_log_fields` generated from `columns*.h`.  
  - `_report_reserved_values` generated from `values.h`.  
  - Fuzzy time parser/translator (`_lv_time_handler*`) for selection on time fields.  
  - Many `_..._disp` formatters for each field.
- **Dependencies**: Heavy use of metadata, activation/device-mapper status APIs, display helpers, lockd, cache/persist/device-id subsystems, and `dm_report_*` framework.
- **Integration role**: Converts internal LVM objects/status into typed report fields; also powers selection criteria parsing and reserved-name matching.
- **Risks**:  
  - Very high coupling and macro indirection make regressions easy when adding fields.  
  - Undefined-value handling is inconsistent across field types (blank vs reserved token vs numeric sentinel).  
  - Fuzzy time parsing is complex; edge-case ambiguity/timezone/DST behavior can be subtle.
- **Study notes**: Start from `report_init()` and `report_object()` paths, then inspect one domain slice (e.g., cache/thin/vdo fields) end-to-end.

## `sources/base-system/lvm2/lib/report/report.h`
- **Purpose**: Public API and constants for report subsystem.
- **Important symbols/config**: Bitmask report types (`LVS`, `VGS`, `CMDLOG`, `DEVTYPES`, etc.), `report_headings_t`, `selection_handle`, `cmd_log_item`, report lifecycle and emit functions.
- **Dependencies**: Exposes metadata/activation/label types to report callers.
- **Integration role**: Entry points for command code to initialize reports, push objects, emit output, and emit command-log rows.
- **Risks**: Bitmask combinations determine field/object tables; misuse can select incompatible report contexts.
- **Study notes**: Map flags here to branching in `report_init()` and object adapters in `report.c`.

## `sources/base-system/lvm2/lib/report/values.h`
- **Purpose**: Declares reserved/synonym values used for report display and selection parsing (especially binary fields and undefined states).
- **Important symbols/config**: `TYPE_RESERVED_VALUE`, `FIELD_RESERVED_VALUE`, `FIELD_RESERVED_BINARY_VALUE`; canonical-first-name rule; fuzzy/dynamic handlers for `lv_time` and `lv_time_removed`.
- **Dependencies**: Included multiple times in `report.c` under different macro definitions to generate constants and registration arrays.
- **Integration role**: Provides shared vocabulary (`active`, `read-only`, `undefined`, `auto`, etc.) used by selection engine and output normalization.
- **Risks**: First synonym becomes display canonical; changing ordering silently changes output text and selection expectations.
- **Study notes**: For any new field semantics, decide whether synonyms/reserved-range/fuzzy handling are needed before adding display code.

