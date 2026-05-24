# Research: sources/desktop/qtbase/tests/baseline/CMakeLists.txt

Source group: `group-016850-d13e3d91a252`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/baseline/CMakeLists.txt`

**Purpose**
- Top-level CMake gatekeeper for baseline test subdirectories in Qt Base.
- Conditionally includes specific test areas based on available Qt targets and feature flags.

**Important symbols / configuration**
- `TARGET Qt::Gui`, `TARGET Qt::Network`, `TARGET Qt::Widgets`: checks whether required Qt modules are available in the current build.
- `QT_FEATURE_pdf`: feature flag check; enables painting baseline tests only when PDF support is present.
- `add_subdirectory(...)` entries:
  - `painting` (requires `Gui + Network + pdf`)
  - `widgets`, `stylesheet`, `text`, `styles` (require `Network + Widgets`)

**Dependencies**
- CMake target graph must already define relevant imported/alias targets (`Qt::...`).
- Build configuration must expose `QT_FEATURE_pdf`.
- Depends on child directories existing and containing valid CMake configs.

**Integration role**
- Acts as a lightweight routing layer in the test build: it decides which baseline test suites participate for a given platform/configuration.
- Prevents unsupported test suites from being configured when module/feature prerequisites are missing.

**Risks**
- Silent test coverage reduction: missing targets/features simply skip subdirectories without warning.
- Feature/target naming drift could unintentionally disable tests.
- Conditional asymmetry: `painting` is stricter than other suites (extra `Gui` + `pdf` requirement), which may hide regressions in partial builds.

**Study notes**
- If expected baseline tests are absent, first inspect whether the required `Qt::...` targets and `QT_FEATURE_pdf` are enabled in the parent configure step.
- Useful follow-up: inspect each child subdirectory `CMakeLists.txt` for additional internal gating and test registration details.

