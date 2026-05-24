# Research: sources/desktop/qtbase/examples/widgets/desktop/screenshot/CMakeLists.txt

Source group: `group-013596-088b465fb2bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/desktop/screenshot/CMakeLists.txt`
**Purpose**
Build/install definition for the Qt Widgets screenshot example using CMake.

**Important symbols/configuration**
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`: hard dependency set.
- `qt_add_executable(screenshot ...)`: target sources are `main.cpp`, `screenshot.cpp`, `screenshot.h`.
- `WIN32_EXECUTABLE TRUE`, `MACOSX_BUNDLE TRUE`: platform app packaging behavior.
- `qt_generate_deploy_app_script(... NO_UNSUPPORTED_PLATFORM_ERROR)`: generates deploy script without failing on unsupported platforms.

**Dependencies**
- CMake >= 3.16.
- Qt6 modules: Core, Gui, Widgets.
- Qt CMake helper APIs (`qt_standard_project_setup`, deploy script generator).

**Integration role**
- Primary modern build path for this example.
- Installs executable/bundle and runtime/library artifacts with standard GNU dirs.

**Risks**
- Dual build system exists (`.pro` also present); possible drift between qmake and CMake behavior.
- Deployment script behavior is platform-sensitive; silent skip possible due to `NO_UNSUPPORTED_PLATFORM_ERROR`.

**Study notes**
- Compare with neighboring Qt examples to see standard Qt6 CMake migration patterns.
- Check packaging/install differences vs qmake path when validating example distribution.

---

### FILE: `sources/desktop/qtbase/examples/widgets/desktop/screenshot/main.cpp`
**Purpose**
Entry point creating `QApplication`, instantiating `Screenshot` widget, positioning it, and starting event loop.

**Important symbols/configuration**
- `QApplication app(argc, argv);`
- `Screenshot screenshot;`
- `screenshot.move(screenshot.screen()->availableGeometry().topLeft() + QPoint(20, 20));`
- `return app.exec();`

**Dependencies**
- Qt Widgets app runtime (`QApplication`), screen geometry APIs (`QScreen`).
- Local class `Screenshot` from `screenshot.h`.

**Integration role**
- Wires UI object lifecycle and initial placement onto current screen work area.

**Risks**
- Uses `screen()` from widget before show; behavior depends on Qt’s screen association defaults (generally valid, but multi-screen edge cases may differ).

**Study notes**
- Good minimal template for QWidget app startup + safe top-left offset positioning.

---

### FILE: `sources/desktop/qtbase/examples/widgets/desktop/screenshot/screenshot.cpp`
**Purpose**
Implements screenshot tool UI and behavior: delayed capture, optional self-hide, preview scaling, and save-to-file.

**Important symbols/configuration**
- Constructor builds layout and controls:
  - `QLabel` preview (`screenshotLabel`)
  - Delay `QSpinBox` (`0..60`, suffix `" s"`)
  - `QCheckBox` “Hide This Window”
  - Buttons: New Screenshot / Save Screenshot / Quit (`Ctrl+Q`)
- Capture flow:
  - `newScreenshot()` hides window optionally, disables capture button, uses `QTimer::singleShot`.
  - `shootScreen()` beeps when delayed, captures full screen via `screen()->grabWindow(0)`, re-enables button, restores window if hidden.
- Save flow:
  - `saveScreenshot()` defaults to PNG, starts in Pictures location or current dir.
  - MIME filters built from `QImageWriter::supportedMimeTypes()`.
  - On save failure, warns with `QMessageBox`.
- Resize handling:
  - `resizeEvent()` triggers re-render only when scaled size changes.
  - `updateScreenshotLabel()` handles null pixmap error text and smooth scaled preview.
- Option coupling:
  - `updateCheckBox()` disables and unchecks hide-window when delay is zero.

**Dependencies**
- Broad Qt Widgets stack (`QLabel`, `QPushButton`, `QFileDialog`, layouts, etc.).
- Qt GUI/image APIs (`QPixmap`, `QImageWriter`), timing (`QTimer`), filesystem/path APIs (`QDir`, `QStandardPaths`).

**Integration role**
- Core feature logic of the example; demonstrates idiomatic Qt signal/slot wiring and desktop capture UX.

**Risks**
- `screen()->grabWindow(0)` behavior can vary by OS/security model (permissions or compositor restrictions may cause null captures).
- Captures only one screen (the widget’s associated screen), not a stitched multi-monitor image.
- Potential deprecated API warning risk in newer Qt for `QLabel::pixmap()` usage style, depending on Qt version/settings.
- Delay/beep UX assumptions may not match silent environments.

**Study notes**
- Useful reference for:
  - Deferred actions with `QTimer::singleShot`.
  - User-safe save dialog setup with MIME filtering/default suffix.
  - Resize-aware preview refresh to avoid unnecessary scaling work.

---

### FILE: `sources/desktop/qtbase/examples/widgets/desktop/screenshot/screenshot.h`
**Purpose**
Declares `Screenshot` QWidget class, public constructor, override, slots, and UI state members.

**Important symbols/configuration**
- `class Screenshot : public QWidget` with `Q_OBJECT`.
- Protected override: `void resizeEvent(QResizeEvent *event)`.
- Private slots: `newScreenshot`, `saveScreenshot`, `shootScreen`, `updateCheckBox`.
- Internal state:
  - `QPixmap originalPixmap`
  - UI pointers: label, spinbox, checkbox, action buttons.
- Forward declarations reduce include weight.

**Dependencies**
- Direct includes: `QWidget`, `QPixmap`.
- Qt meta-object system required (`Q_OBJECT`) for slots/signals mechanism.

**Integration role**
- Defines widget interface/contract used by `main.cpp` and implemented in `screenshot.cpp`.

**Risks**
- Raw pointer members rely on Qt parent ownership; safe in this pattern, but non-Qt readers may misread as leak-prone.

**Study notes**
- Clean example of minimal header surface with forward declarations and Qt object ownership model.

---

### FILE: `sources/desktop/qtbase/examples/widgets/desktop/screenshot/screenshot.pro`
**Purpose**
Legacy qmake project definition for the same screenshot example.

**Important symbols/configuration**
- `QT += widgets`
- `requires(qtConfig(filedialog))`: build gate requiring file dialog feature.
- Sources/headers list mirrors CMake target files.
- Install target path under `$$[QT_INSTALL_EXAMPLES]/widgets/desktop/screenshot`.

**Dependencies**
- qmake toolchain and Qt Widgets module.
- Qt configured with `filedialog` feature enabled.

**Integration role**
- Backward-compatible build path for environments still using qmake.
- Ensures example install into Qt examples tree.

**Risks**
- Potential divergence from CMake config over time (features, install semantics, deploy behavior).

**Study notes**
- Presence of both `CMakeLists.txt` and `.pro` indicates transitional dual-build support in Qt examples; useful for migration comparison.

