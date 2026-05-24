# Research: sources/desktop/qtbase/src/plugins/platforminputcontexts/compose/qcomposeplatforminputcontextmain.cpp

Source group: `group-014547-42edeed551a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/compose/CMakeLists.txt`
- **Purpose:** Builds the `QComposePlatformInputContextPlugin` Qt platform input context plugin.
- **Important config/symbols:**
  - `qt_internal_add_plugin(... PLUGIN_TYPE platforminputcontexts ...)`
  - `OUTPUT_NAME composeplatforminputcontextplugin`
  - `DEFAULT_IF FALSE` (not auto-selected by default)
  - Links against `Qt::Core`, `Qt::Gui`, private Qt libs, and `XKB::XKB`.
- **Dependencies:** `xkbcommon` via `qt_find_package(XKB MODULE)`. Also queries `x11` prefix via `pkg_get_variable(PKG_X11_PREFIX x11 prefix)`.
- **Integration role:** Registers a loadable platform input context backend in Qt’s plugin system.
- **Risks:** `PKG_X11_PREFIX` appears unused in this file snippet (possible dead/stale config).
- **Study notes:** Confirm where plugin selection is decided (`QT_IM_MODULE`/platform defaults) since `DEFAULT_IF FALSE`.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/compose/compose.json`
- **Purpose:** Plugin metadata keys used for lookup/selection.
- **Important config:** `"Keys": ["compose", "xim"]`.
- **Dependencies:** Consumed by `Q_PLUGIN_METADATA` in plugin entrypoint.
- **Integration role:** Enables selecting this backend via either `compose` or compatibility alias `xim`.
- **Risks:** Key naming controls runtime discoverability; accidental changes break module selection.
- **Study notes:** Match these keys with factory `create()` logic and deployment docs.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/compose/qcomposeplatforminputcontext.cpp`
- **Purpose:** Implements compose-sequence handling using xkbcommon compose APIs and commits composed text to focused object.
- **Important symbols/flow:**
  - Logging: `lcXkbCompose`.
  - Lazy init: `ensureInitialized()` only on first relevant keypress.
  - Locale resolution order: `LC_ALL` → `LC_CTYPE` → `LANG` → `"C"`.
  - Compose objects: `m_composeTable`, `m_composeState`.
  - Event path: `filterEvent()` feeds `nativeVirtualKey()` into `xkb_compose_state_feed()`, then handles statuses:
    - `COMPOSING` consume event
    - `CANCELLED` reset + pass through
    - `COMPOSED` commit UTF-8 text via `QInputMethodEvent`
    - `NOTHING` pass through
- **Dependencies:** Qt Core/Gui + `xkbcommon-compose`; depends on external xkb context set beforehand.
- **Integration role:** Runtime engine for key composition in Qt text input pipeline.
- **Risks:**
  - If `setXkbContext()` is never called, plugin remains non-functional (warns and returns).
  - Locale/env-driven behavior can vary across environments.
  - Uses `nativeVirtualKey()`; platform keycode mapping correctness is critical.
  - Sends event to cached/current focus object; focus timing issues can drop commits.
- **Study notes:** Trace caller of `setXkbContext()` (not in this file) and verify lifecycle/thread assumptions for xkb context ownership.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/compose/qcomposeplatforminputcontext.h`
- **Purpose:** Declares `QComposeInputContext` class (Qt platform input context implementation).
- **Important symbols:**
  - Overrides: `isValid`, `setFocusObject`, `reset`, `update`, `filterEvent`.
  - `Q_INVOKABLE setXkbContext(xkb_context*)` for external wiring (`QXkbCommon::setXkbContext()` per comment).
  - State members: initialization flag, compose table/state, focus object, xkb context pointer.
- **Dependencies:** `qplatforminputcontext.h`, `xkbcommon-compose.h`, Qt logging.
- **Integration role:** Defines contract used by plugin factory and Qt input method framework.
- **Risks:** Raw pointers for xkb context/focus object rely on external lifetime discipline.
- **Study notes:** `Q_DECLARE_OPAQUE_POINTER(xkb_context *)` indicates meta-object exposure without full type info; relevant for invocation plumbing.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/compose/qcomposeplatforminputcontextmain.cpp`
- **Purpose:** Plugin entrypoint/factory for creating `QComposeInputContext`.
- **Important symbols:**
  - `QComposePlatformInputContextPlugin : QPlatformInputContextPlugin`
  - `Q_PLUGIN_METADATA(... FILE "compose.json")`
  - `create(const QString &system, const QStringList &paramList)`
- **Dependencies:** Qt plugin/QPA internals, `compose.json`, `QComposeInputContext`.
- **Integration role:** Bridges Qt plugin loader key (`compose`/`xim`) to runtime object instantiation.
- **Risks:**
  - `create()` uses `system.compare(system, "compose"... )` / `"xim"` style that is valid but non-idiomatic and easy to misread; future edits could introduce subtle mistakes.
  - `paramList` currently ignored; no runtime tunables honored here.
- **Study notes:** Verify how platform input context name is sourced (env/config) and whether alias `xim` is retained for compatibility with legacy setups.

