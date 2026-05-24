# Research: sources/desktop/kwin/src/plugins/buttonrebinds/buttonrebindsfilter.cpp

Source group: `group-011290-5ca949313eaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/buttonrebinds/CMakeLists.txt`
- **Purpose:** Builds and registers the `buttonsrebind` KWin plugin under `kwin/plugins`.
- **Important symbols/config:**
  - `kcoreaddons_add_plugin(buttonsrebind INSTALL_NAMESPACE "kwin/plugins")`
  - Logging category `KWIN_BUTTONREBINDS` via `ecm_qt_declare_logging_category(...)`, default severity `Warning`.
  - Sources: `main.cpp`, `buttonrebindsfilter.cpp`.
- **Dependencies:**
  - `kwin` core APIs, `Qt::GuiPrivate` (notably private xkb helpers), `XKB::XKB`.
- **Integration role:** Declares the plugin target and links it to KWin input/event infrastructure.
- **Risks:** Use of `Qt::GuiPrivate`/private headers can be fragile across Qt upgrades.
- **Study notes:** The logging category declaration is central for tracing config parse failures and action conversion errors in runtime logs.

## `sources/desktop/kwin/src/plugins/buttonrebinds/buttonrebindsfilter.cpp`
- **Purpose:** Implements runtime button-rebinding logic by intercepting pointer/tablet events and emitting synthetic input events according to config.
- **Important symbols/config:**
  - `RebindScope`: recursion/reentrancy guard to avoid the plugin re-consuming its own injected events.
  - `ButtonRebindsFilter::loadConfig(...)`: parses `kcminputrc` group `ButtonRebinds` and nested groups (`Mouse`, `Tablet`, `TabletTool`, `TabletDial`, `TabletRing`).
  - `insert(...)`: maps config entries to action variants (`Key`, `AxisKey`, `MouseButton`, `TabletToolButton`, `Scroll`, `Disabled`).
  - `send(...)`: dispatches by action variant; handles thresholds, modifier synthesis, pointer/tablet emissions.
  - Ring handling: tracks `m_initialRingPosition`, normalizes wraparound (`0`↔`355`) with `maximumIncrement=180`.
- **Dependencies:**
  - KWin input system (`InputEventFilter`, `input()`, keyboard/xkb conversion APIs).
  - KDE config live reload (`KConfigWatcher`, `KSharedConfig`, `KConfigGroup`).
  - Linux input keycodes (`KEY_LEFT*`), xkb keysyms.
- **Integration role:** Acts as a KWin input filter at `InputFilterOrder::ButtonRebind`; installs/uninstalls dynamically depending on whether actions exist; registers a synthetic `InputDevice` for emitted events.
- **Risks:**
  - Config schema is stringly-typed; malformed entries silently become warnings/no-ops.
  - Ring delta heuristics are intentionally approximate and device-behavior-dependent.
  - Synthetic modifier handling may diverge from some layout/IME edge cases.
  - Filter lifecycle depends on correct add/remove of input device and filter to avoid stale state.
- **Study notes:** This file is the behavioral core; tracing `loadConfig -> insert -> send -> send*` gives full control flow from config to emitted events.

## `sources/desktop/kwin/src/plugins/buttonrebinds/buttonrebindsfilter.h`
- **Purpose:** Declares the plugin filter class, trigger model, and action variant types.
- **Important symbols/config:**
  - `Trigger` key (`device`, `button`, `mode`) used in `QHash`.
  - `TriggerType` enum: `Pointer`, `TabletPad`, `TabletToolButtonType`, `TabletDial`, `TabletRing`.
  - Action variant type:
    - `SingleKeybind` (`QKeySequence`)
    - `AxisKeybind` (`up/down/threshold`)
    - `MouseButton` (+ optional modifiers)
    - `TabletToolButton`
    - `DisabledButton`
    - `ScrollWheel`
  - State fields: `m_actions`, `m_tabletTool`, `m_tabletCursorPos`, `m_initialRingPosition`.
- **Dependencies:**
  - KWin plugin/input headers, Qt containers/types, C++ `variant/optional/array`.
- **Integration role:** Defines the plugin interface KWin instantiates and the event hooks it overrides.
- **Risks:** Hash key (`Trigger`) must stay consistent with config lookup semantics; action variant expansion requires careful `send(...)` updates.
- **Study notes:** Header is a clean map of supported rebind action types and trigger dimensions before diving into cpp behavior.

## `sources/desktop/kwin/src/plugins/buttonrebinds/main.cpp`
- **Purpose:** Plugin factory entrypoint for KWin.
- **Important symbols/config:**
  - `ButtonRebindsFactory : KWin::PluginFactory`
  - `Q_PLUGIN_METADATA(... FILE "metadata.json")`
  - `create()` returns `std::make_unique<ButtonRebindsFilter>()`.
- **Dependencies:** KWin plugin factory interfaces and Qt plugin metadata macros.
- **Integration role:** Bridges plugin loader to runtime filter instance creation.
- **Risks:** Minimal; primarily metadata/factory wiring correctness.
- **Study notes:** No behavior here beyond object construction and plugin registration.

## `sources/desktop/kwin/src/plugins/buttonrebinds/metadata.json`
- **Purpose:** Minimal plugin metadata.
- **Important symbols/config:** `"KPlugin": { "EnabledByDefault": true }`.
- **Dependencies:** Consumed by KWin/KPlugin loader through `Q_PLUGIN_METADATA`.
- **Integration role:** Ensures plugin is enabled by default unless user/system config disables it.
- **Risks:** If default-enabled behavior is undesirable in certain deployments, this is the switch point.
- **Study notes:** Metadata is intentionally sparse; operational behavior is fully code/config-driven.

