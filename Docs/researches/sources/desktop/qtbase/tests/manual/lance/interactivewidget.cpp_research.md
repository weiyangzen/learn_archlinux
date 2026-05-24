# Research: sources/desktop/qtbase/tests/manual/lance/interactivewidget.cpp

Source group: `group-017211-1ab3d2f648a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/lance/CMakeLists.txt`
- **Purpose:** CMake build definition for the manual `lance` test executable.
- **Important symbols/config:** `qt_internal_add_manual_test(lance)`, `NO_PCH_SOURCES` for `interactivewidget.cpp` (needed because it `#undef`s `QT_NO_FOREACH`), two resource bundles (`icons`, `images`), conditional `qt_internal_extend_target(... Qt::OpenGL)`.
- **Dependencies:** `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::OpenGLWidgets`, `Qt::PrintSupport`, plus shared `paintcommands.*` from `tests/baseline/shared`.
- **Integration role:** Wires the manual tool into Qt’s internal test/manual build and embeds script-support images as Qt resources.
- **Risks:** Heavy reliance on private Qt modules and relative baseline paths; potential drift vs legacy `lance.pro` config.

### `sources/desktop/qtbase/tests/manual/lance/README`
- **Purpose:** Minimal usage note: `lance` edits/runs `.qps` QPainter scripts used by the `lancelot` regression suite.
- **Important symbols/config:** Mentions `lance -help` and script location under `tests/baseline`.
- **Dependencies:** Conceptually depends on `lancelot` script corpus and `PaintCommands` grammar.
- **Integration role:** Human-facing bridge between manual tool and automated painter-regression assets.
- **Study notes:** Helpful starting point, but incomplete versus actual CLI options implemented in `main.cpp`.

### `sources/desktop/qtbase/tests/manual/lance/enum.png`
- **Purpose:** Binary PNG icon asset (enum toolbox icon).
- **Important symbols/config:** Referenced via `:/icons/enum.png`.
- **Dependencies:** Resource embedding through CMake/qrc.
- **Integration role:** UI affordance for enum insertion toolbox.
- **Risks:** Binary asset; no code-level semantics to validate from text dump.

### `sources/desktop/qtbase/tests/manual/lance/icons.qrc`
- **Purpose:** qmake-era resource manifest for local icons.
- **Important symbols/config:** `<qresource prefix="/icons">` with `enum.png`, `tools.png`.
- **Dependencies:** Used by `lance.pro`; functionally overlaps with CMake resource declarations.
- **Integration role:** Ensures icon lookup paths used in UI code resolve (`:/icons/...`).
- **Risks:** Dual build-system maintenance can introduce inconsistent resource lists.

### `sources/desktop/qtbase/tests/manual/lance/interactivewidget.cpp`
- **Purpose:** Implements interactive editor window: script editing, command/enum insertion, run/load/save.
- **Important symbols/config:** `InteractiveWidget`, `OnScreenWidget<QWidget>`, `QToolBox`, `QTextEdit` event filter (`Tab` focus jump, `Ctrl+Enter` run), slots `run/load/save/cmdSelected/enumSelected`.
- **Dependencies:** `PaintCommands::s_commandInfoTable`, `PaintCommands::s_enumsTable`, `PaintCommands::findCommandById`, standard Qt Widgets/IO dialogs.
- **Integration role:** Interactive front-end for manually authoring `.qps` scripts and previewing rendering.
- **Risks:** Apparent bug: enum pages are added to `m_commandsToolBox` instead of `m_enumsToolBox`; toolbox separation likely broken. Uses legacy `foreach`/old SIGNAL-SLOT macros; direct mutation of `OnScreenWidget` internals.

### `sources/desktop/qtbase/tests/manual/lance/interactivewidget.h`
- **Purpose:** Declares `InteractiveWidget` API and UI state.
- **Important symbols/config:** Public slots for execution and file IO; protected `eventFilter`; members for command/enums toolboxes, text editor, onscreen renderer, current filename.
- **Dependencies:** `widgets.h` (`OnScreenWidget` template), `paintcommands.h`, Qt `QMainWindow`.
- **Integration role:** Contract between `main.cpp` interactive mode and widget implementation.
- **Risks:** Includes private header `<private/qmath_p.h>` though not obviously needed here; increases private API coupling.

### `sources/desktop/qtbase/tests/manual/lance/lance.pro`
- **Purpose:** Legacy qmake project file for the same tool.
- **Important symbols/config:** `LANCELOT_DIR = $$[QT_HOST_PREFIX]/tests/baseline/shared`, private Qt modules in `QT += core-private gui-private ...`, resources include both local icons and baseline images.
- **Dependencies:** Installed host test baseline tree; shared `paintcommands.*`.
- **Integration role:** Alternative build path to CMake; useful for older/internal workflows.
- **Risks:** Host-prefix path assumptions can break in nonstandard environments; must stay aligned with CMakeLists.

### `sources/desktop/qtbase/tests/manual/lance/main.cpp`
- **Purpose:** Main executable entry; parses CLI, loads scripts, dispatches painting across many device/output modes.
- **Important symbols/config:** `imageFormats[]`, `printHelp()`, `displayCommands()`, `DeviceType` switching, options like `-widget/-pixmap/-image/-opengl/-pdf/-ps/-grab/-i/-cmp/-scalefactor`.
- **Dependencies:** `PaintCommands`, `OnScreenWidget`, Qt Widgets/Gui/Core/PrintSupport, optional OpenGL and optional custom device hooks.
- **Integration role:** Core runtime engine for both batch rendering verification and interactive mode.
- **Risks:** Manual argument parsing with `atoi/atof` and limited validation; `-ps` and `-pdf` share one code path that always sets PDF output format/file suffix; output filenames use simple string replacement (`.qps` assumptions); many conditional compile paths raise maintenance/test burden.

### `sources/desktop/qtbase/tests/manual/lance/tools.png`
- **Purpose:** Binary PNG icon asset (commands toolbox icon).
- **Important symbols/config:** Referenced via `:/icons/tools.png`.
- **Dependencies:** Resource embedding through CMake/qrc.
- **Integration role:** Visual label for command categories in interactive UI.
- **Risks:** Binary asset only; semantics inferred from filename and resource usage.

### `sources/desktop/qtbase/tests/manual/lance/widgets.h`
- **Purpose:** Defines templated `OnScreenWidget<T>` rendering widget used for multiple device/widget backends.
- **Important symbols/config:** View modes (`Render/Baseline/Difference`), persisted control points via `QSettings("QtProject","lance")`, keyboard actions `1/2/3`, interactive control-point dragging, `paintRenderView()` driving `PaintCommands`.
- **Dependencies:** `paintcommands.h`, Qt painting/event APIs, baseline image naming convention (`<script>_qps.png`).
- **Integration role:** Central visualization component for interactive and on-screen scripted rendering, plus baseline comparison UX.
- **Risks:** `DifferenceView` depends on `m_image`, which is only refreshed in `ImageWidgetType` path, so difference behavior may be invalid for other device types; heavy public mutable state; template mixes many responsibilities (rendering, state persistence, interaction).  
- **Study notes:** To understand rendering correctness, trace `PaintCommands::runCommands()` and `DeviceType` semantics in shared baseline sources.

