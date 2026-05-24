# Research: sources/desktop/kwin/src/plugins/krunner-integration/kwin-runner-windows.desktop

Source group: `group-011342-4ac65c9f6584`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/krunner-integration/CMakeLists.txt`
- **Purpose**: Builds and installs the KWin KRunner-integration plugin and its DBus runner descriptor.
- **Important symbols/config**:
  - `krunnerintegration_SOURCES`: `main.cpp`, `windowsrunnerinterface.cpp`.
  - `qt_add_dbus_adaptor(...)`: generates adaptor code from `org.kde.krunner1.xml` bound to `KWin::WindowsRunner`.
  - `kcoreaddons_add_plugin(...)` with `INSTALL_NAMESPACE "kwin/plugins"`.
  - Installs `kwin-runner-windows.desktop` into `${KDE_INSTALL_DATAROOTDIR}/krunner/dbusplugins`.
- **Dependencies**: KWin target `kwin`, `KF6::I18n`, Qt DBus tooling.
- **Integration role**: Wires build-time DBus codegen and runtime discoverability by KRunner.
- **Risks**: Generated adaptor/header naming must stay aligned (`krunner1adaptor.h` include in cpp depends on this).
- **Study notes**: This is the entry point to verify install paths and plugin loading failures.

---

### `sources/desktop/kwin/src/plugins/krunner-integration/dbusutils_p.h`
- **Purpose**: Defines DBus payload structs and serialization operators used by the runner protocol.
- **Important symbols/config**:
  - Relevance constants: `HighestCategoryRelevance=100`, `LowCategoryRelevance=30`.
  - Types: `RemoteMatch`, `RemoteAction`, `RemoteImage` (+ list typedefs).
  - `operator<<` / `operator>>` for `QDBusArgument`.
  - `Q_DECLARE_METATYPE(...)` for DBus registration.
- **Dependencies**: Qt DBus (`QDBusArgument`), Qt containers/types (`QVariantMap`, `QByteArray`).
- **Integration role**: Shared contract between KRunner DBus interface XML signatures and C++ runtime objects.
- **Risks**: Field order must exactly match XML signatures (`a(sssuda{sv})`, `a(sss)`, image tuple); any drift breaks IPC.
- **Study notes**: Good place to confirm compatibility when changing match/action/image schema.

---

### `sources/desktop/kwin/src/plugins/krunner-integration/kwin-runner-windows.desktop`
- **Purpose**: Declares DBus runner metadata so Plasma/KRunner can discover and present the “Windows” runner.
- **Important symbols/config**:
  - `X-Plasma-API=DBus`
  - `X-Plasma-DBusRunner-Service=org.kde.KWin`
  - `X-Plasma-DBusRunner-Path=/WindowsRunner`
  - Syntax/description keys describing query grammar and actions.
- **Dependencies**: Plasma runner discovery and localization system.
- **Integration role**: User-facing registration + localized syntax/help text bridging to DBus service/path.
- **Risks**: Metadata/help text can diverge from actual parser behavior in `Match()`; very large translation surface increases maintenance drift risk.
- **Study notes**: Treat as authoritative UX contract for supported keywords and behavior.

---

### `sources/desktop/kwin/src/plugins/krunner-integration/main.cpp`
- **Purpose**: Plugin factory implementation for loading `WindowsRunner` inside KWin.
- **Important symbols/config**:
  - `KRunnerIntegrationFactory : PluginFactory`
  - `Q_PLUGIN_METADATA(... FILE "metadata.json")`
  - `create()` returns `std::make_unique<WindowsRunner>()`.
- **Dependencies**: KWin plugin API (`PluginFactory`, `Plugin`), Qt plugin metadata.
- **Integration role**: Runtime instantiation hook from KWin plugin loader to DBus runner implementation.
- **Risks**: Minimal; failure modes mostly from metadata mismatch or plugin loader expectations.
- **Study notes**: Confirms single-plugin object lifecycle and creation path.

---

### `sources/desktop/kwin/src/plugins/krunner-integration/metadata.json`
- **Purpose**: Minimal plugin metadata.
- **Important symbols/config**: `"EnabledByDefault": true`.
- **Dependencies**: KPlugin metadata consumption.
- **Integration role**: Controls default enablement of this KWin plugin.
- **Risks**: If disabled or ignored in packaging, runner disappears without code changes.
- **Study notes**: Tiny but operationally important for default behavior.

---

### `sources/desktop/kwin/src/plugins/krunner-integration/org.kde.krunner1.xml`
- **Purpose**: DBus introspection/spec for runner methods used by generated adaptor.
- **Important symbols/config**:
  - Methods: `Actions()`, `Run(matchId, actionId)`, `Match(query)`.
  - Custom Qt type annotations: `RemoteActions`, `RemoteMatches`.
  - Match signature `a(sssuda{sv})`.
- **Dependencies**: Qt DBus adaptor generator; C++ metatypes/serializers.
- **Integration role**: Contract between KRunner client calls and `WindowsRunner` slots/methods.
- **Risks**: Signature changes require synchronized updates across XML + serializers + handler code.
- **Study notes**: Source of truth for IPC ABI; check first when DBus marshalling fails.

---

### `sources/desktop/kwin/src/plugins/krunner-integration/windowsrunnerinterface.cpp`
- **Purpose**: Core implementation of query matching and action execution for windows/desktops.
- **Important symbols/config**:
  - Constructor: installs `Krunner1Adaptor`, registers DBus metatypes, registers `/WindowsRunner` object and `org.kde.KWin` service.
  - `Match(searchTerm)`: parses action suffixes (`activate`, `close`, `min`, etc.), supports `window ...` keyword grammar (`name=`, `appname=`, `desktop=`), desktop matching, and relevance scoring tiers.
  - `Run(id, actionId)`: decodes `id` as `action_objectId`; executes window/desktop operations.
  - Helpers: `desktopMatch`, `windowsMatch`, `actionSupported`.
- **Dependencies**: KWin internals (`Workspace`, `Window`, `VirtualDesktopManager`), Qt DBus, `KLocalizedString`.
- **Integration role**: Actual business logic behind DBus runner API.
- **Risks**:
  - `actionId` parameter is ignored; behavior depends entirely on encoded `id`.
  - `ShadeAction` exposed in parsing/text but execution is a no-op and marked unsupported.
  - Service/object registration return values are unchecked (silent failure possible).
  - String parsing is brittle (`split('=')[1]`, suffix stripping by `lastIndexOf()-1` assumptions).
- **Study notes**: Most valuable file for behavior bugs/regressions and keyword UX mismatches.

---

### `sources/desktop/kwin/src/plugins/krunner-integration/windowsrunnerinterface.h`
- **Purpose**: Declares `WindowsRunner` plugin class and runner action model.
- **Important symbols/config**:
  - `class WindowsRunner : public Plugin, protected QDBusContext`.
  - Public DBus methods: `Actions()`, `Match(...)`, `Run(...)`.
  - `WindowsRunnerAction` enum for window/desktop commands.
  - `Q_CLASSINFO("D-Bus Interface", "org.kde.KWin.WindowsRunner")`.
- **Dependencies**: KWin `Plugin`, DBus utility types in `dbusutils_p.h`.
- **Integration role**: Type/interface boundary consumed by generated adaptor and plugin system.
- **Risks**: Interface naming in `Q_CLASSINFO` differs from XML interface name (`org.kde.krunner1`), so adaptor-driven routing must remain authoritative.
- **Study notes**: Good map of callable surface and action set before diving into cpp logic.

