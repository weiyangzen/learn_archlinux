# Research: sources/desktop/qtbase/examples/CMakeLists.txt

Source group: `group-013426-606f2a8f79da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/CMakeLists.txt`
**Purpose**
- Top-level CMake entry for qtbase examples; decides which example subtrees are built based on available Qt targets/features.

**Important symbols/configuration**
- `QT_BUILD_STANDALONE_EXAMPLES`: enables standalone-mode setup.
- `find_package(Qt6 ... COMPONENTS Core)`: forces early Core discovery for feature values in standalone mode.
- `qt_internal_set_up_config_optimizations_like_in_qmake()`: aligns optimization flags with qmake behavior for standalone qtbase examples.
- `qt_examples_build_begin(EXTERNAL_BUILD)` / `qt_examples_build_end()`: wraps example build lifecycle.
- `add_compile_definitions(QT_NO_CONTEXTLESS_CONNECT)`: globally applies stricter connect semantics for these examples.
- Conditional `add_subdirectory(...)` gates:
  - Module target gates: `Qt6::DBus`, `Qt6::Network`, `Qt6::Test`, `Qt6::Concurrent`, `Qt6::Sql`, `Qt6::Widgets`, `Qt6::Xml`, `Qt6::Gui`.
  - Feature+module gates: `QT_FEATURE_opengl` and `QT_FEATURE_vulkan` plus `Qt6::Gui`.

**Dependencies**
- CMake/Qt CMake API and internal Qt build macros.
- Availability of imported Qt6 module targets.
- Feature variables (`QT_FEATURE_opengl`, `QT_FEATURE_vulkan`) coming from Qt configuration.

**Integration role**
- Acts as the CMake-side dispatcher for example coverage by technology area (`corelib`, `gui`, `network`, etc.).
- Keeps example set adaptive to build environment and module availability.

**Risks**
- Uses internal helper `qt_internal_set_up_config_optimizations_like_in_qmake()`: potentially brittle across Qt internals changes.
- Global `QT_NO_CONTEXTLESS_CONNECT` may break older example code patterns if not updated.
- Feature/target mismatch can silently skip directories, reducing expected example coverage.

**Study notes**
- Compare with `examples.pro` for CMake/qmake parity.
- Track how each subdirectory defines its own targets and install behavior.
- Verify where `qt_examples_build_begin/end` are defined for policy side effects.

---

### `sources/desktop/qtbase/examples/README`
**Purpose**
- Human-facing summary: examples demonstrate Qt API usage, practices, and technology features.
- Points users to official Qt documentation’s “Examples” section.

**Important symbols/configuration**
- No build symbols; purely informational text.

**Dependencies**
- Relies on external Qt docs for detailed per-example guidance.

**Integration role**
- Installed alongside examples (see `examples.pro`), serving as entry context for developers browsing installed examples.

**Risks**
- Minimal; potential staleness if docs location/wording changes.

**Study notes**
- Useful as install-time landing text, not as technical build documentation.

---

### `sources/desktop/qtbase/examples/examples.pro`
**Purpose**
- qmake top-level project for qtbase examples; qmake-era counterpart to the CMake dispatcher.

**Important symbols/configuration**
- `TEMPLATE = subdirs`: aggregates child example projects.
- `CONFIG += no_docs_target`: disables docs target in this aggregate.
- `SUBDIRS` starts with `corelib`, then conditionally appends module-specific dirs via:
  - `qtHaveModule(dbus|network|testlib|concurrent|sql|widgets|xml|gui)`
  - `qtConfig(opengl|vulkan)` under `gui`.
- Special gate: `!contains(TEMPLATE, "vc.*")` around DBus (`QTBUG-91033` workaround).
- Install rules:
  - `aggregate.files = aggregate/examples.pro`, `aggregate.path = $$[QT_INSTALL_EXAMPLES]`
  - `readme.files = README`, `readme.path = $$[QT_INSTALL_EXAMPLES]`
  - `INSTALLS += aggregate readme`

**Dependencies**
- qmake functions/macros: `qtHaveModule`, `qtConfig`, variable expansion `$$[...]`.
- Module availability and configured Qt features.
- `aggregate/examples.pro` and `README` files for install payload.

**Integration role**
- Legacy/parallel build-system entrypoint ensuring examples are selectable in qmake environments.
- Encodes near-parity logic with CMake file for module/feature-conditioned example inclusion.

**Risks**
- Dual build-system maintenance drift (CMake vs qmake) can cause inconsistent example sets.
- DBus Visual C++ conditional indicates platform/toolchain-specific fragility.
- Install path assumptions depend on `QT_INSTALL_EXAMPLES` correctness.

**Study notes**
- Directly useful for understanding historical qmake packaging/install flow.
- Diff against CMake conditions to detect parity gaps.

