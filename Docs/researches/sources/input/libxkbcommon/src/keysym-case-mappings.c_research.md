# Research: sources/input/libxkbcommon/src/keysym-case-mappings.c

Source group: `group-022738-4dbc8f516a05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/src/atom.c`
- **Purpose:** Implements internal atom interning (string ↔ integer ID) via an insert-only linear-probing hash table plus a reverse string array.
- **Important symbols/config:** `struct atom_table`, `hash_buf()` (FNV-1a style), `atom_intern()`, `atom_text()`, sentinel `XKB_ATOM_NONE == 0`, reserved index slot `0`.
- **Dependencies:** `atom.h`, `darray.h`, `utils.h`, libc alloc/string APIs.
- **Integration role:** Central shared name store used by context/keymap code for modifier/key/layout/LED names.
- **Risks:** Rehashing clears/rebuilds whole index; heavy churn can cost CPU. Table depends on power-of-two `index_size` and skipping slot 0. Allocation failures return `XKB_ATOM_NONE`, so callers must treat that as hard failure.
- **Study notes:** `add=false` lookup path is performance-critical; examine call sites that may repeatedly probe missing atoms.

### `sources/input/libxkbcommon/src/atom.h`
- **Purpose:** Private interface for atom table lifecycle and lookup/intern operations.
- **Important symbols/config:** `xkb_atom_t` (`darray_size_t`), `XKB_ATOM_NONE`, `atom_table_new/free/size/intern/text`.
- **Dependencies:** `darray.h`, `utils.h`, `config.h`.
- **Integration role:** Used by `xkb_context` and keymap internals for stable symbolic identifiers.
- **Risks:** Atom width inherits `darray_size_t`; portability assumptions depend on that typedef.
- **Study notes:** `xkb_atom_steal()` is declared in `context.h` but implemented elsewhere; worth tracing for allocation optimization behavior.

### `sources/input/libxkbcommon/src/context-priv.c`
- **Purpose:** Internal context helpers: getenv policy, lazy include-path init, atom wrappers, logging dispatch, temp buffer, and RMLVO default/sanitization.
- **Important symbols/config:** `xkb_context_init_includes()`, `xkb_context_sanitize_rule_names()`, `xkb_log()`, `xkb_context_get_buffer()`, env vars `XKB_DEFAULT_*`.
- **Dependencies:** `context.h`, `atom.h`, `rmlvo.h`, `utils.h`, public `xkbcommon.h`.
- **Integration role:** Connects context configuration to keymap compilation defaults and diagnostics.
- **Risks:** Variant handling intentionally depends on layout presence; callers passing variant-only input get override/warning. Ring-like text buffer can invalidate previous temporary strings.
- **Study notes:** Verify all paths that consume sanitized `rmlvo` respect the “layout/variant paired” rule.

### `sources/input/libxkbcommon/src/context.c`
- **Purpose:** Core `xkb_context` implementation: include path management, defaults/env handling, logging config, refcount lifecycle.
- **Important symbols/config:** `xkb_context_new/ref/unref`, include path append/reset/get, env vars (`XKB_CONFIG_ROOT`, `XKB_CONFIG_EXTRA_PATH`, extension path vars), flags (`XKB_CONTEXT_NO_*`), optional extension directory scanning.
- **Dependencies:** `context.h`, `darray.h`, `messages-codes.h`, `utils.h`, POSIX fs APIs.
- **Integration role:** Bootstraps runtime environment used by keymap parsing/compilation and all logging.
- **Risks:** Lazy default includes can make behavior depend on first include-path access time. Environment-driven paths may be empty strings (accepted by design). Extension dir scanning requires filesystem permissions and may silently skip entries with debug logs.
- **Study notes:** The legacy-root fallback warning references xkeyboard-config 2.45 path changes; verify downstream packaging assumptions.

### `sources/input/libxkbcommon/src/context.h`
- **Purpose:** Private `xkb_context` struct layout and internal API/macros for logging, atoms, include-path failures, RMLVO sanitization.
- **Important symbols/config:** `struct xkb_context` fields (log fn/levels, include arrays, atom table, flags, text buffer), log helper macros (`log_dbg/info/warn/err`), `xkb_context_getenv`.
- **Dependencies:** `xkbcommon.h`, `atom.h`, `darray.h`, `messages-codes.h`, `rmlvo.h`, `utils.h`.
- **Integration role:** Shared contract between context, keymap, parser, and diagnostics internals.
- **Risks:** Bitfields/inline storage choices are ABI-sensitive internally; misuse of `text_buffer` helpers can produce transient pointer bugs.
- **Study notes:** Logging macro family prepends message IDs; useful anchor for tracing structured diagnostics.

### `sources/input/libxkbcommon/src/darray.h`
- **Purpose:** Macro-based dynamic array utility used pervasively across libxkbcommon internals.
- **Important symbols/config:** `darray(type)` struct macro, `darray_append/resize/free/foreach`, `darray_next_alloc()` doubling policy, `darray_size_t` (`unsigned int`).
- **Dependencies:** libc `stdlib/string/assert`, `utils.h`.
- **Integration role:** Fundamental container for strings, keymap tables, and intermediate parser state.
- **Risks:** Macro API has minimal runtime safety; many ops assume allocation success and valid indices. `darray_size_t`/`UINT_MAX` limits can matter for very large generated data.
- **Study notes:** Track callers that rely on `darray_resize` without explicit OOM checks.

### `sources/input/libxkbcommon/src/features.c`
- **Purpose:** Generated runtime predicate for “is enum/flag value supported” across public feature enums.
- **Important symbols/config:** `xkb_feature_supported()`, helper validators for mask/array/flags.
- **Dependencies:** `xkbcommon-features.h`, generated `features/enums.h`, `utils.h`.
- **Integration role:** Capability/validation gate for API consumers and tooling.
- **Risks:** Fully generated switch: correctness depends on codegen inputs staying in sync with headers.
- **Study notes:** Good candidate for snapshot tests whenever enums evolve.

### `sources/input/libxkbcommon/src/features.c.jinja`
- **Purpose:** Jinja template generating `features.c`.
- **Important symbols/config:** Template logic branches by enum shape (`flag`, `mask`, `array`) and metadata helpers (`enum_name_from_feature`, `has_zero`, etc.).
- **Dependencies:** Codegen script context (`enum_data`).
- **Integration role:** Single source of truth for supported-feature switch generation.
- **Risks:** Template-level assumptions can silently affect all feature validation semantics.
- **Study notes:** Review alongside `scripts/export-enums.py` when adding new feature classes.

### `sources/input/libxkbcommon/src/keymap-compare.c`
- **Purpose:** Internal keymap structural comparator for testing/equivalence checks by selected property sets.
- **Important symbols/config:** `xkb_keymap_compare()`, property-specific comparators (`mods/types/leds/keycodes/symbols`), `action_equal()` reuse.
- **Dependencies:** `keymap.h`, `keymap-compare.h`, `utils.h`, message logging.
- **Integration role:** Test/support utility to compare compiled keymaps from different sources.
- **Risks:** Contains likely defects in shown code: `key2` incorrectly bound to `keymap1->keys[k]` in two loops, and keycode-range log messages appear mismatched (`min/max/num_keys_low` confusion). Comparison requires same item ordering by design.
- **Study notes:** Prioritize targeted tests that compare distinct keymaps to confirm/fix these anomalies.

### `sources/input/libxkbcommon/src/keymap-compare.h`
- **Purpose:** Declares comparison property bitmask and compare entrypoint.
- **Important symbols/config:** `enum xkb_keymap_compare_property`, `XKB_KEYMAP_CMP_ALL`, `XKB_KEYMAP_CMP_POSSIBLY_DROPPED`.
- **Dependencies:** `xkbcommon.h`, `utils.h`.
- **Integration role:** Public-internal contract used by tests/validation helpers.
- **Risks:** TODO markers indicate incomplete property coverage (compat/interprets).
- **Study notes:** If format conversion can drop components, `XKB_KEYMAP_CMP_POSSIBLY_DROPPED` is key for realistic comparisons.

### `sources/input/libxkbcommon/src/keymap-formats.c`
- **Purpose:** Maintains supported keymap format list, parsing, and stable human-readable labels.
- **Important symbols/config:** `keymap_formats[]` (sorted), label aliases (`xkb_v1`, `v1`, `xkb_v2`, `v2`), `xkb_keymap_parse_format()`.
- **Dependencies:** `keymap-formats.h`, `utils.h`, `utils-numbers.h`.
- **Integration role:** CLI/library glue for user-supplied format strings and capability checks.
- **Risks:** Correctness depends on arrays staying sorted; comments warn explicitly.
- **Study notes:** Numeric parsing accepts hex-like input via `parse_hex_to_uint32_t`; verify UX expectations for decimal/hex forms.

### `sources/input/libxkbcommon/src/keymap-formats.h`
- **Purpose:** Declarations/defaults for keymap format handling.
- **Important symbols/config:** `DEFAULT_INPUT_KEYMAP_FORMAT` (v2), `DEFAULT_OUTPUT_KEYMAP_FORMAT` (`USE_ORIGINAL`), parse/query APIs.
- **Dependencies:** `xkbcommon.h`.
- **Integration role:** Shared interface for compilers/CLI and serialization paths.
- **Risks:** Output default defers to source format; mixed-format workflows must be explicit when normalization is desired.
- **Study notes:** Ensure callers that need deterministic output pass explicit format, not default.

### `sources/input/libxkbcommon/src/keymap-priv.c`
- **Purpose:** Low-level keymap internals: initialization of built-in mods, action/level equality helpers, group wrapping semantics, action retrieval.
- **Important symbols/config:** `update_builtin_keymap_fields()`, `XkbWrapGroupIntoRange()`, `action_equal()`, `xkb_keymap_key_get_actions_by_level()`.
- **Dependencies:** `keymap.h`, `features/enums.h`, `messages-codes.h`, public headers.
- **Integration role:** Provides correctness-critical primitives used by compile, compare, and state evaluation logic.
- **Risks:** Action-type switch guarded by `static_assert`; new action enums must update this function. Group wrap policy behavior is subtle for negative/out-of-range indices.
- **Study notes:** The explicit modulus/remainder handling for negative groups is a key semantics hotspot.

### `sources/input/libxkbcommon/src/keymap.c`
- **Purpose:** Main keymap object API/implementation: constructors, serialization, getters, iteration, and destruction.
- **Important symbols/config:** `xkb_keymap_new_from_*`, `xkb_keymap_get_as_string2`, key/mod/layout/LED lookup APIs, iterator flags handling.
- **Dependencies:** `keymap.h`, `atom.h`, `features/enums.h`, `text.h`, `messages-codes.h`.
- **Integration role:** Core bridge between parsed/compiled keymap internals and exported API behavior.
- **Risks:** Format ops table maps `TEXT_V2` to `text_v1_keymap_format_ops` in this snapshot; likely intentional compatibility layer, but divergence risk if V2 semantics grow. Memory ownership in unref path is complex and must stay aligned with allocation paths.
- **Study notes:** Inspect format-ops implementation to confirm true v2 handling path and future extensibility.

### `sources/input/libxkbcommon/src/keymap.h`
- **Purpose:** Primary internal keymap model: types, constants, helper inlines/macros, and private function declarations.
- **Important symbols/config:** huge set of structs/enums (`xkb_keymap`, `xkb_key`, `xkb_key_type`, actions, controls), limits (`XKB_MAX_GROUPS`, `XKB_KEYCODE_MAX_CONTIGUOUS`, `XKB_LEVEL_MAX_IMPL`), access helpers (`XkbKey`, `XkbKeyByName`, `entry_is_active`).
- **Dependencies:** `context.h`, `atom.h`, `darray.h`, `rmlvo.h`, public `xkbcommon.h`.
- **Integration role:** Canonical internal data schema used across parser, state machine, serialization, and comparisons.
- **Risks:** Dense bitfields/unions and dual-use fields (compile-time vs runtime) increase maintenance risk. Assumptions on contiguous/sparse key storage and bounds are easy to break with future features.
- **Study notes:** Start from `struct xkb_keymap` comments; they document critical invariants better than most call sites.

### `sources/input/libxkbcommon/src/keysym-case-mappings.c`
- **Purpose:** Generated compressed tables for keysym case conversion and case-class predicates (Unicode 17.0 + legacy keysyms).
- **Important symbols/config:** `CaseMappings`, layered lookup (`data`, `offsets1`, `offsets2`), APIs `xkb_keysym_to_lower/upper`, `xkb_keysym_is_lower`, `xkb_keysym_is_upper_or_title`.
- **Dependencies:** `keysym.h`, `utils.h`, public `xkbcommon.h`.
- **Integration role:** Fast runtime case operations without large uncompressed tables.
- **Risks:** Generated-data integrity is critical; any mismatch between compression metadata and lookup formulas causes silent wrong mappings.
- **Study notes:** Regeneration pipeline (`update-keysyms-case-mappings.py`) is the real source of truth; avoid manual edits.

### `sources/input/libxkbcommon/src/keysym-utf.c`
- **Purpose:** Keysym ↔ Unicode conversion layer, including legacy X11 mapping table and UTF-8 helper.
- **Important symbols/config:** `keysymtab[]` (sorted), `bin_search()`, `xkb_keysym_to_utf32()`, `xkb_utf32_to_keysym()`, `xkb_keysym_to_utf8()`, direct-encoded Unicode keysyms, surrogate exclusion.
- **Dependencies:** `utf8.h`, `keysym.h`, `utils.h`, public headers.
- **Integration role:** Text input/output interoperability boundary for keysyms.
- **Risks:** Correctness depends on sorted `keysymtab`. Deprecated entries are avoided in reverse mapping only. Table is large and mixed legacy/modern behavior can surprise consumers.
- **Study notes:** Special-case handling for keypad/control/EVDEV keysyms is worth testing separately from generic table lookups.

