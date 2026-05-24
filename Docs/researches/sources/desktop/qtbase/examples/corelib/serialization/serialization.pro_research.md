# Research: sources/desktop/qtbase/examples/corelib/serialization/serialization.pro

Source group: `group-013468-4c3eb9ff2326`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/serialization/CMakeLists.txt`

**Purpose**
- Registers which serialization examples are built in the CMake-based Qt build for this directory.

**Important symbols / configuration**
- `if(NOT ANDROID)`: gates out `cbordump`, `convert`, and `savegame` on Android.
- `qt_internal_add_example(<name>)`: Qt internal macro that declares each example target.
- `if(TARGET Qt6::Widgets)`: conditionally enables `streambookmarks` only when Widgets is available.

**Dependencies**
- Build-system dependency on Qt’s internal CMake API (`qt_internal_add_example`).
- Feature dependency on `Qt6::Widgets` for `streambookmarks`.
- Platform condition tied to Android exclusion.

**Integration role**
- Acts as the CMake-side dispatcher for example subprojects under `corelib/serialization`.
- Mirrors feature/platform filtering so CI/package builds include only valid examples per toolchain/module set.

**Risks / caveats**
- Potential drift vs qmake file (`serialization.pro`) if conditions or subdirs are changed in one place only.
- `TARGET Qt6::Widgets` depends on prior package discovery/target creation; misordered or partial Qt configs may silently skip `streambookmarks`.
- Android exclusion may hide regressions in those three examples for mobile-oriented ports.

**Study notes**
- Trace `qt_internal_add_example` definition in Qt build internals to see default target properties/install behavior.
- Compare with neighboring example directories to confirm consistent Android/Widgets gating patterns.

---

## FILE: `sources/desktop/qtbase/examples/corelib/serialization/serialization.pro`

**Purpose**
- qmake project aggregator for the same serialization example set.

**Important symbols / configuration**
- `TEMPLATE = subdirs`: declares a meta-project that builds child directories.
- `SUBDIRS = cbordump convert savegame`: baseline example list.
- `qtHaveModule(widgets) { SUBDIRS += streambookmarks }`: adds Widgets-dependent example when module is present.

**Dependencies**
- qmake function `qtHaveModule(widgets)` for feature detection.
- Subdirectory projects (`cbordump`, `convert`, `savegame`, optional `streambookmarks`) must each provide valid project files.

**Integration role**
- Legacy/parallel build-system entrypoint (qmake) corresponding to the CMake file above.
- Ensures module-aware inclusion of examples in qmake-based workflows.

**Risks / caveats**
- No Android exclusion here, unlike CMake; behavior divergence is possible between build systems.
- Maintaining dual build metadata increases chance of stale or inconsistent example lists.
- If module detection semantics differ (`qtHaveModule` vs `TARGET Qt6::Widgets`), enabled set can differ unexpectedly.

**Study notes**
- Verify whether Android handling is implemented inside individual subprojects for qmake, or if this is a true parity gap.
- For migration analysis, track which CI/jobs still consume `.pro` vs CMake to prioritize consistency fixes.

