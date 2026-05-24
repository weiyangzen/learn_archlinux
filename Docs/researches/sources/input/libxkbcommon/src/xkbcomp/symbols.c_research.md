# Research: sources/input/libxkbcommon/src/xkbcomp/symbols.c

Source group: `group-022746-b647f5ae9dc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/src/xkbcomp/parser.y`

- **Purpose**: Bison grammar for XKB source files; builds AST nodes (`XkbFile`, `VarDef`, `SymbolsDef`, etc.) and supports parsing multiple maps in one file with early-return semantics.
- **Important symbols/config**: `struct parser_param`, `%define api.pure`, `%define parse.error detailed`, `%union` AST payloads, `%destructor` cleanup rules, `resolve_keysym()`, `parse()`/`parse_next()`.
- **Dependencies**: scanner interface (`scanner-utils.h`), AST builders (`xkbcomp/ast-build.h`), keysym utilities (`keysym.h`), parser-private interfaces (`parser-priv.h`).
- **Integration role**: Central syntax front-end feeding later compilation passes (`symbols.c`, `types.c`, etc.) through normalized AST; `parse()` selects map by name/default/first.
- **Risks**: complex ambiguity handling (`MultiKeySymOrActionList`), many manual memory/error paths (`YYABORT`, `YYERROR`), geometry statements mostly parsed-but-discarded (`$$ = NULL`) so unsupported content is tolerated but not compiled.
- **Study notes**: Track merge semantics (`augment/override/replace`) and numeric keysym handling edge cases (`1` vs `01`/`0x1`); understand why parser intentionally accepts garbage after first-needed map.

## `sources/input/libxkbcommon/src/xkbcomp/rules.c`

- **Purpose**: Implements rules-file lexer + state-machine matcher mapping RMLVO (rules/model/layout/variant/options) to KcCGST component strings.
- **Important symbols/config**: `enum rules_token`, `struct matcher`, `struct mapping`, `struct rule`, wildcard modes (`<none>/<some>/<any>` and legacy `*`), include depth cap `MAX_INCLUDE_DEPTH=5`, partial rules extension (`.pre`/`.post`).
- **Dependencies**: scanner utilities, path/include resolution (`FindFileInXkbPath`, `expand_path`), dynamic arrays (`darray`), numeric parsing helpers, logging/error codes, `rmlvo.h`.
- **Integration role**: Entry points `xkb_components_from_rmlvo_builder()` and `xkb_components_from_rules_names()` produce resolved component names consumed by keymap compilation pipeline.
- **Risks**: state machine is brittle to malformed token sequences; include expansion/path handling has many edge branches; layout-range buffering/merge ordering is subtle and easy to regress.
- **Study notes**: Focus on `matcher_rule_apply_if_matches()` and pending KcCGST buffer logic; review `%` expansion + `:all` qualifier behavior and how “matched” flags drive ignored-RMLVO diagnostics.

## `sources/input/libxkbcommon/src/xkbcomp/rules.h`

- **Purpose**: Public-private interface for rules resolution APIs and shared rules constants.
- **Important symbols/config**: `xkb_components_from_rmlvo_builder()`, `xkb_components_from_rules_names()`, `MAX_LAYOUT_INDEX_STR_LENGTH`, `OPTIONS_GROUP_SPECIFIER_PREFIX ('!')`.
- **Dependencies**: `xkbcomp-priv.h`, `rmlvo.h`, `config.h`.
- **Integration role**: Contract layer between rules matcher implementation and callers in keymap assembly flow.
- **Risks**: compile-time assumptions on `xkb_layout_index_t` width via `static_assert`; mismatch would break formatting/parsing logic in `rules.c`.
- **Study notes**: Keep this header aligned with `rules.c` parsing/formatting expectations for layout indices.

## `sources/input/libxkbcommon/src/xkbcomp/scanner.c`

- **Purpose**: Lexer for XKB grammar (tokens consumed by `parser.y`) plus parse entry wrappers for strings/files/iterative map parsing.
- **Important symbols/config**: `_xkbcommon_lex()`, `number()`, `DECIMAL_SEPARATOR='.'`, string escape handling (including Unicode `\u`), comments/whitespace handling, encoding precheck in `XkbParseStringInit()`.
- **Dependencies**: scanner-utils, parser token definitions (`parser-priv.h`), keyword table (`keyword_to_token`), file mapping utilities.
- **Integration role**: Token source for Bison parser and API-level parsing bridge (`XkbParseString`, `XkbParseFile`, `XkbParseStringNext`).
- **Risks**: float token stores syntax-only (value intentionally discarded), malformed escape handling can be nuanced, locale-independent numeric behavior is intentional and non-obvious.
- **Study notes**: Pay attention to distinction between `DECIMAL_DIGIT` vs `INTEGER` and how that affects keysym semantics downstream in grammar actions.

## `sources/input/libxkbcommon/src/xkbcomp/symbols.c`

- **Purpose**: Compiles symbols AST sections into `xkb_keymap` key groups/levels/actions/modmaps/overlays, including include-merge behavior.
- **Important symbols/config**: `SymbolsInfo`, `KeyInfo`, `GroupInfo`, `MergeKeys()`, `AddSymbolsToKey()`, `AddActionsToKey()`, overlay helpers (`overlays_get/insert`, `merge_overlays`), `CompileSymbols()`.
- **Dependencies**: actions parser/resolver, expr resolvers, include processing, keysym/type/mod utilities, vmod merging, keymap structures.
- **Integration role**: Main producer of per-key symbol/action data and modifier-map effects in final keymap.
- **Risks**: very high complexity in merge/conflict rules, sparse overlay storage transitions (inline vs heap), many strict/non-strict parser policy branches; easy to introduce memory/logic regressions.
- **Study notes**: Trace one key through default key fields -> symbol body -> merge -> keymap copy; verify explicit-group behavior and interaction with RMLVO-generated includes.

## `sources/input/libxkbcommon/src/xkbcomp/types.c`

- **Purpose**: Compiles key type definitions (modifiers, map[], preserve[], level names) and merges includes into final `keymap->types`.
- **Important symbols/config**: `KeyTypeInfo`, `SetModifiers/SetMapEntry/SetPreserve/SetLevelName`, `AddKeyType`, canonical type preservation hack (`ONE_LEVEL`, `TWO_LEVEL`, `ALPHABETIC`, `KEYPAD`), `CompileKeyTypes()`.
- **Dependencies**: expr/modmask resolution, include pipeline, vmod set operations, keymap type structures.
- **Integration role**: Provides key type table used later by symbols assignment and runtime key interpretation.
- **Risks**: merge semantics can silently prefer earlier/later definitions depending on mode; preserve-before-map behavior is intentional but surprising; compatibility hack for Xorg fallback bugs is policy-sensitive.
- **Study notes**: Read `CopyKeyTypesToKeymap()` commentary; canonical-type retention is crucial interop behavior, not just optimization detail.

## `sources/input/libxkbcommon/src/xkbcomp/vmod.c`

- **Purpose**: Virtual modifier set lifecycle: initialize/reset, merge across includes, and apply `virtual_modifiers` declarations.
- **Important symbols/config**: `InitVMods()`, `MergeModSets()`, `HandleVModDef()`, `explicit_vmods` bitmask, `MOD_VIRT` vs real modifiers.
- **Dependencies**: keymap mod structures, modifier expression resolution, AST `VModDef`, logging/text helpers.
- **Integration role**: Shared utility used by symbols/types compilation to keep virtual modifier namespace and mappings coherent.
- **Risks**: mapping conflict resolution depends on merge mode; assumptions about modifier ordering/identity (`assert`s) mean upstream inconsistency can become hard failure in debug builds.
- **Study notes**: Distinguish implicit vmod declaration (name only) from explicit mapping (`= ModX`); explicit mapping tracking drives merge outcomes.

## `sources/input/libxkbcommon/src/xkbcomp/vmod.h`

- **Purpose**: Header declaring vmod management API for compilation units.
- **Important symbols/config**: prototypes for `InitVMods`, `MergeModSets`, `HandleVModDef`.
- **Dependencies**: `ast.h`, `keymap.h`, core XKB types.
- **Integration role**: Thin contract layer imported by types/symbols and possibly other xkbcomp stages.
- **Risks**: minimal by itself; API/ABI drift risk if declarations diverge from implementation.
- **Study notes**: Serves as shared boundary for virtual-modifier behavior; changes here ripple into multiple compile phases.

