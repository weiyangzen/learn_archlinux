# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgshellintegration_p.h

Source group: `group-014626-d4ce64ad96bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/CMakeLists.txt`
- **Purpose:** Builds the `QWaylandXdgShellIntegrationPlugin` Wayland shell-integration plugin (`OUTPUT_NAME xdg-shell`).
- **Important symbols/config:** `qt_internal_add_plugin`, `PLUGIN_TYPE wayland-shell-integration`, `qt6_generate_wayland_protocol_client_sources`, optional `QT_FEATURE_xkbcommon` -> `XKB::XKB`.
- **Dependencies:** Qt Core/Gui/GuiPrivate/WaylandClientPrivate, `Wayland::Client`, and generated client code from xdg-decoration/shell/activation/foreign/dialog/toplevel-icon XML protocols.
- **Integration role:** Central build wiring for all xdg-shell wrapper classes and protocol bindings.
- **Risks/study notes:** Protocol XML/version drift directly affects generated ABI/API; plugin metadata file (`xdg-shell.json`) is external and must stay aligned with plugin key.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/main.cpp`
- **Purpose:** Declares plugin entry class and factory for shell integration.
- **Important symbols/config:** `QWaylandXdgShellIntegrationPlugin`, `Q_PLUGIN_METADATA(... FILE "xdg-shell.json")`, `create(...)` returns `new QWaylandXdgShellIntegration`.
- **Dependencies:** Qt plugin system + `QWaylandShellIntegrationPlugin` private interface.
- **Integration role:** Runtime plugin discovery/instantiation bridge.
- **Risks/study notes:** `key`/`paramList` ignored; behavior fixed to xdg-shell integration only.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgactivationv1.cpp`
- **Purpose:** Implements activation protocol wrappers and token request flow.
- **Important symbols/config:** `QWaylandXdgActivationV1`, `requestXdgActivationToken(...)`, `QWaylandXdgActivationTokenV1::done`.
- **Dependencies:** `QWaylandDisplay`, `QWaylandInputDevice`, generated `xdg_activation_v1` bindings.
- **Integration role:** Enables focus/activation handoff through token-based Wayland protocol.
- **Risks/study notes:** Uses `display->lastInputDevice()` for serial seat; null/old input context can weaken activation success on strict compositors.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgactivationv1_p.h`
- **Purpose:** Declares activation/token wrapper types and signal surface.
- **Important symbols/config:** `QWaylandXdgActivationTokenV1` (`done(QString)` signal), `QWaylandXdgActivationV1::requestXdgActivationToken`.
- **Dependencies:** QObject + generated `qwayland-xdg-activation-v1.h`.
- **Integration role:** Public-in-plugin API consumed by `QWaylandXdgSurface`.
- **Risks/study notes:** Lifetime ownership of returned token object is caller-managed.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgdecorationv1.cpp`
- **Purpose:** Implements xdg-decoration manager/toplevel decoration behavior.
- **Important symbols/config:** `QWaylandXdgDecorationManagerV1`, `QWaylandXdgToplevelDecorationV1::requestMode/unsetMode`, configure callback caching `m_pending`.
- **Dependencies:** Generated decoration protocol wrappers.
- **Integration role:** Negotiates server-side/client-side window decorations.
- **Risks/study notes:** Spec requires avoiding repeated mode requests; code tracks and suppresses duplicates.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgdecorationv1_p.h`
- **Purpose:** Decoration wrapper declarations and state fields.
- **Important symbols/config:** `pending()`, `isConfigured()`, internal `m_modeSet/m_configured/m_requested`.
- **Dependencies:** `qwayland-xdg-decoration-unstable-v1.h`.
- **Integration role:** Exposes decoration control API to `QWaylandXdgSurface::Toplevel`.
- **Risks/study notes:** Defaults to client-side mode until compositor configure arrives.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgdialogv1.cpp`
- **Purpose:** Implements xdg-dialog protocol wrappers.
- **Important symbols/config:** `QWaylandXdgDialogWmV1::getDialog`, `QWaylandXdgDialogV1` destructor destroys protocol object.
- **Dependencies:** Generated xdg-dialog protocol classes.
- **Integration role:** Allows marking toplevels modal via dialog protocol.
- **Risks/study notes:** Manual destroy paths; caller must manage created dialog object lifetime.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgdialogv1_p.h`
- **Purpose:** Declares dialog and dialog manager wrappers.
- **Important symbols/config:** `getDialog(xdg_toplevel*)`.
- **Dependencies:** `<qwayland-xdg-dialog-v1.h>`.
- **Integration role:** Interface used from `QWaylandXdgSurface::Toplevel` for modal windows.
- **Risks/study notes:** No extra guards in header; validity depends on compositor support and live toplevel.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgexporterv2.cpp`
- **Purpose:** Implements xdg-foreign exporter wrapper and exported-handle capture.
- **Important symbols/config:** `QWaylandXdgExportedV2::zxdg_exported_v2_handle`, `handle()`, exporter version clamped to 1.
- **Dependencies:** Generated `xdg-foreign-unstable-v2` bindings.
- **Integration role:** Provides external window handle for cross-process linking.
- **Risks/study notes:** Handle availability is async protocol-driven; consumer must call after handle event/roundtrip.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgexporterv2_p.h`
- **Purpose:** Declares exporter/exported wrapper classes.
- **Important symbols/config:** `QString mHandle`, override for `zxdg_exported_v2_handle`.
- **Dependencies:** `qwayland-xdg-foreign-unstable-v2.h`.
- **Integration role:** Internal API used by `QWaylandXdgSurface::externWindowHandle`.
- **Risks/study notes:** Empty handle possible until protocol callback.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgshell.cpp`
- **Purpose:** Core xdg-shell client implementation for toplevels/popups, configure handling, activation, popup positioning, external handles, icon setting, and registry-based feature discovery.
- **Important symbols/config:** `QWaylandXdgSurface` with nested `Toplevel/Popup/Positioner`; `applyConfigure`, `requestActivate`, `createPositioner`, `externWindowHandle`, `handleRegistryGlobal`.
- **Dependencies:** Wayland protocol wrappers, QtWayland display/window/input/screen/cursor/decorations/session manager, Qt GUI/window system interface.
- **Integration role:** Main behavior engine mapping Qt window semantics to Wayland xdg-shell protocol operations.
- **Risks/study notes:** Many async state machines (configure serials, popup reposition tokens, activation tokens). Correct ordering is critical (e.g., decoration destroyed before `xdg_toplevel`; configure ack de-duplication). Parent/input assumptions for popups and activation can fail on edge cases.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgshell_p.h`
- **Purpose:** Declares `QWaylandXdgSurface` and `QWaylandXdgShell` APIs and internal state.
- **Important symbols/config:** surface role methods, activation hooks, popup/toplevel helpers, registry-managed optional protocol managers.
- **Dependencies:** QtWayland shell surface/window internals + decoration/activation headers + C++ smart pointers.
- **Integration role:** Structural contract for the `.cpp` implementation and callers (integration layer).
- **Risks/study notes:** Raw pointers (`m_window`, nested raw `m_toplevel/m_popup`) require strict destruction order already enforced in implementation.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgshellintegration.cpp`
- **Purpose:** Hooks xdg_wm_base integration into Qt Wayland shell integration framework.
- **Important symbols/config:** `QWaylandXdgShellIntegration` constructor active-change lambda, `createShellSurface`, `xdg_wm_base_ping -> pong`.
- **Dependencies:** `QWaylandShellIntegrationTemplate`, `QWaylandDisplay`, `QWaylandWindow`, QWindowSystemInterface.
- **Integration role:** Entry point between generic Wayland platform plugin and xdg-specific surface creation.
- **Risks/study notes:** Explicitly closes invalid tooltip/popup windows when required parent/input preconditions are missing.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgshellintegration_p.h`
- **Purpose:** Declares integration class inheriting both shell template and `xdg_wm_base`.
- **Important symbols/config:** `initialize`, `createShellSurface`, `nativeResourceForWindow`, `xdg_wm_base_ping`.
- **Dependencies:** generated `qwayland-xdg-shell.h`, QtWayland shell integration private API.
- **Integration role:** Type-level bridge enabling protocol callbacks plus factory behavior.
- **Risks/study notes:** `mDisplay` is non-owning; lifecycle tied to higher-level platform runtime.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgtopleveliconv1.cpp`
- **Purpose:** Implements xdg-toplevel-icon manager and icon payload creation via SHM buffers.
- **Important symbols/config:** local `QWaylandXdgToplevelIconV1`, `addPixmap`, manager callbacks `icon_size/done`, `setIcon`.
- **Dependencies:** `QWaylandShmBuffer`, `QPainter`, `QIcon`, generated xdg-toplevel-icon protocol.
- **Integration role:** Sends window icons (name and/or pixel data) to compositor for toplevels.
- **Risks/study notes:** Pixmap extraction may fail per size; fallback logic handles SVG/no-preferred-sizes. Buffer retention in vector is required to keep attached buffers alive.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/qwaylandxdgtopleveliconv1_p.h`
- **Purpose:** Declares toplevel icon manager wrapper.
- **Important symbols/config:** `setIcon(const QIcon&, xdg_toplevel*)`, `mPreferredSizes`, protocol event overrides.
- **Dependencies:** `qwayland-xdg-toplevel-icon-v1.h`, wayland client protocol types.
- **Integration role:** API used by `QWaylandXdgSurface::setIcon`.
- **Risks/study notes:** Preferred-size list is compositor-provided; absent data triggers default path in implementation.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/shellintegration/xdg-shell/xdg-shell.json`
- **Purpose:** Plugin key metadata.
- **Important symbols/config:** `"Keys": ["xdg-shell"]`.
- **Dependencies:** Referenced by `Q_PLUGIN_METADATA` in `main.cpp`.
- **Integration role:** Enables plugin lookup/selection by shell integration key.
- **Risks/study notes:** Key mismatch would break runtime discovery of this integration plugin.

