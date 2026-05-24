# Research: sources/desktop/qtbase/tests/auto/cmake/RunCMake/Sbom/cmake/CommonResultGenIntro.cmake

Source group: `group-014908-1a44c6703225`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/Sbom/cmake/CommonResultGen.cmake`

**Purpose**
- Builds the expected/actual SBOM artifact list for a test scenario, then generates `result.cmake` consumed by later verification (`check.cmake` after install).

**Important symbols / configuration**
- Inputs with defaults:
  - `SBOM_PROJECT_NAME` defaults to `PROJECT_NAME`, then forced lowercase via `string(TOLOWER ...)`.
  - `SBOM_VERSION` defaults to `1.0.0`.
  - `SBOM_INSTALL_DIR` defaults to `sbom`.
- Derived paths:
  - `sbom_document_base_name = <project>-<version>`
  - install root: `${CMAKE_BINARY_DIR}/installed/${SBOM_INSTALL_DIR}`
  - candidate outputs: `.spdx`, `.spdx.json`, `.cdx.json`
- Format switches:
  - `FORMAT_CASE` gates behavior: `spdx23`, `cydx16`, `all`, `none`.
  - Generation flags used: `QT_SBOM_GENERATE_SPDX_V2`, `QT_SBOM_GENERATE_SPDX_V2_JSON`, `QT_SBOM_GENERATE_CYDX_V1_6`.
- Result variables emitted into generated file:
  - document presence lists (`SBOM_DOCUMENTS`, `NO_SBOM_DOCUMENTS`, `SPDX_V2_3_DOCUMENTS`, `CYDX_V1_6_DOCUMENTS`)
  - expected vs actual Qt SBOM config values
  - assertion needles and injected `EXTRA_RESULT_CODE`.

**Dependencies**
- Depends on CMake built-ins: `string`, `list`, `file(GENERATE)`.
- Depends on external setup of `FORMAT_CASE`, expected-value vars, and optional `EXTRA_RESULT_CODE`.

**Integration role**
- Central “result synthesis” step shared by SBOM RunCMake tests.
- Bridges configuration-time decisions into a deterministic `result.cmake` contract for post-install checks.

**Risks**
- Lowercasing project name may hide case-sensitive naming issues in upstream config.
- Typo-prone naming (`cydx` vs `cdx`/CycloneDX terminology) can cause confusion across scripts.
- Quoted list serialization in generated CMake can break if values include unexpected semicolons/escaping-sensitive content.

**Study notes**
- Treat this file as the authoritative mapping from format flags to expected artifacts.
- When test expectations fail, inspect generated `result.cmake` first; it captures both expected and runtime-resolved toggles.

---

### `sources/desktop/qtbase/tests/auto/cmake/RunCMake/Sbom/cmake/CommonResultGenIntro.cmake`

**Purpose**
- Provides helper APIs to accumulate assertions/metadata into `EXTRA_RESULT_CODE` and related variables before `CommonResultGen.cmake` emits `result.cmake`.

**Important symbols / configuration**
- `add_assert_str_exists_in_spdx_v2_3_doc(needle)`:
  - Appends string needles into `SPDX_V2_3_STR_ASSERT_NEEDLES` (parent scope).
- `add_extra_code_to_result_file(contents)`:
  - Appends raw CMake code fragments to `EXTRA_RESULT_CODE`.
- `add_known_target(target ...)`:
  - Supports `CATEGORY` and `SPDX_ID`.
  - Emits code adding target to `KNOWN_TARGETS`, optional category list, optional `<target>_SPDX_ID`.
- `add_cydx_v1_6_deps_to_result_file(target DEPS ...)`:
  - Emits `<target>_DEPS` assignment for dependency checks.
- `bubble_up_extra_result_code` macro:
  - Re-exports `EXTRA_RESULT_CODE` to parent scope after helper calls.

**Dependencies**
- Uses `cmake_parse_arguments` and parent-scope propagation patterns.
- Coupled to downstream checker conventions (`KNOWN_TARGETS*`, `*_SPDX_ID`, `*_DEPS`, assertion needle vars).

**Integration role**
- Acts as a small DSL for test authors to describe expected SBOM content and per-target metadata without hand-writing `result.cmake`.
- Feeds data contract consumed by `check.cmake` via generated result file.

**Risks**
- Heavy reliance on `PARENT_SCOPE`/macro scope can cause subtle loss of state if called from unexpected scope depth.
- Raw code injection via `add_extra_code_to_result_file` is flexible but fragile if content is malformed or unescaped.
- Target-name-derived variable names (`${target}_...`) can misbehave with unusual target identifiers.

**Study notes**
- Read together with `CommonResultGen.cmake`: intro helpers build state, generator file materializes it.
- For debugging missing checks, verify helper call order and whether `bubble_up_extra_result_code` was reached after each append.

