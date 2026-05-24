# Research: sources/input/librime/test/generate_pinyin_syllables.js

Source group: `group-022713-d44c4bb793ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/test/CMakeLists.txt`
- **Purpose:** Builds and registers the `rime_test` binary and wires test data/runtime paths.
- **Important symbols/configuration:** `aux_source_directory`, `EXECUTABLE_OUTPUT_PATH`, `target_link_libraries(...)`, `RIME_IMPORTS` (when `BUILD_SHARED_LIBS`), `add_test(...)`.
- **Dependencies:** Core Rime libs (`rime_library`, `rime_dict_library`, `rime_gears_library`) plus GoogleTest (`GTEST_LIBRARIES`).
- **Integration role:** Test entrypoint for CTest; copies YAML fixtures from `data/test` into the test runtime directory.
- **Risks:** `aux_source_directory` is broad and can silently pick up unintended sources; data copy uses glob and may miss non-YAML fixtures.
- **Study notes:** Verify how `${rime_*_library}` are defined upstream and whether fixture copy should be explicit for reproducibility.

## `sources/input/librime/test/algebra_test.cc`
- **Purpose:** Validates `Projection` behavior for transliteration/transformation and multi-rule script expansion.
- **Important symbols/configuration:** Rule DSL strings (`xlit`, `xform`, `erase`, `derive`, `abbrev`), `rime::Projection::Load/Apply`, `rime::Script`.
- **Dependencies:** `rime/algo/algebra.h`, config nodes (`ConfigList`, `ConfigValue`), `<cmath>` for credibility checks.
- **Integration role:** High-level test that composes multiple spelling rules and checks generated script candidates/properties.
- **Risks:** Hard-coded expected size/order assumptions (`EXPECT_EQ(14, s.size())`) can break if rule semantics evolve.
- **Study notes:** Cross-read with `calculus_test.cc` to map single-calculation semantics vs projection pipeline semantics.

## `sources/input/librime/test/calculus_test.cc`
- **Purpose:** Unit-tests parsing and application of individual calculus operations (`xlit`, `xform`, `erase`, `derive`, `abbrev`).
- **Important symbols/configuration:** `rime::Calculus::Parse`, `rime::Calculation::Apply`, `addition()/deletion()` flags, abbreviation credibility/type.
- **Dependencies:** `rime/algo/calculus.h`, `rime/common.h`, GoogleTest.
- **Integration role:** Lower-level contract for the rule DSL consumed by higher-level algebra/projection logic.
- **Risks:** String DSL format is brittle; minor parser changes may invalidate many tests.
- **Study notes:** Good file to infer operator semantics and side effects on spelling metadata.

## `sources/input/librime/test/component_test.cc`
- **Purpose:** Tests component registry/factory pattern with custom runtime parameters.
- **Important symbols/configuration:** `Class<...>`, `Greeting::Component`, `Registry::Register/Require/Unregister`, custom `Create(...)`.
- **Dependencies:** `rime/component.h`, `rime/common.h`.
- **Integration role:** Demonstrates plugin-like construction and lookup flow used throughout Rime subsystems.
- **Risks:** Manual `new`/raw pointers in `Create` rely on ownership conventions; misuse can leak.
- **Study notes:** Useful minimal reference for defining custom component classes and registration lifecycle.

## `sources/input/librime/test/config_compiler_test.cc`
- **Purpose:** Verifies config compilation features: include, patch, append, merge, dependency ordering, and circular dependency handling.
- **Important symbols/configuration:** `ConfigComponent<ConfigBuilder>`, paths like `__include`, `__patch`, `__append`, list index keys (`@n`).
- **Dependencies:** `rime/config.h`, `rime/component.h`, test fixture configs identified by IDs (e.g., `config_compiler_test`).
- **Integration role:** Regression suite for compile-time config graph resolution and copy-on-write semantics.
- **Risks:** Heavy dependence on external YAML fixture structure; subtle changes in merge precedence can cascade.
- **Study notes:** Priority file for understanding Rime config compiler semantics and expected conflict resolution behavior.

## `sources/input/librime/test/config_test.cc`
- **Purpose:** Tests runtime config load/read/write APIs, object model operations, and list key-path addressing.
- **Important symbols/configuration:** `ConfigLoader`, `UserConfigResourceProvider`, `SetItem/Get*`, `ConfigMap/ConfigList/ConfigValue`, `@next/@last/@before/@after`.
- **Dependencies:** `rime/config.h`, component registry, filesystem persistence via `SaveToFile/LoadFromFile`.
- **Integration role:** Baseline behavior checks for configuration storage and mutable tree operations.
- **Risks:** Tests write real files in working dir; parallel runs can collide if filenames are shared.
- **Study notes:** Best source for learning both pointer-style config API and `Config` operator-overload style (`config["path"]`).

## `sources/input/librime/test/corrector_test.cc`
- **Purpose:** Validates near-search spelling correction in syllabification graphs.
- **Important symbols/configuration:** `NearSearchCorrector`, `Syllabifier::EnableCorrection`, `SyllableGraph` edges/vertices, `is_correction`.
- **Dependencies:** `rime/algo/syllabifier.h`, `rime/dict/prism.h`, `rime/dict/corrector.h`.
- **Integration role:** Connects correction engine with prism-based syllable segmentation.
- **Risks:** One transpose case is disabled (`DISABLED_CaseTranspose`), indicating known gap/instability.
- **Study notes:** Compare “near substitute” vs “far substitute” expectations to infer correction distance thresholds.

## `sources/input/librime/test/dictionary_test.cc`
- **Purpose:** Tests dictionary compile/load and lookup modes (exact, predictive, graph-based).
- **Important symbols/configuration:** `Dictionary`, `DictCompiler`, `LookupWords`, `Decode`, `Lookup(SyllableGraph, pos)`.
- **Dependencies:** `rime/dict/dictionary.h`, `rime/dict/dict_compiler.h`, `Syllabifier`.
- **Integration role:** End-to-end dictionary pipeline from binary artifacts (`.table.bin`, `.prism.bin`) to candidate retrieval.
- **Risks:** Uses static rebuild flag and on-disk artifacts; test isolation depends on cleanup correctness.
- **Study notes:** File begins with BOM-like marker; watch encoding/tooling behavior when editing.

## `sources/input/librime/test/encoder_test.cc`
- **Purpose:** Validates table encoding rules parsing/execution and exclusion patterns.
- **Important symbols/configuration:** `TableEncoder::LoadSettings/Encode`, `encoding_rules`, coordinate formula DSL (`AaAz...`), `tail_anchor`.
- **Dependencies:** `rime/algo/encoder.h`, `rime/config.h`.
- **Integration role:** Defines how multi-syllable raw codes are transformed into compact table codes.
- **Risks:** Formula DSL is compact but opaque; mistakes are hard to detect without exhaustive tests.
- **Study notes:** Cases are a practical reference for interpreting coordinate tokens and anchor behavior.

## `sources/input/librime/test/flavored_api_test.cc`
- **Purpose:** Tests C API flavored stdbool wrappers and levers module customization APIs.
- **Important symbols/configuration:** `RIME_FLAVORED(...)`, `RIME_API_AVAILABLE`, `create_session`, `get_context`, `custom_settings_init/customize_bool`.
- **Dependencies:** `rime_api.h`, `rime_api_stdbool.h`, `rime_levers_api.h`.
- **Integration role:** ABI/API compatibility checks for flavored bindings and module discovery.
- **Risks:** Requires module availability (`levers_stdbool`); runtime environment differences can cause false negatives.
- **Study notes:** Good example of defensive API probing before use.

## `sources/input/librime/test/generate_pinyin_initials.js`
- **Purpose:** Generates random pinyin-initial strings of requested length.
- **Important symbols/configuration:** `initials` character set, CLI arg `process.argv[2]`.
- **Dependencies:** Node.js runtime only.
- **Integration role:** Lightweight helper for synthetic input generation in tests/benchmarks.
- **Risks:** Non-deterministic output (no seed control), no argument validation.
- **Study notes:** If used in reproducible perf tests, add seedable RNG.

## `sources/input/librime/test/generate_pinyin_syllables.js`
- **Purpose:** Generates weighted-random pinyin syllable sequences from a frequency map.
- **Important symbols/configuration:** `syllabary` frequency table, cumulative `table`, random threshold selection.
- **Dependencies:** Node.js runtime only.
- **Integration role:** Produces realistic-distribution synthetic syllable streams for stress/perf testing.
- **Risks:** Uses linear `find` per token (O(n)); script-scoped `for (syllable in syllabary)` uses implicit global variable.
- **Study notes:** Replace linear search with binary search for large-scale generation runs.

## `sources/input/librime/test/key_event_test.cc`
- **Purpose:** Tests key event representation, parsing, modifier flags, equality, and sequence serialization.
- **Important symbols/configuration:** `KeyEvent`, `KeySequence`, `repr()`, `Parse(...)`, modifier masks (`kShiftMask`, etc.), X keysyms.
- **Dependencies:** `rime/key_event.h`, streams, GoogleTest.
- **Integration role:** Contract tests for keybinding/input event normalization layer.
- **Risks:** Behavior around uppercase/shift is intentionally nuanced; changes can regress compatibility.
- **Study notes:** Comments document design choice: uppercase letters do not imply shift modifier.

## `sources/input/librime/test/key_table_test.cc`
- **Purpose:** Verifies key/modifier name-to-code and code-to-name mapping helpers.
- **Important symbols/configuration:** `RimeGetModifierByName`, `RimeGetModifierName`, `RimeGetKeycodeByName`, `RimeGetKeyName`.
- **Dependencies:** `rime/key_table.h`.
- **Integration role:** Foundational mapping used by key event parsing and config-defined hotkeys.
- **Risks:** Case-sensitivity behavior (`Control` vs `control`) is strict and may surprise integrators.
- **Study notes:** Clarifies expected null/void returns for invalid names/codes.

## `sources/input/librime/test/menu_test.cc`
- **Purpose:** Tests menu pagination over multiple `Translation` sources.
- **Important symbols/configuration:** `Menu::AddTranslation/Prepare/CreatePage`, custom `TranslationAlpha/Beta`, `Page`.
- **Dependencies:** `rime/menu.h`, `rime/translation.h`, `rime/candidate.h`.
- **Integration role:** Candidate aggregation and page materialization logic used by UI-facing selection.
- **Risks:** Relies on deterministic translation ordering and exhaustion behavior.
- **Study notes:** Shows `Prepare()` can be implicit before paging.

## `sources/input/librime/test/prism_test.cc`
- **Purpose:** Tests prism trie/index build, persistence, and prefix-based search APIs.
- **Important symbols/configuration:** `Prism::Build/Save/Load/HasKey/GetValue/CommonPrefixSearch/ExpandSearch`.
- **Dependencies:** `rime/dict/prism.h`.
- **Integration role:** Core lexicon index powering syllable segmentation and dictionary lookup.
- **Risks:** ID assignments depend on set ordering/build behavior; test expectations assume stable mapping.
- **Study notes:** Compare `CommonPrefixSearch` vs `ExpandSearch` output semantics and ordering.

## `sources/input/librime/test/resource_resolver_test.cc`
- **Purpose:** Tests resource path resolution and fallback root behavior.
- **Important symbols/configuration:** `ResourceType` (`prefix`, `suffix`), `ResourceResolver`, `FallbackResourceResolver`.
- **Dependencies:** `rime/resource.h`, C++17 `<filesystem>`, file I/O.
- **Integration role:** Controls where config/data artifacts are resolved on disk.
- **Risks:** Filesystem tests touch real local paths/directories; platform path semantics can vary.
- **Study notes:** Validates precedence: default path first, fallback only when default missing.

## `sources/input/librime/test/rime_test_main.cc`
- **Purpose:** Defines global GoogleTest environment for initializing/finalizing Rime runtime.
- **Important symbols/configuration:** `RimeTraits` directories set to `"."`, `app_name = "rime.test"`, `setup/initialize/finalize`.
- **Dependencies:** `rime_api.h`, `rime/service.h`, `rime/setup.h`, GoogleTest environment hooks.
- **Integration role:** Shared bootstrap so all tests run against local build/test directory artifacts.
- **Risks:** Global mutable runtime state means test ordering/isolation issues are possible.
- **Study notes:** Critical file for understanding test data location assumptions.

## `sources/input/librime/test/segmentor_test.cc`
- **Purpose:** Tests `abc_segmentor` behavior for no match, full match, and prefix match inputs.
- **Important symbols/configuration:** `Segmentor::Require("abc_segmentor")`, `Engine::Create`, `Segmentation::Reset/HasFinishedSegmentation`.
- **Dependencies:** `rime/segmentor.h`, `rime/segmentation.h`, `rime/engine.h`.
- **Integration role:** Verifies component-registered segmentor plugin integrates with segmentation pipeline.
- **Risks:** Depends on external registration of `abc_segmentor`; missing component causes immediate failure.
- **Study notes:** Useful template for testing other segmentor components with engine context.

## `sources/input/librime/test/syllabifier_test.cc`
- **Purpose:** Comprehensive tests for syllable graph construction, ambiguity handling, indexing, and delimiter trimming.
- **Important symbols/configuration:** `Syllabifier`, `SyllableGraph` (`vertices`, `edges`, `indices`), spelling types (`kNormalSpelling`, `kAmbiguousSpelling`).
- **Dependencies:** `rime/algo/syllabifier.h`, `rime/dict/prism.h`.
- **Integration role:** Core parser behavior that upstream dictionary and correction modules depend on.
- **Risks:** Graph shape assertions are detailed and brittle to algorithmic heuristics changes.
- **Study notes:** Best source to learn exact graph data model and edge/index invariants.

## `sources/input/librime/test/table_test.cc`
- **Purpose:** Tests table binary build/load and querying for words/phrases including extra-code handling.
- **Important symbols/configuration:** `Table::Build/Save/Load/QueryWords/QueryPhrases/Query`, `Vocabulary`, `ShortDictEntry`, `TableAccessor`.
- **Dependencies:** `rime/dict/table.h`, `rime/algo/syllabifier.h`.
- **Integration role:** Storage/query backend for dictionary entries keyed by syllable IDs and code paths.
- **Risks:** Static shared table state can couple tests; manual graph construction in query test is error-prone.
- **Study notes:** `PrepareSampleVocabulary` is a compact reference for hierarchical vocabulary structure.

## `sources/input/librime/test/user_db_test.cc`
- **Purpose:** Tests user DB wrapper CRUD and prefix query behavior using text backend.
- **Important symbols/configuration:** `UserDbWrapper<TextDb>`, `Open/Close/Update/Fetch/Erase/Query`, `DbAccessor`.
- **Dependencies:** `rime/dict/user_db.h`, `rime/dict/text_db.h`.
- **Integration role:** Validates personalization storage semantics used by adaptive input features.
- **Risks:** Uses a shared filename (`user_db_test.txt`); concurrent execution can interfere.
- **Study notes:** Query tests clarify prefix matching expectations and accessor exhaustion semantics.

