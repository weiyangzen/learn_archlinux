# Research: sources/desktop/qtbase/src/printsupport/qt_cmdline.cmake

Source group: `group-014672-b0e46b2b5f0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/printsupport/CMakeLists.txt`

**Purpose**  
Build definition for Qt `PrintSupport` module: core print APIs, platform backends, optional UI/dialog layers, resources, docs, and platform-specific permissions.

**Important symbols/configuration**  
- `qt_internal_add_module(PrintSupport ...)` defines module sources, plugin type (`printsupport`), compile-time hardening defines, include dirs, and public/private link interfaces.
- Feature-gated source inclusion via `qt_internal_extend_target(... CONDITION QT_FEATURE_...)`:
  - `printer` core is always in base sources.
  - `printpreviewwidget`, `printdialog`, `printpreviewdialog`, `cups`, `cupsjobwidget` selectively add code/UI.
- Platform scopes:
  - `MACOS`: Cocoa print engine/device/support + App Services/AppKit + CUPS.
  - `WIN32`: Win print engine/device/support + `gdi32/user32/comdlg32/winspool`.
  - `UNIX AND NOT APPLE`: CUPS-related unix dialogs/widgets.
- Resource packaging (`qt_internal_add_resource`) for print/preview dialog icons.
- Special build toggles:
  - Disable `UNITY_BUILD` on Windows target (static plugin link issues).
  - Exclude unix dialog source from unity build due to CUPS header clashes.
  - `OHOS` permission injection: `ohos.permission.PRINT`.

**Dependencies**  
- Core Qt internals/public libs: `Qt::Core/Gui/Widgets` + private counterparts.
- External: `Cups::Cups` (conditional), macOS frameworks, Win32 system libs.
- Build system utilities/macros from Qt’s internal CMake API.

**Integration role**  
Bridges `configure.cmake` feature decisions to actual compilation/link/resource composition. It is the operational map from feature flags to concrete backend/UI artifacts.

**Risks / edge cases**  
- Feature/platform matrix complexity can create dead combinations (enabled feature but missing backend path).
- CUPS include/link behavior is split across target extension + explicit include-dir recording; easy to regress if refactored.
- Unity build exclusions indicate known ODR/header conflict sensitivity.
- Resource path/prefix mismatches would break runtime icon loading silently.

**Study notes**  
Trace from `QT_FEATURE_*` conditions here back to `configure.cmake` conditions to understand when each class family exists at compile time.

---

## FILE: `sources/desktop/qtbase/src/printsupport/REUSE.toml`

**Purpose**  
REUSE license metadata overrides for files in `printsupport` that cannot rely on uniform SPDX headers (UI files, images, docs, snippets, JSON).

**Important symbols/configuration**  
- `version = 1`.
- `[[annotations]]` blocks define path globs, precedence, copyright, and SPDX.
- Distinct licenses by artifact type:
  - UI/PNG assets: commercial/LGPL/GPL tri-license expression.
  - Docs: commercial or `GFDL-1.3-no-invariants-only`.
  - JSON: `BSD-3-Clause`.
  - `doc/snippets/**`: commercial or BSD-3.

**Dependencies**  
- REUSE tooling/license scanners in CI/release compliance flows.

**Integration role**  
Ensures legal/compliance correctness for non-code assets in this module, complementing source file SPDX headers.

**Risks / edge cases**  
- Glob coverage gaps can leave files unannotated.
- Overlapping patterns rely on `precedence = "closest"`; moving files can unintentionally change effective license annotation.

**Study notes**  
When adding new UI/images/docs, verify glob coverage and intended license bucket before merge.

---

## FILE: `sources/desktop/qtbase/src/printsupport/configure.cmake`

**Purpose**  
Declares dependency discovery and feature graph for `PrintSupport`, producing `QT_FEATURE_*` toggles consumed by build logic and compile definitions.

**Important symbols/configuration**  
- `qt_find_package(Cups ...)` with optional marking on non-Apple shared builds.
- Feature declarations:
  - `cups`, `cupsjobwidget`, `cupspassworddialog`, `printer`, `printpreviewwidget`, `printdialog`, `printpreviewdialog`.
- Compile-time negation macros:
  - `QT_NO_CUPS`, `QT_NO_CUPSJOBWIDGET`, `QT_NO_PRINTER`, `QT_NO_PRINTPREVIEWWIDGET`, `QT_NO_PRINTDIALOG`, `QT_NO_PRINTPREVIEWDIALOG`.
- Summary reporting hooks:
  - `qt_configure_add_summary_section/entry/end_summary_section`.

**Dependencies**  
- Upstream Qt feature flags (`QT_FEATURE_*` from Core/Gui/Widgets/PDF/etc.).
- External CUPS detection (`Cups_FOUND`).

**Integration role**  
Authoritative feature gate layer: determines whether code in `CMakeLists.txt` is included and which API surfaces are available to consumers.

**Risks / edge cases**  
- Long boolean condition chains can drift from real source-level needs.
- `cups` optional/shared-build logic may vary behavior by packaging mode (static vs shared), affecting distro expectations.
- Private feature (`cupspassworddialog`) is easy to overlook but may affect internal widget code paths.

**Study notes**  
Map each `qt_feature()` to matching `CONDITION QT_FEATURE_*` blocks in module CMake for end-to-end visibility from configure to compiled units.

---

## FILE: `sources/desktop/qtbase/src/printsupport/qt_cmdline.cmake`

**Purpose**  
Exposes command-line configure option for CUPS feature toggling.

**Important symbols/configuration**  
- `qt_commandline_option(cups TYPE boolean)`.

**Dependencies**  
- Qt configure command-line parsing framework.
- `configure.cmake` feature `cups` resolution logic.

**Integration role**  
User/build-system entry point to force/disable CUPS support during configuration, feeding into `QT_FEATURE_cups`.

**Risks / edge cases**  
- Single-option surface here means most behavior remains implicit in feature conditions; users may expect stronger override semantics than actual dependency checks allow.

**Study notes**  
Check how this option maps to auto-detection override precedence in Qt’s global configure pipeline when troubleshooting unexpected CUPS state.

