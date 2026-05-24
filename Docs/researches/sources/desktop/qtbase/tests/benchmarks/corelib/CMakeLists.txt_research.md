# Research: sources/desktop/qtbase/tests/benchmarks/corelib/CMakeLists.txt

Source group: `group-016871-f0da33ad1f6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/CMakeLists.txt`

### Purpose
Top-level CMake aggregator for QtBase CoreLib benchmark tests. It organizes benchmark coverage by delegating build/test setup to per-area subdirectories.

### Important Symbols / Configuration
- `add_subdirectory(...)` entries define benchmark domains:
  - `io`, `itemmodels`, `json`, `kernel`, `text`, `thread`, `time`, `tools`, `plugin`, `serialization`, `platform`
- Feature-gated section:
  - `if(QT_FEATURE_mimetype) add_subdirectory(mimetypes) endif()`
  - `mimetypes` benchmarks are only included when MIME type support is enabled in the Qt build configuration.

### Dependencies
- Depends on CMake’s subdirectory composition model.
- Depends on each listed child directory containing its own valid CMake benchmark setup.
- Indirectly depends on Qt feature configuration variable `QT_FEATURE_mimetype`.

### Integration Role
Acts as the benchmark suite entry point for `corelib` under `tests/benchmarks`, ensuring domain-specific benchmark targets are discovered and included in a consistent build graph.

### Risks / Fragility
- Missing/renamed child directories will break configuration at CMake generation time.
- `mimetypes` benchmark coverage silently disappears when `QT_FEATURE_mimetype` is off; this can cause cross-build benchmark set inconsistency.
- No explicit ordering constraints or comments; maintainers must infer grouping intent from directory names.

### Study Notes
- Use this file first to map benchmark surface area in `corelib`.
- For environment-dependent coverage, check where `QT_FEATURE_mimetype` is defined/populated in the broader Qt configure pipeline.
- Follow each `add_subdirectory` into child `CMakeLists.txt` files to understand actual benchmark targets and data dependencies.

