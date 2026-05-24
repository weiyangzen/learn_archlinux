# Research: sources/desktop/qtbase/examples/widgets/widgets/calculator/CMakeLists.txt

Source group: `group-013712-d8601c0c2f64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/widgets/widgets/calculator/CMakeLists.txt`
- **Purpose:** CMake build/install/deploy definition for the Qt Widgets calculator example.
- **Important symbols/configuration:** `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(calculator ...)`, bundle flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Qt6 `Core`, `Gui`, `Widgets`; CMake 3.16+; Qt CMake API helpers (`qt_standard_project_setup`, deploy script generation).
- **Integration role:** Primary modern build path for this sample; packages runtime artifacts and optional deployment script.
- **Risks:** Deploy script uses `NO_UNSUPPORTED_PLATFORM_ERROR`, so unsupported platforms won’t hard-fail at configure-time; install destinations depend on GNUInstallDirs vars being available from Qt/CMake setup.
- **Study notes:** Compare with `calculator.pro` to understand Qt’s qmake-to-CMake transition and equivalent target/install semantics.

### `sources/desktop/qtbase/examples/widgets/widgets/calculator/button.cpp`
- **Purpose:** Implements a custom calculator button widget with adjusted sizing.
- **Important symbols/configuration:** `Button::Button(...)` sets expanding horizontal policy and text; `sizeHint()` increases height and enforces near-square sizing via `qMax(width,height)`.
- **Dependencies:** Inherits `QToolButton`; uses `QSizePolicy`, `QSize`, `qMax`.
- **Integration role:** Gives calculator keys a consistent, touch-friendly visual footprint.
- **Risks:** Hardcoded `+20` height tweak is style/font-dependent; can look uneven across themes/DPI.
- **Study notes:** Good micro-example of overriding `sizeHint()` to influence grid layout behavior.

### `sources/desktop/qtbase/examples/widgets/widgets/calculator/button.h`
- **Purpose:** Declares the `Button` subclass used for calculator keys.
- **Important symbols/configuration:** `Q_OBJECT`, explicit ctor with text/parent, `QSize sizeHint() const override`.
- **Dependencies:** `QToolButton` and Qt meta-object system.
- **Integration role:** Interface boundary for button customization used by `Calculator::createButton`.
- **Risks:** None significant; minimal class surface.
- **Study notes:** Template-friendly signal hookup in `calculator.cpp` relies on this class exposing standard `clicked()` from `QToolButton`.

### `sources/desktop/qtbase/examples/widgets/widgets/calculator/calculator.cpp`
- **Purpose:** Full UI assembly and calculator state machine/event handling.
- **Important symbols/configuration:**  
  - State: `sumInMemory`, `sumSoFar`, `factorSoFar`, `pendingAdditiveOperator`, `pendingMultiplicativeOperator`, `waitingForOperand`.  
  - UI: `QLineEdit *display`, `QGridLayout`, `digitButtons[10]`, `createButton(...)` helper template.  
  - Ops: `digitClicked`, unary/additive/multiplicative handlers, `equalClicked`, memory ops, `calculate`, `abortOperation`.
- **Dependencies:** `Button`, `QLineEdit`, `QGridLayout`, `QtMath`/`std::sqrt`/`std::pow`, QObject signal/slot plumbing.
- **Integration role:** Core behavior module; maps button clicks to arithmetic with precedence (`*`/`÷` resolved before `+`/`-`) and memory register semantics.
- **Risks:**  
  - Operator matching is text-based (`QString` compare), including UTF-8 escaped glyphs for `× ÷ ± ²`; localization or text changes can break logic if labels diverge from expected tokens.  
  - Numeric precision is `double`-based (floating-point rounding expected).  
  - Error UI sentinel `"####"` is display-only; no typed error state object.
- **Study notes:** This is a compact example of event-driven stateful UI without expression parsing; precedence is implemented by two accumulators plus pending-op strings.

### `sources/desktop/qtbase/examples/widgets/widgets/calculator/calculator.h`
- **Purpose:** Declares `Calculator` widget API, slots, helpers, and internal arithmetic/UI state.
- **Important symbols/configuration:** slot set for all key actions, templated `createButton`, `calculate(...)`, `abortOperation`, `NumDigitButtons = 10`.
- **Dependencies:** `QWidget`, forward-declared `QLineEdit`, external `Button` class.
- **Integration role:** Contract tying Qt meta-object slots to implementation in `calculator.cpp`.
- **Risks:** Private state is tightly coupled to click-flow ordering; behavior changes require careful invariant checks (`waitingForOperand`, pending operators).
- **Study notes:** Good reference for organizing Qt widget logic with private slots and minimal public API.

### `sources/desktop/qtbase/examples/widgets/widgets/calculator/calculator.pro`
- **Purpose:** Legacy qmake project file for the same example.
- **Important symbols/configuration:** `QT += widgets`, `HEADERS`, `SOURCES`, install target under `$$[QT_INSTALL_EXAMPLES]/widgets/widgets/calculator`.
- **Dependencies:** qmake toolchain and Qt Widgets module.
- **Integration role:** Backward-compatible/legacy build path alongside CMake.
- **Risks:** Dual build definitions (`.pro` + `CMakeLists.txt`) can drift if one is updated without the other.
- **Study notes:** Useful for migration mapping: qmake module list/source list/install target vs CMake equivalents.

### `sources/desktop/qtbase/examples/widgets/widgets/calculator/main.cpp`
- **Purpose:** Application entry point.
- **Important symbols/configuration:** `QApplication app(argc, argv);`, stack-allocated `Calculator calc;`, `calc.show();`, `return app.exec();`.
- **Dependencies:** Qt event loop and `Calculator` widget class.
- **Integration role:** Boots the widget demo and hands control to Qt’s main loop.
- **Risks:** None notable; standard Qt GUI bootstrap.
- **Study notes:** Canonical minimal Qt Widgets `main` pattern.

