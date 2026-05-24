# Research: sources/base-system/lvm2/lib/config/config_settings.h

Source group: `group-003801-ce94effead58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/lib/config/config.c`

### Purpose
Core implementation of LVM2 config lifecycle: open/read/parse config trees, apply override layers (string/profile), validate against schema, merge trees, emit config output, and resolve effective values (with defaults and runtime defaults).

### Important symbols/configuration
- `struct config_source`, `struct config_file`: per-tree source metadata (type, timestamp, file info, check handle).
- `_cfg_def_items[]`: generated schema table from `config_settings.h` via macro expansion.
- Source helpers: `config_open`, `config_file_check`, `config_file_changed`, `config_file_read_fd`, `config_file_read_from_file`.
- Cascade/override ordering:
  - `CONFIG_STRING -> CONFIG_PROFILE_COMMAND -> CONFIG_PROFILE_METADATA -> CONFIG_FILE/CONFIG_MERGED_FILES`
  - implemented by `override_config_tree_from_string`, `_override_config_tree_from_*_profile`.
- Validation path:
  - `config_def_check` + recursive node checks (`_config_def_check_node*`)
  - type checks, profilable restrictions, disallowed flags (e.g. interactive mode), diff-from-default marking (`CFG_DIFF`).
- Default machinery:
  - runtime/static default selectors via `cfg_def_get_default_*` macros.
  - encoded array defaults decoded by `_get_def_array_values` (`#S/#I/#F/#B` encoding).
- Config output/dump:
  - `config_write` with tree/list modes, comments, versions, deprecated markers, values-only formatting.
- Profile lifecycle:
  - `add_profile`, `load_profile`, `load_pending_profiles`.
- Runtime default getters implemented here (e.g. cache path, backup/archive/profile dirs, thin/cache/vdo defaults).

### Dependencies
- Heavy use of `libdevmapper` config tree/value/node APIs (`dm_config_*`, `dm_hash_*`, pools).
- Device IO abstraction (`struct device`, `dev_read_bytes`, `dev_fd`, flags).
- `cmd_context` for global state (`cft`, tags, profile params, hash cache, system_dir, kernel version).
- Schema/default inputs from `config_settings.h` and `defaults.h`.

### Integration role
This is the glue between static config schema and runtime behavior. Most command code reads effective config through this layer, and profile handling/validation correctness depends on this file.

### Risks
- Cascade manipulation is pointer-heavy; wrong insertion/removal order can silently change precedence.
- Static buffers in some runtime default helpers (`static char buf[PATH_MAX]`) are not thread-safe.
- `config_file_read_from_file` uses a temporary “fake” device object; lifetime assumptions must remain local.
- Validation behavior is policy-sensitive (`config/checks`, suppress flags, interactive disallow flags), so testing needs both strict and relaxed modes.
- Version encoding (`vsn` 16-bit packing) is bounded; overflow risk if major/minor/patch exceed allocated bits.

### Study notes
- When adding a new config setting, trace all 4 layers: schema entry, default type, validation flags, and accessor usage.
- For profile-related issues, inspect both profilable flags and insertion order.
- For “why value used” debugging, check `CFG_DIFF` and tree type output (`CFG_DEF_TREE_FULL/DIFF/MISSING`).

---

## FILE: `sources/base-system/lvm2/lib/config/config.h`

### Purpose
Public contract for LVM2 config subsystem: data model (sources, profiles, schema item types/flags), validation handles, tree generation/output specs, and accessor APIs.

### Important symbols/configuration
- `config_source_t`: source precedence categories (`FILE`, `STRING`, command/metadata profiles, special file).
- `struct profile`, `struct profile_params`: profile registry and load state in command context.
- Schema types/flags:
  - types: `CFG_TYPE_*`
  - flags: `CFG_PROFILABLE`, `CFG_PROFILABLE_METADATA`, `CFG_DEFAULT_UNDEFINED`, `CFG_DISALLOW_INTERACTIVE`, etc.
- `cfg_def_item_t`: schema row (id, parent, name, type, flags, versions, defaults, comments).
- `config_def_tree_spec`: controls generated tree shape (full/missing/new/profilable/diff/list, comments, versions, filtering).
- `struct cft_check_handle`: reusable validation/check-diff state.
- APIs for:
  - load/override/merge/write
  - typed lookups (`find_config_tree_*`)
  - profile loading
  - runtime default function declarations.

### Dependencies
- Depends on `libdevmapper` types and `struct device`.
- Pulls generated config IDs from `config_settings.h` include-time macro expansion.

### Integration role
Acts as the interface used by commands, metadata code, and reporting/dump tooling to read effective settings and enforce schema constraints.

### Risks
- `CFG_PROFILABLE_METADATA` intentionally includes `CFG_PROFILABLE` bits; misuse in checks can be subtle.
- `status[CFG_COUNT]` sizing ties correctness to enum generation order.
- `vsn()` bit packing comment indicates upper bound (`7.15.511`), so future versioning needs care.

### Study notes
- Two accessor families matter:
  - `find_config_node/find_config_bool`: direct tree, no override checks.
  - `find_config_tree_*`: applies temporary local profile overlays.
- `config_def_tree_spec` is central for `lvmconfig` behavior.

---

## FILE: `sources/base-system/lvm2/lib/config/config_settings.h`

### Purpose
Single declarative schema for all LVM config sections/settings: names, hierarchy, types, defaults, versioning, deprecation, profile eligibility, and human-facing documentation text.

### Important symbols/configuration
- Macro DSL: `cfg_section`, `cfg`, `cfg_array`, `cfg_runtime`, `cfg_array_runtime`.
- Root + major sections: `config`, `devices`, `allocation`, `log`, `backup`, `global`, `activation`, `metadata`, `report`, `dmeventd`, `tags`, `local`, etc.
- Preambles: `CFG_PREAMBLE_GENERAL`, `CFG_PREAMBLE_LOCAL`.
- Encoded array defaults convention (`#S...#I...`).
- Runtime-default entries must have corresponding `get_default_<id>` functions in config code.
- Version/deprecation metadata is embedded per item (`since_version`, `deprecated_since_version`, deprecation comments).

### Dependencies
- Includes `defaults.h` for default constant values and compile-time feature toggles.
- Uses many build-time macros/constants (paths, command names, DM/VDO limits).

### Integration role
Drives multiple generated artifacts simultaneously:
- enum IDs (`CFG_*`)
- `_cfg_def_items` schema table
- validation rules
- `lvmconfig` output content/comments/version annotations.

### Risks
- Large macro file: easy to introduce parent/type/flag/version inconsistencies.
- Runtime default entries break if getter prototypes/implementations drift.
- Deprecated items remain in schema for compatibility; consumers must filter by tree spec/version correctly.

### Study notes
- Treat this as source-of-truth; avoid hardcoding setting names elsewhere.
- When adding settings, verify:
  1. parent path and flags,
  2. profile policy flags,
  3. defaults/unconfigured defaults,
  4. docs and version metadata.

---

## FILE: `sources/base-system/lvm2/lib/config/defaults.h`

### Purpose
Compile-time default value catalog for LVM settings (booleans, ints, strings, paths, command defaults, feature toggles, report formats, device/activation behavior).

### Important symbols/configuration
- Core sizing/alignment defaults (`FIRST_PE_AT_ONE_MB_*`, extent/stripe/chunk defaults).
- Device scanning/filtering defaults, cache/thin/vdo defaults.
- Locking and activation defaults (`DEFAULT_USE_LVMLOCKD`, `DEFAULT_ACTIVATION_MODE`, etc.).
- Reporting/logging defaults (`DEFAULT_*_COLS`, sort orders, output format).
- External tool paths/options (`thin_*`, `cache_*`, `vdo_*`, `fsadm`, helpers).
- Conditional defaults based on build macros (`THIN_CHECK_NEEDS_CHECK`, `CACHE_CHECK_NEEDS_CHECK`, `DEVMAPPER_SUPPORT`, etc.).

### Dependencies
- Consumes compile-time macros from build/configure and DM headers (e.g., `DM_VDO_*`, command path macros).

### Integration role
Provides literal default values referenced by `config_settings.h`, which then flow into generated schema and runtime value resolution.

### Risks
- Build-environment-dependent defaults can differ across distributions/builds.
- Unit conventions vary by setting (KiB, MiB, sectors, booleans-as-int), so call sites must interpret carefully.
- Changing defaults can alter behavior for users who rely on commented/defaulted config lines.

### Study notes
- Distinguish “compiled default” from “effective runtime value” (runtime defaults may override based on context/kernel/config).
- For regression analysis, diff this file across versions alongside `config_settings.h` version metadata.

