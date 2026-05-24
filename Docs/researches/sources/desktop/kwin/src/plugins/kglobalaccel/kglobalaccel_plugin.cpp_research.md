# Research: sources/desktop/kwin/src/plugins/kglobalaccel/kglobalaccel_plugin.cpp

Source group: `group-011335-b8daf3e20814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/plugins/kglobalaccel/CMakeLists.txt`
- **Purpose**: Builds the KWin-side KGlobalAccel plugin as an **OBJECT** library from `kglobalaccel_plugin.cpp`.
- **Important symbols/configuration**:
  - `add_library(... OBJECT ...)`: object-only target, intended to be consumed by another final target.
  - `target_compile_definitions(... QT_STATICPLUGIN)`: marks it for Qt static-plugin behavior.
  - `target_link_libraries(... K::KGlobalAccelD kwin)`: depends on KGlobalAccel interface lib and KWin core.
- **Dependencies**: Qt plugin system, KGlobalAccel framework target (`K::KGlobalAccelD`), KWin target (`kwin`).
- **Integration role**: Wires the plugin implementation into KWin build products without creating a standalone shared module here.
- **Risks**:
  - Static-plugin define requires correct final-link integration; miswiring can cause plugin not to register.
  - `K::KGlobalAccelD` naming implies variant-specific linkage; packaging/build profile mismatches are possible.
- **Study notes**: Confirm where this OBJECT target is consumed and how Qt plugin metadata is discovered at runtime/startup.

---

### FILE: `sources/desktop/kwin/src/plugins/kglobalaccel/kglobalaccel_plugin.cpp`
- **Purpose**: Implements KWin’s adapter for the `KGlobalAccelInterface`, forwarding input events into global-shortcut processing.
- **Important symbols/configuration**:
  - `KGlobalAccelImpl : KGlobalAccelInterface`.
  - `grabKey(int key, bool grab)` currently returns `true` unconditionally.
  - `checkKeyPressed(...)` maps `KWin::KeyboardKeyState` to `ShortcutKeyState` and calls `keyEvent(...)`.
  - `checkPointerPressed(...)` → `pointerPressed(...)`.
  - `checkAxisTriggered(...)` → `axisTriggered(...)`.
  - `cancelModiferOnlySequence()` → `resetModifierOnlyState()`.
  - Includes generated `moc_kglobalaccel_plugin.cpp`.
- **Dependencies**: Base-class behavior from `KGlobalAccelInterface`; KWin input state enum; Qt meta-object system.
- **Integration role**: Runtime bridge between KWin input pipeline and KDE global accelerator state machine.
- **Risks**:
  - `grabKey` stub behavior may hide real grab failures or be intentionally no-op depending on architecture.
  - No `default` in `switch`; relies on enum exhaustiveness.
  - Method name typo (`Modifer`) is preserved; renaming may break interface/signal-slot expectations.
- **Study notes**: Verify whether key grabbing is handled elsewhere in KWin and this plugin only reports events.

---

### FILE: `sources/desktop/kwin/src/plugins/kglobalaccel/kglobalaccel_plugin.h`
- **Purpose**: Declares the plugin class and Qt metadata for KGlobalAccel integration.
- **Important symbols/configuration**:
  - `Q_PLUGIN_METADATA(IID KGlobalAccelInterface_iid FILE "kwin.json")`.
  - `Q_INTERFACES(KGlobalAccelInterface)`.
  - Public slots for key/pointer/axis checks and modifier-only cancel.
  - Includes `core/inputdevice.h` for `KWin::KeyboardKeyState`.
- **Dependencies**: Qt plugin/moc macros, KGlobalAccel interface header, KWin input-device types.
- **Integration role**: Declares the contract KWin exposes to the global-accel subsystem and plugin loader.
- **Risks**:
  - Metadata/file mismatch (`kwin.json` path or IID mismatch) would prevent plugin discovery.
  - Typo in `cancelModiferOnlySequence` becomes part of ABI/API surface if externally referenced.
- **Study notes**: Track where these slots are invoked (likely input event dispatch path) to understand timing/ordering guarantees.

---

### FILE: `sources/desktop/kwin/src/plugins/kglobalaccel/kwin.json`
- **Purpose**: Plugin metadata restricting platform applicability.
- **Important symbols/configuration**:
  - `"platforms": ["org.kde.kwin"]`.
- **Dependencies**: Consumed by Qt/KDE plugin loading logic via `Q_PLUGIN_METADATA(... FILE "kwin.json")`.
- **Integration role**: Ensures this plugin is selected for KWin platform context only.
- **Risks**:
  - Platform string drift would silently disable loading.
- **Study notes**: Compare with other platform plugin JSON files to confirm naming conventions and fallback behavior.

