# Research: sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/check_stable_mojom_compatibility_unittest.py

Source group: `group-025496-a866a58fc261`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/BUILD.gn`
- Purpose: Declares a `group("tests")` listing Python test/tool files as `data`.
- Important symbols/configuration: Only GN target is `tests`; no build actions here, just file collection.
- Dependencies: GN build graph consumes this group; file list mirrors tooling/test surface.
- Integration role: Lets Chromium/libcamera build/test infra package or reference mojom parser tests.
- Risks: List drift can silently exclude new tests or stale files remain referenced.
- Study notes: Compare with parent GN files to see who depends on `:tests`.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/README.md`
- Purpose: High-level intro to Mojom parser module and CLI tooling.
- Important symbols/configuration: States parser outputs are intended for bindings generators; docs marked incomplete (`TODO crbug.com/1060464`).
- Dependencies: References Mojo IPC system README.
- Integration role: Orientation doc for developers entering this directory.
- Risks: Documentation is intentionally sparse; implementation details must be read from code/tests.
- Study notes: Treat tests as the de facto spec until README is expanded.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/check_stable_mojom_compatibility.py`
- Purpose: Validates backward compatibility of changed `[Stable]` mojom types using pre/post file-content deltas.
- Important symbols/configuration: `ParseError`, `_ValidateDelta`, recursive `parseMojom`, hardcoded `generated_files_to_skip`, `RenamedFrom` handling, `module.BackwardCompatibilityChecker`, CLI `--src-root`, stdin JSON delta format.
- Dependencies: `mojom.parse.parser`, `mojom.generate.translate`, `mojom.generate.module`, filesystem reads for unchanged transitive imports.
- Integration role: Presubmit/CI guardrail against wire-incompatible stable API changes.
- Risks: Global toggle `translate.is_running_backwards_compatibility_check_hack`; broad exception wrapping can reduce diagnosability; path-prefix import recovery is heuristic; skip-list for generated mojoms is hardcoded.
- Study notes: Pairs with `version_compatibility_unittest.py` for rule semantics and this file’s unittest for workflow-level behavior.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/check_stable_mojom_compatibility_unittest.py`
- Purpose: Tests end-to-end behavior of the compatibility-checking tool across file/type rename and import scenarios.
- Important symbols/configuration: `Change`, `UnchangedFile`, `verifyBackwardCompatibility`, `assertBackwardCompatible`, `assertNotBackwardCompatible`; temporary source tree construction.
- Dependencies: `check_stable_mojom_compatibility.Run`, temp filesystem, Python `unittest`.
- Integration role: Confirms tool orchestration logic beyond low-level compatibility rules.
- Risks: Uses generic `Exception` for expected failures; may miss error-type specificity.
- Study notes: Coverage emphasizes multi-file deltas, partial import paths, renamed stable symbols, and newly-stable exclusions.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/const_unittest.py`
- Purpose: Verifies constant parsing and constant-value resolution behavior.
- Important symbols/configuration: Tests literals, enum-valued constants, intra-file and imported constant references.
- Dependencies: `MojomParserTestCase` harness, generated module object model (`mojom.generate.module`).
- Integration role: Protects semantic translation from AST to resolved constant values.
- Risks: Focused on happy-path resolution; limited explicit negative/error-path checks.
- Study notes: Useful for understanding how unqualified enum values are inferred from constant type.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/enum_unittest.py`
- Purpose: Validates enum numeric assignment and cross-reference semantics.
- Important symbols/configuration: Implicit/explicit values, same-enum and cross-enum references, imported references, attribute value typing, invalid non-integer constant references.
- Dependencies: Parser test harness and translated module enums.
- Integration role: Encodes enum evaluation rules relied on by codegen and compatibility checks.
- Risks: Uses deprecated `assertRaisesRegexp`/`assertEquals` style APIs (legacy test style).
- Study notes: Attribute tests show attributes can carry resolved enum/constant objects, not only raw tokens.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/feature_unittest.py`
- Purpose: Tests parsing for `feature` definitions and related attribute typing.
- Important symbols/configuration: Ensures `feature` supports constants (`name`, `default_state`), validates weak-keyword behavior, and attribute references to feature symbols.
- Dependencies: Parser test harness and feature support in mojom translator.
- Integration role: Guards newer feature-IDL grammar behavior (introduced later than core enum/struct tests).
- Risks: Limited negative tests; mostly acceptance behavior.
- Study notes: Confirms `feature` keyword does not block identifier use in other grammar contexts.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom_parser.py`
- Purpose: Main CLI parser/compiler: parses mojom files, resolves imports/dependencies, translates to modules, serializes `*-module` artifacts.
- Important symbols/configuration: Path helpers (`_ResolveRelativeImportPath`, `RebaseAbsolutePath`), dependency loader (`_EnsureInputLoaded`), metadata import checker (`_CollectAllowedImportsFromBuildMetadata`), multiprocessing sharder (`_Shard`), AST filtering via `conditional_features.RemoveDisabledDefinitions`, CLI flags (`--input-root`, `--output-root`, `--module-root`, `--mojoms`/`--mojom-file-list`, `--enable-feature`, `--check-imports`, `--add-module-metadata`), debug env `MOJOM_PARSER_DEBUG`.
- Dependencies: `mojom.parse.parser`, `mojom.parse.conditional_features`, `mojom.generate.translate`, `mojom.generate.module`, filesystem for source/modules, `multiprocessing`.
- Integration role: Core build-time compiler stage feeding downstream bindings generation and dependency validation.
- Risks: Mixed multiprocessing/fork platform behavior complexity; `_FuncWrapper` converts worker exceptions to `sys.exit(1)` path; metadata parsing assumes `KEY=VALUE` splits cleanly; assertions enforce invariants but may be disabled under optimized Python.
- Study notes: This file defines operational contract; related unittests and `mojom_parser_test_case.py` are essential for expected path/dependency behavior.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom_parser_test_case.py`
- Purpose: Shared test harness for parser-related tests with isolated temp workspace and helpers.
- Important symbols/configuration: `GetPath`, `GetModulePath`, `WriteFile`, `LoadModule`, `ParseMojoms`, `ExtractTypes`; `ParseMojoms` wires both temp root and `out` as input roots.
- Dependencies: `mojom_parser.Run`, `mojom.generate.module.Module.Load`.
- Integration role: Standardizes test setup and reduces duplication across parser/feature/enum/const/stability tests.
- Risks: Assumes module output naming and output-root layout; changes in parser CLI contract require synchronized harness updates.
- Study notes: `ExtractTypes` merges enums/structs/unions/interfaces/features, making many unit tests concise.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/mojom_parser_unittest.py`
- Purpose: Verifies parser script behavior around parsing, imports, preprocessed modules, and import-allowlist checks.
- Important symbols/configuration: Tests for absolute-vs-relative input handling, missing/unparsed import failures, `--check-imports` metadata traversal.
- Dependencies: `MojomParserTestCase`, JSON build-metadata fixtures.
- Integration role: Regression coverage for parser CLI and dependency resolution contract.
- Risks: Focuses on selected scenarios; does not deeply stress multiprocessing or large-scale dependency graphs.
- Study notes: Good reference for expected error boundaries when modules are not prebuilt or metadata deps are incomplete.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/stable_attribute_unittest.py`
- Purpose: Validates semantics and constraints of `[Stable]` tagging on enums/structs/unions/interfaces.
- Important symbols/configuration: Checks `.stable` tagging in module outputs; enforces stable-only dependency closure; enforces explicit interface method ordinals for stable interfaces.
- Dependencies: Parser test harness and translator stability validation logic.
- Integration role: Defines what “eligible for compatibility guarantees” means before running delta compatibility checks.
- Risks: Error-message-based assertions can be brittle if wording changes.
- Study notes: Complements compatibility tests by verifying preconditions for stability claims.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/union_unittest.py`
- Purpose: Tests `[Extensible] union` default-field requirements.
- Important symbols/configuration: Must have exactly one `[Default]`; default field type must be nullable or integral.
- Dependencies: Parser test harness.
- Integration role: Guards correctness of extensible-union wire compatibility rules.
- Risks: Narrow scope; does not test broader union behaviors (covered elsewhere).
- Study notes: Small but critical constraint tests for extensibility semantics.

## `sources/multimedia/libcamera/utils/codegen/ipc/mojo/public/tools/mojom/version_compatibility_unittest.py`
- Purpose: Exhaustive rule tests for `module.BackwardCompatibilityChecker` across enum/struct/union/interface evolution.
- Important symbols/configuration: Helper `_GetTypeCompatibilityMap`; `assertBackwardCompatible`/`assertNotBackwardCompatible`; extensive cases for `MinVersion`, ordinals, field/method additions/removals/retypes, extensible enums, nested/recursive types, replies.
- Dependencies: `mojom.generate.module.BackwardCompatibilityChecker`, parser test harness.
- Integration role: Canonical executable specification for compatibility logic used by stable-mojom checker.
- Risks: Large matrix can still miss corner cases in interactions with parser attributes outside tested forms.
- Study notes: Primary source for understanding accepted evolution patterns; read alongside `check_stable_mojom_compatibility.py` for full workflow context.

