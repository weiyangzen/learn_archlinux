# Research: sources/desktop/kwin/tests/pip/pipshellsurface.cpp

Source group: `group-011464-c0cf4e1d582e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/tests/pip/.gitignore`
- **Purpose:** Keeps local build artifacts out of source control for this test app.
- **Important config:** Ignores `build/` and `compile_commands.json`.
- **Dependencies:** None.
- **Integration role:** Supports clean repo state for iterative CMake-based local development.
- **Risks:** Minimal; standard ignores.
- **Study notes:** Confirms this test is expected to be built out-of-tree.

## `sources/desktop/kwin/tests/pip/CMakeLists.txt`
- **Purpose:** Defines build for `piptest`, a Qt/Wayland PiP demo client.
- **Important symbols/configuration:**
  - C++23, C99; `cmake_minimum_required(3.20)`.
  - Requires `ECM 6.0.0`, Qt6 (`Core`, `Gui`, `Widgets`, `WaylandClientPrivate`), `Wayland` client, and `WaylandProtocols`.
  - Generates Wayland client protocol code from:
    - local `xx-pip-v1.xml`
    - upstream `xdg-shell.xml`
    - core `wayland.xml`
  - Optional compile flag: `-Wno-unused-parameter`.
- **Dependencies:** KDE ECM modules, Qt private Wayland client APIs, Wayland protocol XML toolchain.
- **Integration role:** Connects local test source with compositor protocol definitions and generated bindings.
- **Risks:**
  - Uses `Qt::WaylandClientPrivate` (private API; version-fragile).
  - Hard dependency on custom `xx-pip-v1` protocol XML path.
- **Study notes:** Protocol codegen is central; this is not a pure QWidget demo, it explicitly exercises custom Wayland shell behavior.

## `sources/desktop/kwin/tests/pip/README.md`
- **Purpose:** Minimal operator instructions for build/run.
- **Important config:** Requires compositor env var `KWIN_WAYLAND_SUPPORT_XX_PIP_V1=1` when launching `kwin_wayland`.
- **Dependencies:** Assumes matching KWin build that supports `xx-pip-v1`.
- **Integration role:** Documents runtime contract between test client and compositor feature gate.
- **Risks:** If env var/protocol support is missing, runtime fails (as code also enforces via `qFatal`).
- **Study notes:** The demo is explicitly tied to experimental/non-default compositor capability.

## `sources/desktop/kwin/tests/pip/main.cpp`
- **Purpose:** Entry point creating `QApplication` and top-level `Window`.
- **Important symbols/configuration:** `Window w; w.show(); return app.exec();`.
- **Dependencies:** Qt Widgets event loop; local `window.h`.
- **Integration role:** Boots UI and indirectly triggers PiP shell integration through child widgets.
- **Risks:** None beyond normal Qt app startup.
- **Study notes:** No CLI/options; behavior is entirely code-driven.

## `sources/desktop/kwin/tests/pip/pip.cpp`
- **Purpose:** Implements PiP UI elements (`PipPin`, `Media`, `PipResizeHandle`, `Pip`) and user interaction.
- **Important symbols/configuration:**
  - `PipPin`: hover-opacity toggle + `clicked()` signal + pin/unpin label.
  - `Media`: owns `std::unique_ptr<Pip>`, toggles PiP visibility via pin button.
  - `PipResizeHandle`: calls `window()->windowHandle()->startSystemResize(m_edges)`.
  - `Pip`: creates 8 resize handles, close button, and assigns Wayland PiP role via `PipShellIntegration::assignPipRole(windowHandle())`.
  - Emits `unpinned()` on `showEvent`, `pinned()` on `hideEvent`.
- **Dependencies:** Qt Widgets painting/events, QWindow system move/resize APIs, local `pipshellsurface.h`.
- **Integration role:** Client-side UX and window-control surface for compositor-managed PiP behavior.
- **Risks:**
  - Likely bug: `m_bottomRightResizeHandle` uses `Qt::BottomEdge | Qt::BottomEdge` (duplicate) instead of including `Qt::RightEdge`.
  - Potential null assumptions around `windowHandle()` during event timing.
  - Manual geometry/layout math may allow negative sizes at very small window dimensions.
- **Study notes:** Signal naming is semantic to “main media pinned/unpinned,” not strictly widget visibility naming.

## `sources/desktop/kwin/tests/pip/pip.h`
- **Purpose:** Declares PiP-related widget classes and signals/events.
- **Important symbols/configuration:**
  - `PipResizeHandle(Qt::Edges)`
  - `Pip` with `pinned()`/`unpinned()` signals and overridden input/paint/show/hide events.
  - `PipPin` state flags (`m_pinned`, `m_hovered`).
  - `Media` containing `std::unique_ptr<Pip>` and `PipPin*`.
- **Dependencies:** Qt Widgets types; C++ `std::unique_ptr`.
- **Integration role:** Public contract for local UI module used by `window.cpp`.
- **Risks:**
  - Declares `Media::layout()` but implementation is not present in provided sources (likely dead declaration).
- **Study notes:** Ownership model is mixed raw pointers + `unique_ptr`, but parent-child Qt ownership covers raw-widget lifetimes.

## `sources/desktop/kwin/tests/pip/pipshellsurface.cpp`
- **Purpose:** Implements custom Wayland shell integration to bind QWidget window to `xx-pip-v1` role layered on `xdg_surface`.
- **Important symbols/configuration:**
  - `XdgWmBase` and `XXPipShell` are `QWaylandClientExtensionTemplate` wrappers that `qFatal` if unsupported.
  - `PipShellIntegration::assignPipRole(QWindow*)` injects custom shell integration into `QWaylandWindow`.
  - `createShellSurface()` creates both `xdg_surface` and `xx_pip_v1`, returning `PipShellSurface`.
  - `PipShellSurface` handles configure/ack, apply size, move/resize requests, and close events.
- **Dependencies:** QtWayland private APIs (`qwaylandshellintegration_p.h`, `qwaylandwindow_p.h`, input device private API), generated protocol wrappers.
- **Integration role:** Core bridge between Qt windowing and KWin custom PiP protocol behavior.
- **Risks:**
  - Heavy reliance on private QtWayland internals; brittle across Qt updates.
  - Hard-fail (`qFatal`) on protocol absence; no graceful fallback path.
  - `xx_pip_v1_configure_bounds` ignored; bounds hints currently unused.
- **Study notes:** Move/resize only allowed after initial configure (`m_configured` gate), matching Wayland configure lifecycle expectations.

## `sources/desktop/kwin/tests/pip/pipshellsurface.h`
- **Purpose:** Declares protocol extension wrappers, shell integration class, and PiP shell surface adapter.
- **Important symbols/configuration:**
  - `XdgWmBase`, `XXPipShell` extension classes.
  - `PipShellIntegration` overrides `initialize()` and `createShellSurface()`, plus static `assignPipRole`.
  - `PipShellSurface` overrides exposure/configure/window-geometry/move/resize and protocol callbacks.
- **Dependencies:** QtWayland client extension + private shell/window headers; generated `qwayland-xdg-shell.h` and `qwayland-xx-pip-v1.h`.
- **Integration role:** Type/interface layer consumed by `pip.cpp` to activate compositor PiP role.
- **Risks:** ABI/API stability risk due to private Qt headers and generated protocol bindings.
- **Study notes:** This file defines the test’s key abstraction seam between generic Qt widgets and protocol-specific shell semantics.

## `sources/desktop/kwin/tests/pip/window.cpp`
- **Purpose:** Implements top-level demo window and instantiates `Media`.
- **Important symbols/configuration:** Fixed initial sizes/positions: window `800x600`, media at `(100,100)` size `400x300`.
- **Dependencies:** local `window.h`, `pip.h`.
- **Integration role:** Hosts the media area from which PiP behavior is triggered.
- **Risks:** Static geometry only; no responsive layout management.
- **Study notes:** Simple container; behavior complexity lives in child widgets.

## `sources/desktop/kwin/tests/pip/window.h`
- **Purpose:** Declares `Window` QWidget wrapper with a `Media` child pointer.
- **Important symbols/configuration:** `class Media;` forward declaration; `Media *m_media`.
- **Dependencies:** Qt `QWidget`.
- **Integration role:** Entry UI type used by `main.cpp`.
- **Risks:** Minimal; lifecycle handled via Qt parent ownership.
- **Study notes:** Keeps interface intentionally thin for test/demo focus.

