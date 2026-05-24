# Research: sources/input/librime/sample/travis-install.sh

Source group: `group-022700-5a1a5394c70f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/sample/CMakeLists.txt`

- **Purpose**: Build logic for the `rime-sample` plugin in two modes:
  - `BUILD_SAMPLE=ON`: build sample as a normal library + tools/tests.
  - `BUILD_SAMPLE=OFF`: expose object files/metadata so it can be consumed as a standard plugin by parent build logic.
- **Important symbols/config**:
  - `SAMPLE_VERSION`, `SAMPLE_SOVERSION`: shared library versioning.
  - `sample_library = rime-sample`, `sample_modules = "sample"`.
  - `sample_deps = ${rime_library}` (expects `rime_library` from outer scope).
  - `aux_source_directory(src sample_src)`: collects all `src/*.cc` style sources.
  - `BUILD_SAMPLE`, `BUILD_TEST`, `BUILD_SHARED_LIBS`, `XCODE_VERSION`.
  - Parent-scope exports in plugin mode: `plugin_name`, `plugin_objs`, `plugin_deps`, `plugin_modules`.
- **Dependencies**:
  - CMake >= 3.10.
  - Parent project must define `rime_library`; likely also install dir vars (`CMAKE_INSTALL_FULL_LIBDIR`).
  - Optional subdirs: `tools/`, `test/`.
- **Integration role**:
  - Acts as both standalone sample builder and plugin-integration adapter for librime’s plugin discovery/build flow.
- **Risks / caveats**:
  - `aux_source_directory` is broad and can silently include unintended files.
  - `LIBRARY_OUTPUT_PATH` is global-style behavior; can affect broader build layout.
  - If parent variables are missing, config/link/install steps may fail.

## `sources/input/librime/sample/README.md`

- **Purpose**: Explains plugin/module lifecycle and how to build, test, and run the sample translator.
- **Important concepts/config**:
  - Distinguishes **plugin** (shared lib or merged) vs **module** (`sample`) vs **component** (`trivial_translator`).
  - Module loading paths:
    - default modules on `initialize`
    - explicit via `RimeTraits::modules`
    - on-demand via `rime::LoadModules()`
  - Key flags: `BUILD_SAMPLE`, `BUILD_SEPARATE_LIBS`, `BUILD_MERGED_PLUGINS`.
- **Dependencies**:
  - librime build system + CMake targets (`rime-sample`, `sample_test`, `sample_console`).
  - Sample schema and translator behavior tied to generated build artifacts.
- **Integration role**:
  - Serves as developer onboarding for using sample as:
    - in-tree sample target, or
    - external standard plugin under `plugins/sample`.
- **Risks / caveats**:
  - Build paths/examples are convention-dependent and may drift with build changes.
  - `.so` naming/path examples are Linux-centric; platform differences need adaptation.

## `sources/input/librime/sample/travis-install.sh`

- **Purpose**: CI dependency-install hook stub for Travis.
- **Important symbols/config**:
  - Branches on `TRAVIS_OS_NAME` with `linux` and `osx`.
  - Currently only prints `TODO` messages.
- **Dependencies**:
  - Bash + Travis environment variable contract.
- **Integration role**:
  - Intended pre-build setup step in CI pipeline, but currently non-functional.
- **Risks / caveats**:
  - If wired into CI, dependencies will not be installed; builds/tests likely fail.
  - No fallback/error behavior for unknown OS values.

## Study Notes

- The sample’s architecture is explicitly layered: **library/plugin packaging** (CMake) vs **runtime extensibility** (module/component registration).
- For research continuity, inspect next:
  - module entry symbols in `src/` (e.g., `rime_sample_initialize()` implementation),
  - parent librime plugin-loading CMake and runtime module loader paths.

