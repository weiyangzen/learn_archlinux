# Research: sources/desktop/qtbase/tests/manual/highdpi/dprgadget/CMakeLists.txt

Source group: `group-017192-81b932b3a331`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

**[CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/highdpi/dprgadget/CMakeLists.txt)**
- **Purpose:** Defines `dprgadget` as a Qt manual test binary for High-DPI diagnostics.
- **Important symbols/configuration:** `qt_internal_add_manual_test(dprgadget)` with `main.cpp`; links `Qt::Gui`, `Qt::Widgets`, and private `Qt::GuiPrivate`.
- **Dependencies:** Uses Qt internal test infra (`Qt6BuildInternals`, `STANDALONE_TEST`) when not building inside full Qt tree.
- **Integration role:** Bridges standalone/manual test builds and in-tree Qt test builds with one CMake entrypoint.
- **Risks:** Private module dependency (`Qt::GuiPrivate`) can break across Qt internals changes; build path depends on internal CMake APIs not meant for external stability.
- **Study notes:** This file is minimal and delegates most behavior to Qt’s internal test macros.

**[dprgadget.pro](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/highdpi/dprgadget/dprgadget.pro)**
- **Purpose:** qmake project file equivalent for the same manual utility.
- **Important symbols/configuration:** `CONFIG += console`, `SOURCES += main.cpp`, `QT += widgets gui_private`.
- **Dependencies:** Requires Widgets plus private GUI module in qmake world.
- **Integration role:** Legacy/alternate build system support alongside CMake.
- **Risks:** Same private API fragility (`gui_private`); potential drift if CMake and qmake files are not kept aligned.
- **Study notes:** Useful for tracking dual-build-system maintenance in older Qt test infrastructure.

**[main.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/manual/highdpi/dprgadget/main.cpp)**
- **Purpose:** Interactive High-DPI inspection widget showing effective DPR and contributing inputs (window/screen DPI, native sizes, internal scale factor, selected env vars).
- **Important symbols/configuration:**
- `DprGadget : QWidget` constructs diagnostic UI and updates live values.
- Global env flags: `g_qtScaleFactor`, `g_qtUsePhysicalDpi`, `g_qtFontDpi`, `g_qtScaleFactorRoundingPolicy`, `g_qtHighDpiDownscale`, `g_displayEvents`.
- High-DPI defaults in `main()`: `Qt::AA_EnableHighDpiScaling` and rounding policy `PassThrough`.
- Uses `QHighDpiScaling::factor(windowHandle())` (private API) and QPA handles (`QPlatformWindow`, `QPlatformScreen`) for native metrics.
- **Dependencies:** Public Qt Widgets/Gui/Core plus private headers (`qhighdpiscaling_p.h`, `qplatformscreen.h`, `qplatformwindow.h`).
- **Integration role:** Manual debugging aid for developers validating DPR behavior across screens, scaling policies, and environment-variable overrides.
- **Risks:**
- UI updates inside `paintEvent()` are intentionally non-idiomatic and may hide repaint/order issues.
- Direct use of `windowHandle()->handle()`/screen handles assumes availability; potential null/ordering hazards during lifecycle transitions.
- Typo-level inconsistencies (`plarformDprLabel`, “eviornment”, mixed label capitalization) reduce clarity but not core behavior.
- Event-display path is effectively disabled (`g_displayEvents` never set true in this file).
- **Study notes:** This is a focused “what DPR is being used now and why” tool, not a full configuration dump (contrast with `qtdiag` per file comment).

