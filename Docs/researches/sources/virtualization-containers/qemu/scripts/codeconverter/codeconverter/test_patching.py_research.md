# Research: sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/test_patching.py

Source group: `group-036626-6c7229f763f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/__init__.py`
- **Purpose:** Package marker only; file is empty in this snapshot.
- **Important symbols/config:** None.
- **Dependencies:** Implicit Python package import behavior.
- **Integration role:** Enables `codeconverter` as an importable module namespace.
- **Risks:** None in-file; behavior depends entirely on sibling modules.
- **Study notes:** If package-level exports are desired, this is where `__all__`/re-exports would be added.

### `sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/patching.py`
- **Purpose:** Core patch engine and regex-match abstraction used by transformation rules.
- **Important symbols/config:** `Patch`, `FileMatch`, `RegexpScanner`, `FileInfo`, `FileList`, `apply_patches()`, `RequiredIdentifier`, `PatchingError`/`OverLappingPatchesError`.
- **Dependencies:** `re`, `pathlib`, `tempfile`, `subprocess`, `io.StringIO`, `.utils` (`line_col`, types). Heavily consumed by `qom_macros.py` and `qom_type_info.py`.
- **Integration role:** Provides the shared scanning/indexing model and multi-pass rewrite loop (`FileList.patch_content`) for all code-conversion rules.
- **Risks:** `patch_content()` loop has no convergence break; with `max_passes<=0` it can run indefinitely even when no patches are produced. `FileMatch.sub()` does global string replace and may over-replace if reused carelessly. Overlap handling is strict and raises.
- **Study notes:** The architecture is “match classes produce patches”; caching in `RegexpScanner` is critical for performance/consistency and must be reset after content changes.

### `sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/qom_macros.py`
- **Purpose:** Regex-driven migration rules for QEMU QOM macro/type declaration modernization and symbol ordering fixes.
- **Important symbols/config:** Match classes such as `TypeCheckMacro`, `InterfaceCheckMacro`, `Declare*` families, `MoveSymbols`, `TypeDeclarationFixup` subclasses, typedef handlers (`FullStructTypedefMatch`, `DuplicatedTypedefs`), and constants like `CHECKER_MACROS`, `EXPECTED_CHECKER_SUFFIXES`.
- **Dependencies:** `.regexps` pattern builders/constants, `.patching` base classes and patch APIs, `.utils` merge helpers, `re`, `itertools.chain`.
- **Integration role:** Encodes most semantic rewrite rules (old `OBJECT_*` checks to `DECLARE_*`, include insertion, typedef motion/splitting, conflict checks across files).
- **Risks:** Regex parsing is intentionally partial and can miss complex C constructs; many rules skip unless patterns are clean. Some rewrites rely on naming conventions (`TYPE_*`, suffixes), so atypical naming may block conversion or produce warnings. Cross-file conflict detection is heuristic.
- **Study notes:** `required_identifiers()`/`provided_identifiers()` contracts are central for symbol-motion logic; `force` mode allows patching despite unresolved issues.

### `sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/qom_type_info.py`
- **Purpose:** Transformation and analysis rules around `TypeInfo` variables and `OBJECT_DEFINE_*`/`TYPE_INFO` registration patterns.
- **Important symbols/config:** `TypeInfoVar`, `FieldInitializer`, `UseDeclareTypeExtended`, `UseTypeInfo`, `RemoveRedundantClassSize`, `TypeInfoStringName`, `RedundantTypeSizes`, `find_type_info()`, `find_type_definitions()`.
- **Dependencies:** `.regexps`, `.patching`, `.utils`, `.qom_macros`; uses shared type-checker discovery and typedef logic.
- **Integration role:** Bridges macro migration with `TypeInfo` metadata normalization, converts legacy registration call style, and introduces extended define forms where safe.
- **Risks:** Multiple rules are conservative and abort on ambiguity; several validation paths are commented out, so safety checks are incomplete. Extensive reliance on simplified regexes for C initializers/functions can miss edge cases.
- **Study notes:** Initializer parsing supports arrays and selected expression subsets only; many patches depend on being able to derive `uppercase`, instance/class types, and parent type constants.

### `sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/regexps.py`
- **Purpose:** Central regex DSL/helpers and reusable C/QOM-oriented regex constants.
- **Important symbols/config:** Builders `S`, `P`, `NAMED`, `OR`, `M`, `OPTIONAL_PARS`; core tokens like `RE_IDENTIFIER`, `RE_TYPE`, `RE_INCLUDE`, `RE_EXPRESSION`, `RE_ARRAY`, `RE_SIZEOF`, `RE_FILE_BEGIN`.
- **Dependencies:** Python `re`.
- **Integration role:** Foundation layer consumed by all matcher classes in macro/type modules and tests.
- **Risks:** Expression grammar is explicitly limited (“very small subset”); false negatives are expected for complex C code. Some patterns assume formatting/newline styles.
- **Study notes:** `RE_FILE_BEGIN` disables multiline anchoring for “start-of-file” use cases; useful for include-block and file-header rules.

### `sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/test_patching.py`
- **Purpose:** Unit tests for patch application ordering, insertion behavior, and containment logic.
- **Important symbols/config:** `BasicPattern`, `Function`, `Statement`, tests `test_pattern_patching()`, `test_container_match()`.
- **Dependencies:** `.patching` and `.regexps`, `NamedTemporaryFile`.
- **Integration role:** Verifies core mechanics used by all rewrite rules, especially patch composition and `contains()` behavior.
- **Risks:** Tests focus on happy-path/small samples; no explicit overlap-error or multi-pass termination tests.
- **Study notes:** Demonstrates that patch ordering is stable by position and generation order, and that `append()` can be combined with generated replacements.

### `sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/test_regexps.py`
- **Purpose:** Regression tests for regex coverage across QOM macros, TypeInfo blocks, structs, includes, and comments.
- **Important symbols/config:** Exercises `RE_CHECK_MACRO`, `RE_TYPEINFO_START`, `RE_STRUCT_TYPEDEF`, `RE_TI_FIELDS`, and class regexes like `TypeInfoVar`, `InitialIncludes`.
- **Dependencies:** `.regexps`, `.qom_macros`, `.qom_type_info`, Python `re`.
- **Integration role:** Guards parser assumptions that upstream rewrite logic depends on.
- **Risks:** Broad print-heavy assertions with crafted fixtures; may not catch real-world formatting variants outside tested shapes.
- **Study notes:** Good map of intended pattern envelope; useful starting point when extending regex support.

### `sources/virtualization-containers/qemu/scripts/codeconverter/codeconverter/utils.py`
- **Purpose:** Small utility layer for optional-value merging and source-position mapping.
- **Important symbols/config:** `opt_compare`, `merge`, `line_col`, `LineAndColumn`, `not_optional`, `__all__`.
- **Dependencies:** typing only.
- **Integration role:** Shared primitives used by matching, identifier merging, and diagnostics (`file:line:col` logging).
- **Risks:** `not_optional()` and `merge()` rely on assertions; behavior changes under optimized Python (`-O`) can weaken guardrails.
- **Study notes:** `line_col()` is character-position based and assumes string content already loaded; patch logs depend on this for precise diagnostics.

