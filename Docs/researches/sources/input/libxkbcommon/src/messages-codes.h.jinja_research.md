# Research: sources/input/libxkbcommon/src/messages-codes.h.jinja

Source group: `group-022739-9aa97124c983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/src/keysym.c`
- **Purpose:** Core keysym resolution/formatting/parsing logic (name↔keysym, UTF-8/UTF-32 conversions, deprecation checks, iterator over assigned keysyms).
- **Important symbols/config:** `find_keysym_index()` binary-searches `keysym_to_name`; `xkb_keysym_get_name()`, `xkb_keysym_from_name()`, `xkb_utf8_to_keysym()`; `xkb_keysym_iterator_*`; deprecation path via `deprecated_keysyms` and `explicit_deprecated_aliases`.
- **Dependencies:** Generated tables from `keysym-names.h`; constants from `keysym.h`; utilities (`parse_hex_to_uint32_t`, `istrcmp`, `utf8_next_code_point`, `xkb_utf32_to_keysym`).
- **Integration role:** Canonical keysym utility layer used by parser, compose handling, diagnostics, and text conversion routines.
- **Risks:** Behavior intentionally non-normalizing in numeric/unicode paths; case-insensitive duplicate-name resolution relies on sorted table invariants; some APIs assume caller already resolved valid `(keysym,name)` pair.
- **Study notes:** Verify table generation/sort guarantees (`keysym_name_perfect_hash`, `name_to_keysym` ordering) before modifying search/deprecation behavior.

## FILE: `sources/input/libxkbcommon/src/keysym.h`
- **Purpose:** Private keysym constants and internal API declarations.
- **Important symbols/config:** Range constants (`XKB_KEYSYM_*`), Unicode offset/min/max, max name sizes, iterator/deprecation helpers, `check_deprecated_keysyms` logging macro.
- **Dependencies:** Generated content; used by `keysym.c`, state/text layers.
- **Integration role:** Central contract for keysym-domain bounds, iterator behavior, and deprecation warning gating.
- **Risks:** Generated values must stay synchronized with data tables; macro logging path depends on context verbosity and message codes.
- **Study notes:** Treat as generated artifact; edit template/script, not this header.

## FILE: `sources/input/libxkbcommon/src/keysym.h.jinja`
- **Purpose:** Template for generating `keysym.h`.
- **Important symbols/config:** Jinja placeholders for min/max/count/name limits and canonical-name constants.
- **Dependencies:** Filled by `update-keysyms-derived-headers.py`.
- **Integration role:** Ensures compile-time keysym limits match generated name tables.
- **Risks:** Template/schema drift can silently desync constants from runtime tables.
- **Study notes:** Regeneration path is part of correctness, not just build convenience.

## FILE: `sources/input/libxkbcommon/src/messages-codes.h`
- **Purpose:** Generated registry of log verbosity levels and numeric message codes.
- **Important symbols/config:** `enum xkb_message_code`; `PREPEND_MESSAGE_ID` macro family for compile-time format selection when ID is 0 vs non-0.
- **Dependencies:** Consumed by logging macros across parser/state/registry paths.
- **Integration role:** Stable error/warning taxonomy and machine-readable IDs.
- **Risks:** Code renumbering or reuse can break downstream tooling that relies on IDs.
- **Study notes:** `CHECK_ID` macro trick avoids runtime branch on message ID.

## FILE: `sources/input/libxkbcommon/src/messages-codes.h.jinja`
- **Purpose:** Template for generating `messages-codes.h`.
- **Important symbols/config:** Iterates `entries` to emit comments and enum constants; preserves min/max sentinel codes.
- **Dependencies:** `update-message-registry.py` pipeline.
- **Integration role:** Single source for message-code emission format.
- **Risks:** Template changes affect all logged message IDs and formatting semantics.
- **Study notes:** Keep macro block stable; most churn should be in input registry entries.

## FILE: `sources/input/libxkbcommon/src/registry.c`
- **Purpose:** Implements xkb registry context and XML ruleset parsing into models/layouts/options metadata (`xkbregistry` API).
- **Important symbols/config:** Refcounted object graph (`rxkb_object`); include-path management; parsing state machine (`CONTEXT_NEW/PARSED/FAILED`); XML validation against embedded DTD; environment-driven include paths and log level.
- **Dependencies:** `libxml2`, `darray`, intrusive `list`, `messages-codes.h`, environment/config macros (`DFLT_*` paths).
- **Integration role:** Discovers and exposes available models/layouts/options from rules XML, including standard/exotic popularity and extensions directories.
- **Risks:** Global libxml error handler fallback path (`!HAVE_XML_CTXT_PARSE_DTD`) is process-global; path/env handling can be platform-sensitive; many parse failures are non-fatal by design.
- **Study notes:** Duplicate suppression is name-based; variant inheritance of language/country from parent layout is intentional and subtle.

## FILE: `sources/input/libxkbcommon/src/rmlvo.c`
- **Purpose:** Builder API for constructing/serializing RMLVO (rules/model/layout/variant/options) selections.
- **Important symbols/config:** `xkb_rmlvo_builder_*`; layout append with per-layout options (`layout` index tags); serialization to `xkb_rule_names` using packed caller buffer.
- **Dependencies:** `darray`, `xkb_context` logging, constants like `XKB_MAX_GROUPS`, `OPTIONS_GROUP_SPECIFIER_PREFIX`.
- **Integration role:** Programmatic front-end for generating rules-name tuples consumed by keymap compilation path.
- **Risks:** Partial append failure may leave builder partially mutated (no rollback); caller buffer sizing for `*_to_rules_names` is strict and manual.
- **Study notes:** Global option dedup only applies to non-layout-specific options.

## FILE: `sources/input/libxkbcommon/src/rmlvo.h`
- **Purpose:** Internal data structures for RMLVO builder.
- **Important symbols/config:** `enum RMLVO` bitflags; layout/option entry structs; builder struct fields and export for `xkb_rmlvo_builder_to_rules_names`.
- **Dependencies:** `xkbcommon.h`, `darray`.
- **Integration role:** Shared type contract for builder implementation/tests.
- **Risks:** Exposes mutable fields internally; invariants enforced by `.c`, not type system.
- **Study notes:** `layout` in option entry encodes layout-specific association (`XKB_LAYOUT_INVALID` for global options).

## FILE: `sources/input/libxkbcommon/src/scanner-utils.c`
- **Purpose:** Computes token line/column location efficiently for scanners.
- **Important symbols/config:** `scanner_token_location()` with incremental cache (`cached_pos`, `cached_loc`) and `memchr` newline scan.
- **Dependencies:** `scanner` struct from header.
- **Integration role:** Shared diagnostics backbone for parser/scanner error reporting.
- **Risks:** Assumes mostly forward token movement; backward movement resets cache path.
- **Study notes:** Column calculation differs depending on whether newline encountered since cache point.

## FILE: `sources/input/libxkbcommon/src/scanner-utils.h`
- **Purpose:** Scanner primitives, string-view helpers, numeric/unicode parsing helpers, and logging macros with source locations.
- **Important symbols/config:** `struct scanner`, `struct sval`; `scanner_*` cursor methods; `scanner_unicode_code_point`; encoding sanity check; `scanner_err/warn/vrb`.
- **Dependencies:** `context`, `messages-codes`, `utils-numbers`, `utf8`.
- **Integration role:** Common low-level lexer toolkit for multiple grammars (rules/keymap/compose paths).
- **Risks:** Fixed internal buffer (`buf[1024]`) can reject long expansions; unicode escape parser intentionally consumes/rolls back in nuanced ways; integer parsing excludes `INT64_MIN` magnitude case.
- **Study notes:** `scanner_check_supported_char_encoding()` enforces initial ASCII and catches UTF-16/32-like null-byte signatures early.

## FILE: `sources/input/libxkbcommon/src/state-priv.h`
- **Purpose:** Private state internals and ABI-compat scaffolding for versioned update structs.
- **Important symbols/config:** `state_components`, `xkb_event`; `_v1` mirror structs; `_Generic` size macros; static_assert ABI guards; `xkb_machine_get_state` declaration.
- **Dependencies:** Public `xkbcommon.h`, `keymap.h`.
- **Integration role:** Keeps internal/event representation aligned with public ABI-evolving structs.
- **Risks:** Any public struct layout change must update `_vN` mirrors and size checks consistently.
- **Study notes:** Current version is pinned to v1; macros enforce both backward and forward compatibility checks.

## FILE: `sources/input/libxkbcommon/src/state.c`
- **Purpose:** Main keyboard state engine for client/server modes plus newer `xkb_machine` event queue pipeline.
- **Important symbols/config:**  
  - State types/modes: `xkb_state`, `xkb_client_state`, `xkb_server_state`, `xkb_machine`.  
  - Action filter framework (`xkb_filter_*`) for set/latch/lock/group/control/redirect semantics.  
  - Derived-state computation (`xkb_state_update_derived`, LEDs, effective mods/groups).  
  - Synthetic/ABI-checked update APIs (`xkb_state_update_synthetic`, `check_state_update_abi`).  
  - Event batching (`xkb_events_*`) and machine overlays/remapping/shortcut tweaks.
- **Dependencies:** `keymap` internals, `keysym`, `messages-codes`, `state-priv`, `darray`, feature flags/config enums.
- **Integration role:** Core runtime behavior for key press/release translation, modifier/group lifecycle, control toggles, serialization/consumed-mod queries, and server-style event streams.
- **Risks:** High complexity and mutable filter state; several explicit TODO/FIXME markers (transactionality, redirect efficiency, tweak restoration fragility); behavior differs by mode and keymap format (v1/v2 extensions).
- **Study notes:** Start from mode guards and `xkb_filter_apply_all()` when tracing behavior; many APIs are intentionally mode-restricted and log `XKB_ERROR_UNEXPECTED_STATE_MODE` on misuse.

## FILE: `sources/input/libxkbcommon/src/text.c`
- **Purpose:** String↔enum/mask lookup tables and text-formatting helpers for keymap/state diagnostics.
- **Important symbols/config:** `LookupString/LookupValue`; static tables (`ctrlMaskNames`, `actionTypeNames`, etc.); formatters (`ModMaskText`, `ControlMaskText`, `KeysymText`, `KeyNameText`).
- **Dependencies:** `keymap`, `keysym`, atom/context buffer helpers.
- **Integration role:** Human-readable rendering for logs/parser messages and textual keymap handling.
- **Risks:** Table ordering/duplicates matter (`all` appears twice for v1/v2 handling); fixed temporary buffers may truncate long formatted strings.
- **Study notes:** Control-name offsets are keymap-format dependent via `format_control_names_offset()`.

## FILE: `sources/input/libxkbcommon/src/text.h`
- **Purpose:** Declarations for lookup tables and text helper APIs.
- **Important symbols/config:** `LookupEntry`, format constants (`CONTROL_NAMES_MIN_V1_INDEX/V2_INDEX`), exported table externs.
- **Dependencies:** `atom.h`, `keymap.h`, `xkbcommon.h`.
- **Integration role:** Shared interface for text conversion utilities across parser/compiler/runtime.
- **Risks:** Exposed table contracts require synchronized array content/ordering in `text.c`.
- **Study notes:** Inline format-offset helper centralizes v1 vs v2 naming interpretation.

## FILE: `sources/input/libxkbcommon/src/utf8-decoding.c`
- **Purpose:** Lightweight UTF-8 leading-length detection and next-code-point decoding.
- **Important symbols/config:** `utf8_sequence_length_by_leading_byte` lookup table; `utf8_next_code_point()` with continuation-byte checks and surrogate rejection.
- **Dependencies:** `utils.h` (`is_surrogate`), header constants.
- **Integration role:** Fast decode path used where only the next codepoint is required (e.g., keysym conversion from UTF-8).
- **Risks:** Does not validate overlong encodings explicitly; signed-`char` casts in bit operations rely on current usage patterns.
- **Study notes:** Returns `INVALID_UTF8_CODE_POINT` and `size_out=0` on failure.

## FILE: `sources/input/libxkbcommon/src/utf8-decoding.h`
- **Purpose:** Public-private interface for minimal UTF-8 decoding helpers.
- **Important symbols/config:** `is_utf8_start` macro, `INVALID_UTF8_CODE_POINT`, decode function prototypes.
- **Dependencies:** stdint/stddef.
- **Integration role:** Shared contract for minimal incremental UTF-8 parsing.
- **Risks:** Macro assumes byte-like input semantics.
- **Study notes:** Complements, not replaces, full-string validator in `utf8.c`.

## FILE: `sources/input/libxkbcommon/src/utf8.c`
- **Purpose:** UTF-32→UTF-8 encoding and strict UTF-8 validation.
- **Important symbols/config:** `utf32_to_utf8()` conformant encoding (rejects surrogates/out-of-range); `is_valid_utf8()` implements Unicode table-driven validity checks.
- **Dependencies:** `utils.h` (`is_surrogate`), `utf8.h`.
- **Integration role:** Used by scanner and state string output paths to guarantee valid UTF-8.
- **Risks:** Validation logic is branch-heavy and correctness-critical; any change risks subtle acceptance/rejection regressions.
- **Study notes:** Encoder returns byte-count including terminating NUL.

## FILE: `sources/input/libxkbcommon/src/utf8.h`
- **Purpose:** Declarations for UTF-8 encode/validate helpers.
- **Important symbols/config:** `utf32_to_utf8`, `is_valid_utf8`.
- **Dependencies:** `utils.h` and standard types.
- **Integration role:** Shared low-level unicode utility interface.
- **Risks:** API contract depends on caller-provided buffer sizing discipline.
- **Study notes:** Encoding API uses NUL-terminated output semantics.

## FILE: `sources/input/libxkbcommon/src/util-list.c`
- **Purpose:** Intrusive doubly-linked-list primitives used throughout internals.
- **Important symbols/config:** `list_init/insert/append/remove/empty/is_last` with assert-based invariant checks.
- **Dependencies:** `util-list.h`.
- **Integration role:** Fundamental container utility for object lists (notably in `registry.c`).
- **Risks:** Misuse (double insert, missing init) is guarded only in assert builds.
- **Study notes:** Nodes are nulled on removal, helping catch reuse bugs early in debug mode.

