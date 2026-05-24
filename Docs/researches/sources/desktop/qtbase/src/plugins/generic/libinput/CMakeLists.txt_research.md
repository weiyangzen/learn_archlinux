# Research: sources/desktop/qtbase/src/plugins/generic/libinput/CMakeLists.txt

Source group: `group-014525-9bdb699238bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/generic/libinput/CMakeLists.txt`

**Purpose**
Build definition for the `QLibInputPlugin` Qt generic platform plugin.

**Important symbols/configuration**
- `qt_internal_add_plugin(QLibInputPlugin ...)`
- `OUTPUT_NAME qlibinputplugin`
- `PLUGIN_TYPE generic`
- `DEFAULT_IF FALSE` (not enabled by default purely via this flag)
- Source set: `main.cpp`

**Dependencies**
- Linked Qt modules:
  - `Qt::Core`, `Qt::CorePrivate`
  - `Qt::Gui`, `Qt::GuiPrivate`
  - `Qt::InputSupportPrivate`

**Integration role**
Registers/builds a loadable generic input plugin that can be selected at runtime (`-plugin libinput` per README).

**Risks / caveats**
- Heavy reliance on *private* Qt APIs (`*Private`, `InputSupportPrivate`) increases internal ABI/maintenance fragility across Qt versions.
- `DEFAULT_IF FALSE` means enablement is externally controlled by configure logic/dependency detection, not this file alone.

**Study notes**
- To trace real build activation conditions, inspect top-level configure/CMake feature checks for libinput/udev/xkbcommon.

---

### `sources/desktop/qtbase/src/plugins/generic/libinput/README`

**Purpose**
Operational and dependency documentation for the libinput generic plugin.

**Important symbols/configuration**
- Target libinput baseline mentioned: `0.6.0`.
- Runtime usage with EGLFS:
  - `QT_QPA_EGLFS_DISABLE_INPUT=1`
  - launch arg: `-plugin libinput`
- Debug logging category: `qt.qpa.input`.

**Dependencies**
- Required: `udev`.
- Optional: `xkbcommon` (but without it, no key events are generated).

**Integration role**
Explains when plugin is auto-built (“integrated with configure”) and how it cooperates with EGLFS input stack.

**Risks / caveats**
- Keyboard input silently absent if `xkbcommon` unavailable.
- Uses xkbcommon default keymap only; dynamic keymap switching is explicitly not implemented yet.
- Version note (`libinput 0.6.0`) may be historical; compatibility scope should be revalidated elsewhere.

**Study notes**
- For behavior troubleshooting, combine env/CLI setup checks with `qt.qpa.input` logs first.

---

### `sources/desktop/qtbase/src/plugins/generic/libinput/libinput.json`

**Purpose**
Plugin metadata key declaration for factory lookup.

**Important symbols/configuration**
- `"Keys": [ "libinput" ]`

**Dependencies**
- Consumed by Qt plugin metadata system via `Q_PLUGIN_METADATA(... FILE "libinput.json")`.

**Integration role**
Defines the string key used to match plugin requests and route creation in `main.cpp`.

**Risks / caveats**
- Key mismatch between metadata and factory logic would break plugin instantiation; here both use `libinput` (consistent).

**Study notes**
- Key is case-insensitive at creation time (handled in code), reducing caller strictness.

---

### `sources/desktop/qtbase/src/plugins/generic/libinput/main.cpp`

**Purpose**
Implements Qt generic plugin entrypoint/factory for creating a libinput handler object.

**Important symbols/configuration**
- Class: `QLibInputPlugin : public QGenericPlugin`
- Metadata: `Q_PLUGIN_METADATA(IID QGenericPluginFactoryInterface_iid FILE "libinput.json")`
- Factory method:
  - `QObject *create(const QString &key, const QString &specification) override`
  - If `key` equals `"libinput"` (case-insensitive), returns `new QLibInputHandler(key, specification)`.
  - Otherwise returns `nullptr`.

**Dependencies**
- `QtGui/qgenericplugin.h`
- `QtInputSupport/private/qlibinputhandler_p.h`
- Qt MOC (`#include "main.moc"`)

**Integration role**
Bridges Qt’s generic plugin loader to `QLibInputHandler`, which performs actual device/event handling.

**Risks / caveats**
- Direct construction of `QLibInputHandler` ties plugin to Qt private input-support internals.
- Only one key path is supported (`libinput`), so no alias/fallback keys.

**Study notes**
- Functional behavior beyond key dispatch is in `QLibInputHandler`; that class is the next file to inspect for event flow, udev/libinput setup, and xkbcommon handling.

