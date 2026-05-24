# Research: sources/input/libxkbcommon/src/xkbcomp/xkbcomp-priv.h

Source group: `group-022747-bbe6c4befcbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/src/xkbcomp/xkbcomp-priv.h`

**Purpose**
- Internal `xkbcomp` private header that defines parser/compile-time contracts shared across parsing, AST handling, and keymap compilation stages.
- Centralizes strictness policy flags, compilation context state (`xkb_keymap_info`), parse/compile function prototypes, and common diagnostic helpers.

**Important Symbols / Configuration**
- `enum xkb_parser_error`: tri-state parser outcome (`SUCCESS`, `RECOVERABLE`, `FATAL`).
- `enum xkb_parser_strict_flags`: bitmask policy for parser validation scope.
- Predefined strictness presets:
- `PARSER_V1_STRICT_FLAGS`
- `PARSER_V1_LAX_FLAGS` (allows field value mismatches)
- `PARSER_V2_STRICT_FLAGS`
- `PARSER_V2_LAX_FLAGS` (fully lax)
- `struct pending_computation` + `pending_computation_array`: deferred expression evaluation tracking (`ExprDef *`, computed flag, cached `uint32_t` value).
- `struct xkb_keymap_info`: augmented compile context wrapping `struct xkb_keymap` plus:
- active strictness flags
- feature caps/toggles (`max_groups`, `max_overlays`, control LUT offset, action semantics, overlay overlap policy)
- non-static lookup tables for group names/masks
- pointer to deferred computations
- Parse/build/compile API prototypes:
- `XkbParseFile`, `XkbParseString*`, `XkbFileFromComponents`, `CompileKeycodes/Types/CompatMap/Symbols/Keymap`.
- Inline error helpers (`ReportNotArray`, `ReportShouldBeArray`, `ReportBadType`, `ReportBadField`) standardize logging and return `false`.
- `safe_map_name()` prevents null map-name dereference in logs.

**Dependencies**
- Internal headers: `ast.h`, `darray.h`, `keymap.h`, `scanner-utils.h`, `text.h`.
- Public API/context: `xkbcommon/xkbcommon.h`, logging/message code machinery via included internals.
- C std types and project config via `config.h`.

**Integration Role**
- Acts as glue contract between lexer/parser output (`XkbFile`/AST) and per-section compilers that populate final `xkb_keymap`.
- Encodes feature/strictness behavior so format/version-specific policy can be applied consistently across compilation units.

**Risks**
- Strictness bitmask sprawl can cause policy drift or unintended compatibility differences between V1/V2 profiles.
- `pending_computations` is a raw pointer; lifecycle/ownership discipline is required across compile pipeline.
- Inline reporters log and continue (`false` return), so callers must consistently propagate failure to avoid partially-invalid state.

**Study Notes**
- Track where each strictness bit is consumed to understand effective validation matrix.
- Follow `xkb_keymap_info.features` writes to map format-specific behavior toggles.
- Inspect compile unit implementations (`Compile*`) to see deferred computation resolution timing and error escalation paths.

---

## FILE: `sources/input/libxkbcommon/src/xkbcomp/xkbcomp.c`

**Purpose**
- Implements text-v1 keymap construction entry points from multiple inputs: RMLVO builder, rule names, raw XKB string, and file stream.
- Bridges high-level naming inputs (RMLVO) to concrete component sets (KcCGST), parses/assembles an `XkbFile`, then compiles into `xkb_keymap`.

**Important Symbols / Configuration**
- `xkb_components_names_from_rules(...)`:
- sanitizes mutable RMLVO copy (`xkb_context_sanitize_rule_names`)
- optionally returns sanitized RMLVO and/or resolved components
- enforces “at least one output” behavior (`return !!rmlvo_out` when components omitted)
- `compile_keymap_file(...)`:
- hard gate on `FILE_TYPE_KEYMAP`
- wraps `CompileKeymap` with consistent failure logging
- `text_v1_keymap_new_from_rmlvo(...)` and `text_v1_keymap_new_from_names(...)`:
- resolve RMLVO -> KcCGST
- set `keymap->num_groups` from resolver output
- clamp groups to `format_max_groups(keymap->format)`
- compile generated parsed file and free component strings
- builder path has extra debug/error conversion via `xkb_rmlvo_builder_to_rules_names`
- `text_v1_keymap_new_from_string(...)` / `..._from_file(...)`:
- parse (`XkbParseString` / `XkbParseFile`) then compile
- `text_v1_keymap_format_ops` vtable binds these constructors plus serializer (`text_v1_keymap_get_as_string`).

**Dependencies**
- Internal modules: `xkbcomp-priv.h`, `keymap.h`, `rules.h`, `rmlvo.h`, `utils.h`, `darray.h`.
- External/public structs/APIs: `xkb_context`, `xkb_keymap`, `xkb_rule_names`.
- Compiler/parsing services provided by other `xkbcomp` units (`XkbParse*`, `XkbFileFromComponents`, `CompileKeymap`).

**Integration Role**
- This is the orchestration layer for text-v1 keymap format ops.
- Exposes canonical construction flows used by higher-level API callers, while keeping parse/compile internals behind function boundaries.
- Ensures cleanup (`free(...)`, `FreeXkbFile(...)`) after each build path.

**Risks**
- Multiple input paths duplicate similar logic (resolve/parse -> compile -> cleanup), increasing divergence risk for future fixes.
- Error reporting differs slightly by path (builder path reconstructs names for message quality), which can complicate diagnostics consistency.
- Group clamping silently truncates requested layouts beyond format limit; behavior is safe but may surprise callers without explicit warning.
- Correct ownership assumptions are critical: KcCGST strings must always be freed exactly once after `XkbFileFromComponents`.

**Study Notes**
- Compare builder vs names flow to verify any subtle semantic differences beyond logging.
- Trace `format_max_groups` and keymap format definitions to understand layout-cap behavior.
- Review callers of `text_v1_keymap_format_ops` to see where API-level constructors choose each path and how failures propagate.

