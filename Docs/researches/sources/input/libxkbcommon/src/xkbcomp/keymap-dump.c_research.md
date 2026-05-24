# Research: sources/input/libxkbcommon/src/xkbcomp/keymap-dump.c

Source group: `group-022744-5c3e63b7e2e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/action.c`
- **Purpose:** Parses action declarations/defaults from AST (`SetMods(...)`, `group=...`, etc.) into `union xkb_action`, with validation, format gating, and strictness-aware error policy.
- **Important symbols/config:** `InitActionsInfo`, `HandleActionDef`, `SetDefaultActionField`; `fieldStrings`/`stringToField`; handler dispatch table `handleAction[_ACTION_TYPE_NUM_ENTRIES]`; strict flags like `PARSER_NO_*`; format feature gates (`mods_unlock_on_press`, `group_lock_on_release`, etc.).
- **Dependencies:** `expr.c` resolvers (`ExprResolveBoolean/Integer/Group/Mask/...`), keymap metadata (`xkb_keymap_info.features`, `redirect_key_auto`), logging/message codes, `darray` for deferred/pending computations.
- **Integration role:** Core bridge between parser AST and runtime keymap action structures; used by compat/symbol interpretation parsing and default action inheritance.
- **Risks:** Complex per-action field legality matrix; version-conditional fields silently ignored in permissive mode; pending-computation ownership (`*value_ptr = NULL`) is easy to mishandle; many recoverable vs fatal branches can hide malformed maps.
- **Study notes:** Track “absolute vs relative” encoding flags (`ACTION_ABSOLUTE_SWITCH`, sign operators) and how unknown/legacy/private actions are degraded for compatibility.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/action.h`
- **Purpose:** Public internal interface for action parsing/default management.
- **Important symbols/config:** `ActionsInfo` default-action table; APIs `InitActionsInfo`, `HandleActionDef`, `SetDefaultActionField`.
- **Dependencies:** `ast.h` expression nodes, keymap/mod set types, parser/private enums.
- **Integration role:** Shared contract used by compat/symbol parsing and dumping logic to keep defaults/action semantics aligned.
- **Risks:** No “defined” bitmap in `ActionsInfo`, so merge conflict detection relies on full struct comparison downstream.
- **Study notes:** Small header, but central coupling point between parse-time defaults and runtime action encoding.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/ast-build.c`
- **Purpose:** Constructs/frees AST nodes and keymap file wrappers; includes helpers for keysym-from-string conversion and include-string parsing into linked include statements.
- **Important symbols/config:** `ExprCreate*` family, `IncludeCreate`, `XkbFileCreate`, `XkbFileFromComponents`, `FreeStmt`, `FreeXkbFile`, `stmt_type_to_string`, `xkb_file_type_to_string`.
- **Dependencies:** scanner/include parsing (`ParseIncludeMap`), UTF-8 decoder + keysym conversion, `darray` for keysym lists.
- **Integration role:** Parser output factory + lifetime manager for all subsequent compile stages.
- **Risks:** Manual recursive free logic must stay synchronized with `_STMT_NUM_VALUES`; include parsing tolerates some odd input (e.g., empty RMLVO groups) by design; allocation-failure cleanup paths are numerous.
- **Study notes:** Good file for understanding AST shape/lifetime and include-chaining semantics before reading per-section compilers.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/ast-build.h`
- **Purpose:** Declarations for AST constructors, include/file creation, and statement freeing.
- **Important symbols/config:** Full constructor surface (`ExprCreate*`, `KeycodeCreate`, `InterpCreate`, etc.), plus `FreeStmt`.
- **Dependencies:** `ast.h`, scanner utils/types.
- **Integration role:** Parser-side API boundary; consumers rely on these constructors to produce normalized node types.
- **Risks:** API breadth increases chance of constructor mismatch if enum/node layouts evolve.
- **Study notes:** Map each constructor to its union/struct in `ast.h` when tracing parse productions.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/ast.h`
- **Purpose:** Canonical AST/type definitions for xkbcomp pipeline (file types, statement types, expressions, declarations, map flags).
- **Important symbols/config:** `enum stmt_type`, `enum xkb_file_type`, `enum merge_mode`; node structs (`Expr*`, `VarDef`, `InterpDef`, `XkbFile`, etc.); `_STMT_NUM_VALUES` and static assertions.
- **Dependencies:** core xkb types, atoms, dynamic arrays.
- **Integration role:** Shared schema across scanner/parser, semantic resolvers, section compilers, and serializers.
- **Risks:** Enum growth must be reflected in switch statements/free logic/string tables across files; union-based typing depends on strict `common.type` discipline.
- **Study notes:** Foundational reference for reading all other files in this group.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/compat.c`
- **Purpose:** Compiles `xkb_compatibility` sections: symbol interpretations, LED maps, vmods, includes, defaults, and merges into `xkb_keymap`.
- **Important symbols/config:** `CompatInfo`, `SymInterpInfo`, `LedInfo`; merge helpers (`MergeInterp`, `MergeLedMap`, included-map merge); field setters (`SetInterpField`, `SetLedMapField`); `CompileCompatMap`.
- **Dependencies:** action parsing (`HandleActionDef`, `SetDefaultActionField`), expression resolvers, include loader, vmod subsystem, pending computation array in `keymap_info`.
- **Integration role:** Produces behavior-layer metadata (interpret actions/repeat/vmods and LED state mappings) consumed at runtime.
- **Risks:** Merge semantics (`MERGE_AUGMENT/REPLACE/...`) are subtle; multi-action handling + dynamic allocation in interprets can leak/corrupt if ownership assumptions change; unsupported fields are often ignored with logging only.
- **Study notes:** Key place to understand how interpret defaults and explicit definitions compose across include depth.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/expr.c`
- **Purpose:** Type-aware expression evaluator for AST nodes (boolean/int/mask/mod/group/string/enum/etc.) with diagnostics and partial deferred-resolution support.
- **Important symbols/config:** `ExprResolveLhs`, `ExprResolveBoolean/Integer/Mask/...`, `ExprResolveGroup`, `ExprResolveGroupMask`; lookup helpers (`SimpleLookup`, `NamedIntegerPatternLookup`, `LookupModMask`).
- **Dependencies:** AST enums/types, keymap feature limits, modifier set lookup, checked arithmetic helpers (`ckd_*`), parse utilities.
- **Integration role:** Shared semantic engine used by all section compilers and action handlers.
- **Risks:** Different resolver error semantics (bool return vs parser-error enum) can cause inconsistent caller behavior; pending-resolution contract requires caller care; mask/int operator rules differ and are easy to misuse.
- **Study notes:** Central for debugging “wrong field type/identifier/operation” parser logs.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/expr.h`
- **Purpose:** Declares expression resolver API used throughout xkbcomp compilation.
- **Important symbols/config:** Resolver signatures for lhs/mod/group/mask/string/enum/button/level.
- **Dependencies:** AST/keymap/text/private parser types.
- **Integration role:** Thin interface boundary around expression semantics.
- **Risks:** Mixed return-type design (`bool` vs `enum xkb_parser_error`) requires callers to be explicit about strictness/error propagation.
- **Study notes:** Use as quick index before diving into resolver implementation details.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/include.c`
- **Purpose:** Parses include fragments, expands `%` tokens in paths, searches include dirs, loads/validates included files/maps, and enforces include-depth guardrails.
- **Important symbols/config:** `ParseIncludeMap`, `expand_path`/`expand_percent`, `FindFileInXkbPath`, `ProcessIncludeFile`, `ExceedsIncludeMaxDepth`; merge separators `+ | ^`.
- **Dependencies:** scanner utilities, context include-path APIs, file parser (`XkbParseFile`), path helpers.
- **Integration role:** Shared include-resolution backend for keycodes/compat/etc. compilers.
- **Risks:** `%` expansion edge cases (relative post-expansion paths intentionally fail lookup), parent-file-name TODOs reduce diagnostic fidelity, subtle exact-vs-weak map match behavior may surprise users.
- **Study notes:** Understand explicit-default-map vs fallback-first-map selection; this directly affects include reproducibility.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/include.h`
- **Purpose:** Include subsystem interface and constants.
- **Important symbols/config:** `INCLUDE_MAX_DEPTH`, merge-prefix macros (`+|^`), `MERGE_MODE_PREFIXES`, function prototypes.
- **Dependencies:** AST + utility types.
- **Integration role:** Central constants used by parser and compilers for include behavior.
- **Risks:** Small but high-impact constants/macros; changing prefix set or depth limit affects all include processing.
- **Study notes:** Good reference for merge operator meaning and recursion threshold.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/keycodes.c`
- **Purpose:** Compiles `xkb_keycodes`: keycode↔name store, aliases, LED names, includes/merges, then copies normalized tables into keymap.
- **Important symbols/config:** `KeycodeStore` (low contiguous + high sorted + name LUT), `KeyNamesInfo`; conflict handlers (`AddKeyName`, `HandleAliasDef`, merge helpers); `CompileKeycodes`; `redirect_key_auto` derivation.
- **Dependencies:** include loader, expression lhs/int/string resolvers, darray utilities, keymap structures.
- **Integration role:** Builds foundational key identity data consumed by compat/actions/symbols and serializer.
- **Risks:** Namespace conflicts between real keys and aliases are intentionally resolved (behavior differs from xorg xkbcomp); high-keycode sorted index maintenance is delicate; many conflict paths are verbosity-dependent warnings.
- **Study notes:** The split low/high storage is an important performance/space design and affects lookup/update invariants.

### FILE: `sources/input/libxkbcommon/src/xkbcomp/keymap-dump.c`
- **Purpose:** Serializes internal `xkb_keymap` back to text keymap formats (v1/v2), including compatibility downgrades/fallbacks.
- **Important symbols/config:** buffered writer utilities; section writers (`write_keycodes/types/compat/symbols`); `write_action` and defaults emitters; long-key renaming for X11/v1 (`rename_long_keys`); format-feature checks.
- **Dependencies:** keymap/action/text helpers, format capability checks (groups, overlays, multi-actions), modifier/keysym/LED text formatters.
- **Integration role:** Output boundary for debugging, round-tripping, and interoperability with older parsers/consumers.
- **Risks:** Numerous compatibility degradations (e.g., multiple actions -> `VoidAction`/fallback) can lose semantics; v1 naming constraints trigger substitutions; correctness depends on synchronized action/type feature support checks.
- **Study notes:** Best file to study practical on-wire representation decisions and backward-compat policy.

