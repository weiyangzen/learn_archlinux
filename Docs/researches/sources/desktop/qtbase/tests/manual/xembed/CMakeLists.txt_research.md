# Research: sources/desktop/qtbase/tests/manual/xembed/CMakeLists.txt

Source group: `group-017400-3ccaa72a3942`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/xembed/CMakeLists.txt`

**Purpose**
- Defines which manual XEmbed test subprojects are built under CMake.

**Important symbols / configuration**
- `if(QT_FEATURE_gtk3)` gates GTK-dependent test coverage.
- `add_subdirectory(gtk-container)` only when GTK3 feature is enabled.
- Always includes:
  - `qt-client-raster`
  - `qt-client-widget`

**Dependencies**
- Build-time feature flag: `QT_FEATURE_gtk3`.
- Implicit dependency on subdirectory-local `CMakeLists.txt` files.

**Integration role**
- Acts as the CMake entry point for manual XEmbed test variants.
- Ensures non-GTK clients are always available; GTK host/container path is optional.

**Risks**
- Feature-gated path can hide regressions in `gtk-container` when CI/dev environments lack GTK3.
- Potential drift risk vs qmake setup if subdir lists or conditions diverge over time.

**Study notes**
- Compare with `xembed.pro` to verify condition parity (`gtk3` + widgets availability).
- Check whether manual test docs mention GTK prerequisites and expected runtime environment.

---

### FILE: `sources/desktop/qtbase/tests/manual/xembed/xembed.pro`

**Purpose**
- qmake subdirs project file for the same manual XEmbed test suite.

**Important symbols / configuration**
- `TEMPLATE = subdirs` (set twice; second is redundant but harmless).
- `QT_FOR_CONFIG += network-private gui-private` and later `+= widgets-private`:
  - pulls private module config knowledge during configure-time checks.
- `SUBDIRS` always includes:
  - `qt-client-raster`
  - `qt-client-widget`
- Conditional add:
  - `qtHaveModule(widgets):qtConfig(gtk3): SUBDIRS += gtk-container`

**Dependencies**
- qmake feature checks:
  - `qtHaveModule(widgets)`
  - `qtConfig(gtk3)`
- Private Qt module config interfaces (`*-private`).

**Integration role**
- Legacy/parallel build-system definition (qmake) matching CMake intent.
- Controls which manual test components are generated in qmake-based workflows.

**Risks**
- Use of private config modules may be more fragile across internal refactors.
- Duplicate `TEMPLATE` line suggests minor maintenance debt.
- Conditional differs in expression style from CMake; parity must be monitored.

**Study notes**
- Validate why `network-private`/`gui-private` are needed here (not visible in CMake snippet).
- Confirm `gtk-container` truly requires both GTK3 and Widgets module (qmake enforces both).

