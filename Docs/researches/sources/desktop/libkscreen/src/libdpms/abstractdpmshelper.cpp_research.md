# Research: sources/desktop/libkscreen/src/libdpms/abstractdpmshelper.cpp

Source group: `group-011521-0056af1f332f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/libkscreen/src/libdpms/CMakeLists.txt`
- **Purpose:** Builds and installs the `KF6ScreenDpms` shared library plus public headers/export metadata for KF6 consumers.
- **Important symbols/configuration:** `add_library(KF6ScreenDpms SHARED)`, `qt6_generate_wayland_protocol_client_sources(... dpms.xml)`, `generate_export_header(...)`, alias target `KF6::ScreenDpms`, logging category `org.kde.kscreen.dpms`.
- **Dependencies:** Public `Qt::Gui`; private X11 (`XCB::XCB`, `XCB::DPMS`, `XCB::RANDR`) and Wayland (`Qt::WaylandClient`, `Wayland::Client`, `Qt::GuiPrivate`).
- **Integration role:** Central build wiring that ties backend implementations, protocol codegen, install layout, and exported API headers.
- **Risks:** `waylanddpmshelper.cpp` is listed twice in `target_sources`; this can cause redundant compilation behavior or build-system confusion.
- **Study notes:** Header install paths split between `KScreen/KScreenDpms` and `KScreen/kscreendpms`; verify intended casing/namespace conventions for downstream includes.

### `sources/desktop/libkscreen/src/libdpms/abstractdpmshelper.cpp`
- **Purpose:** Minimal implementation file for abstract helper base destructor and Qt MOC inclusion.
- **Important symbols/configuration:** `KScreen::AbstractDpmsHelper::~AbstractDpmsHelper() = default;`, `#include "moc_abstractdpmshelper_p.cpp"`.
- **Dependencies:** Depends on the private header and Qt meta-object build flow.
- **Integration role:** Ensures vtable/destructor definition exists and signals/slots are linkable via MOC.
- **Risks:** None significant in this unit; behavior is defined in header/subclasses.
- **Study notes:** Confirms this base is intentionally lightweight and polymorphic-only.

### `sources/desktop/libkscreen/src/libdpms/abstractdpmshelper_p.h`
- **Purpose:** Defines backend abstraction for DPMS operations and shared state/signals (`supported`, `pending changes`, per-screen mode notifications).
- **Important symbols/configuration:** Pure virtual `trigger(Dpms::Mode, const QList<QScreen*>&)`, signals `supportedChanged`, `modeChanged`, `hasPendingChangesChanged`, state fields `m_supported`, `m_hasPendingChanges`.
- **Dependencies:** Qt `QObject`, `QScreen`, and public enum from `dpms.h`.
- **Integration role:** Contract used by `Dpms` façade; concrete X11/Wayland helpers implement platform behavior.
- **Risks:** API exposes mutable state transitions but no thread-safety guarantees; assumes use on GUI thread.
- **Study notes:** `#include <optional>` appears unused here.

### `sources/desktop/libkscreen/src/libdpms/dpms.cpp`
- **Purpose:** Implements public `KScreen::Dpms` façade and runtime backend selection (X11 vs Wayland).
- **Important symbols/configuration:** Constructor chooses `XcbDpmsHelper` via `QX11Info::isPlatformX11()` or `WaylandDpmsHelper` via `QGuiApplication::platformName().startsWith("wayland")`; forwards helper signals.
- **Dependencies:** `QGuiApplication`, private `qtx11extras_p.h`, backend private headers, logging category.
- **Integration role:** Single entry point consumers use to switch DPMS mode and query support/pending status.
- **Risks:** On non-X11/non-Wayland platforms, code logs + `Q_ASSERT(false)` + `return` without helper; release builds may leave `m_helper` null and later dereferences can crash.
- **Study notes:** SPDX copyright line appears malformed (missing closing `>`).

### `sources/desktop/libkscreen/src/libdpms/dpms.h`
- **Purpose:** Public API for controlling display power modes across screens.
- **Important symbols/configuration:** `enum Mode { On, Standby, Suspend, Off, Toggle }`, Q_PROPERTIES `isSupported`/`hasPendingChanges`, `Q_SCRIPTABLE switchMode(...)`.
- **Dependencies:** Qt `QObject`/`QScreen`, export macro `KSCREENDPMS_EXPORT`.
- **Integration role:** Stable interface layer for apps/scripts; delegates actual work to private helper implementations.
- **Risks:** Public API implies per-screen control, but X11 backend applies globally; behavior divergence is backend-dependent.
- **Study notes:** `switchMode` default empty list means “all screens” via `QGuiApplication::screens()`.

### `sources/desktop/libkscreen/src/libdpms/waylanddpmshelper.cpp`
- **Purpose:** Wayland backend using KDE compositor DPMS protocol (`org_kde_kwin_dpms` + manager extension).
- **Important symbols/configuration:** Internal `Dpms` wrapper class handles protocol events (`supported`, `mode`, `done`), `DpmsManager` tracks per-`QScreen` objects, helper `trigger(...)` maps API mode to protocol mode.
- **Dependencies:** Generated `qwayland-dpms.h`, `QWaylandClientExtensionTemplate`, `QNativeInterface::QWaylandScreen`, Qt GUI/screen APIs.
- **Integration role:** Implements per-screen DPMS control and mode-change emission for Wayland sessions.
- **Risks:** `trigger(Toggle, ...)` sets `hasPendingChanges(true)` then returns early without resetting to false; pending state can stick. Non-toggle path sets pending false immediately, not after async completion, so semantic accuracy is weak.
- **Study notes:** Support detection depends on compositor advertising `DpmsManager`; dynamically tracks screen add/remove.

### `sources/desktop/libkscreen/src/libdpms/waylanddpmshelper_p.h`
- **Purpose:** Declares Wayland helper subclass of `AbstractDpmsHelper`.
- **Important symbols/configuration:** `WaylandDpmsHelper::trigger(...)`, owned raw pointer `DpmsManager *m_dpmsManager`.
- **Dependencies:** Base helper private header and Qt object system.
- **Integration role:** Private boundary between public façade and Wayland protocol implementation details.
- **Risks:** Manual raw-pointer ownership requires constructor/destructor discipline (implemented in `.cpp`).
- **Study notes:** Minimal header keeps protocol types out of public-facing API.

### `sources/desktop/libkscreen/src/libdpms/xcbdpmshelper.cpp`
- **Purpose:** X11 backend implementation using XCB DPMS extension.
- **Important symbols/configuration:** Extension capability probe in ctor, `xcb_dpms_set_timeouts(...,0,0,0)`, `trigger(...)` maps API mode to `xcb_dpms_dpms_mode_t` and calls `xcb_dpms_force_level`.
- **Dependencies:** `QX11Info` connection, `xcb/dpms.h`, Qt GUI app screens, logging.
- **Integration role:** Provides global DPMS control path for X11 sessions.
- **Risks:** If `xcb_dpms_info_reply` fails, function returns after setting pending true and never resets it. Also warns that screen-specific requests are ignored on X11 (global behavior mismatch).
- **Study notes:** Uses `QScopedPointer` with POD deleter for XCB reply ownership safety.

### `sources/desktop/libkscreen/src/libdpms/xcbdpmshelper_p.h`
- **Purpose:** Declares X11 helper subclass interface.
- **Important symbols/configuration:** `XcbDpmsHelper` ctor/dtor and override `trigger(...)`.
- **Dependencies:** Base helper private header, `QScopedPointer` include (not directly used in this header body).
- **Integration role:** Private declaration consumed by `dpms.cpp` for backend dispatch.
- **Risks:** No `Q_OBJECT` here by design (inherits from QObject-based base); signal behavior comes from base class.
- **Study notes:** Header is intentionally thin; all operational logic is in `.cpp`.

