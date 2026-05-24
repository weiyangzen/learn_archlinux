# Research: sources/desktop/qtbase/src/CMakeLists.txt

Source group: `group-013879-bbda54c38451`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/CMakeLists.txt`

### Purpose
Top-level build orchestration for `qtbase/src`. It controls feature pre-evaluation, bootstrap/tool build ordering, bundled 3rd-party decisions, and conditional inclusion of Qt submodules.

### Important symbols / configuration
- `qt_feature_evaluate_features(...)`: preloads feature flags before module declaration.
  - Evaluates `corelib/configure.cmake` first, then `network`/`gui` conditionally.
  - Comment explicitly warns: evaluation order matters.
- `QT_FEATURE_*` gates:
  - Core feature gates: `network`, `gui`, `concurrent`, `sql`, `xml`, `dbus`, `testlib`, `printsupport`, `opengl`, `widgets`, `regularexpression`, `system_pcre2`, `system_zlib`.
- `QT_WILL_BUILD_TOOLS`: controls whether bootstrap library (`tools/bootstrap`) is built.
- Platform gates:
  - `ANDROID` adds `network/android/jar`.
  - `OHOS` adds `harmonyos`.
- `qt_install_3rdparty_library_wrap_config_extra_file(...)` for bundled PCRE2/ZLIB config wrapping.

### Dependencies and ordering constraints
- `tools/syncqt` is added early.
- `find_or_build_bootstrap_names()` ensures build-time tools are available:
  - Always: `moc`, `rcc`, `tracepointgen`, `tracegen`, `cmake_automoc_parser`.
  - Conditionally: bootstrap lib.
- Bundled libs before `corelib`:
  - `3rdparty/pcre2` if regex enabled and not using system PCRE2.
  - `3rdparty/zlib` if not using system zlib.
- `corelib` is added before general `3rdparty` because later items may reference Core.

### Integration role
This file is the dependency spine for `qtbase/src`: it determines which Qt libraries/tools are built, in what sequence, and under which feature/platform conditions. It directly affects reproducibility, cross-platform composition, and whether system vs bundled dependencies are used.

### Risks / gotchas
- Feature evaluation order is fragile; moving/adding evaluations can change `QT_FEATURE_*` outcomes and bundled-library decisions.
- Reordering `corelib` and 3rd-party blocks can break `qt_find_package` expectations.
- Tool bootstrapping is critical; missing `moc`/`rcc` paths would cascade into widespread build failures.
- Platform-conditional subdirs (`ANDROID`, `OHOS`) can silently diverge build graphs across environments.

### Study notes
- Cross-check where `QT_FEATURE_*` are defined/derived (`configure.cmake` files) to understand why each subdir is gated.
- Trace `qt_install_3rdparty_library_wrap_config_extra_file` usage to see how bundled dep metadata is exported.
- If debugging build graph issues, start from this file’s ordering/comments before inspecting leaf module CMake files.

