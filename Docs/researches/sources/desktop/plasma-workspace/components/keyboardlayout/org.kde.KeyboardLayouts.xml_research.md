# Research: sources/desktop/plasma-workspace/components/keyboardlayout/org.kde.KeyboardLayouts.xml

Source group: `group-012499-5f88b4b57cee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/plasma-workspace/components/keyboardlayout/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/keyboardlayout/CMakeLists.txt)
- **Purpose:** Builds a QML plugin module `org.kde.plasma.workspace.keyboardlayout` and wires DBus-generated client code into it.
- **Important symbols/config:** `ecm_add_qml_module(...)`, `qt_add_dbus_interface(...)` for `org.kde.KeyboardLayouts.xml` and `${KWIN_VIRTUALKEYBOARD_INTERFACE}`, logging category `kde.keyboardlayout`, and `ecm_finalize_qml_module(...)`.
- **Dependencies:** `Qt::Core`, `Qt::DBus`, `Qt::Qml`, KDE ECM macros, and an externally provided `KWIN_VIRTUALKEYBOARD_INTERFACE`.
- **Integration role:** Packaging boundary that exposes `KeyboardLayout` and `KWinVirtualKeyboard` types to QML and binds them to session DBus services.
- **Risks:** Build fragility if `${KWIN_VIRTUALKEYBOARD_INTERFACE}` is unset/mispointed; generated DBus headers are required by C++ sources.
- **Study notes:** Trace where `${KWIN_VIRTUALKEYBOARD_INTERFACE}` is defined and how this QML module is imported by plasmoids/shell UI.

### [sources/desktop/plasma-workspace/components/keyboardlayout/keyboardlayout.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/keyboardlayout/keyboardlayout.cpp)
- **Purpose:** Runtime bridge from QML-facing `KeyboardLayout` object to `org.kde.keyboard` DBus service (`/Layouts`).
- **Important symbols/config:** `initialize()`, templated `requestDBusData(...)`, `QDBusServiceWatcher` for registration, `OrgKdeKeyboardLayoutsInterface`, signal relays for `layoutChanged`/`layoutListChanged`.
- **Dependencies:** Generated `keyboard_layout_interface.h`, `QDBusInterface/QDBusServiceWatcher/QDBusPendingCallWatcher`, and `LayoutNames` DBus metatype registration.
- **Integration role:** Keeps local `mLayout` and `mLayoutsList` in sync with DBus and exposes control methods (`switchToNextLayout`, `switchToPreviousLayout`, `setLayout`) for QML.
- **Risks:** No explicit handling for DBus service unregistration; on DBus reply error it still writes `reply.value()` and emits notify (could propagate default/stale values).
- **Study notes:** Verify behavior when keyboard service restarts/disappears, and whether UI expects strict error-state signaling instead of always-notify.

### [sources/desktop/plasma-workspace/components/keyboardlayout/keyboardlayout.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/keyboardlayout/keyboardlayout.h)
- **Purpose:** Declares QML element `KeyboardLayout` with properties and invokables for layout querying/switching.
- **Important symbols/config:** `QML_ELEMENT`, `Q_PROPERTY(uint layout ...)`, `Q_PROPERTY(const QList<LayoutNames>& layoutsList ...)`, `DBusData` enum, templated data-request helpers.
- **Dependencies:** Qt QObject/QML registration, DBus reply types, `LayoutNames` value type, generated interface forward declaration.
- **Integration role:** API contract consumed by QML; abstracts DBus details behind properties/signals.
- **Risks:** `layout` uses `MEMBER mLayout WRITE setLayout`; external writes call DBus but local value updates asynchronously via signal, so immediate read-after-write may not reflect requested value.
- **Study notes:** Confirm how QML bindings rely on eventual consistency and whether write result (`setLayout` DBus bool) is intentionally ignored.

### [sources/desktop/plasma-workspace/components/keyboardlayout/layoutnames.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/keyboardlayout/layoutnames.cpp)
- **Purpose:** Implements DBus metatype registration and marshalling for `LayoutNames` and `QList<LayoutNames>`.
- **Important symbols/config:** `LayoutNames::registerMetaType()`, `operator<<` and `operator>>` using DBus structure `(shortName, displayName, longName)`.
- **Dependencies:** `QDBusMetaType`, matching type annotation in DBus XML.
- **Integration role:** Enables typed decoding of `getLayoutsList` DBus result into QML-usable value objects.
- **Risks:** Field order must remain identical to service-side struct encoding; mismatch silently corrupts semantic mapping.
- **Study notes:** Keep XML annotation and this serializer in lockstep during refactors.

### [sources/desktop/plasma-workspace/components/keyboardlayout/layoutnames.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/keyboardlayout/layoutnames.h)
- **Purpose:** Defines lightweight value type for keyboard layout naming variants.
- **Important symbols/config:** `Q_GADGET`, `QML_VALUE_TYPE(layoutNames)`, properties `shortName`, `displayName`, `longName`, DBus stream operators.
- **Dependencies:** Qt metatype/QML type system, DBus argument class.
- **Integration role:** Shared schema between DBus payloads and QML model data.
- **Risks:** Public mutable fields make invariants unenforced; any future validation/normalization must be added explicitly.
- **Study notes:** Check QML usage to see which name variant is actually rendered and whether localization comes from service or UI.

### [sources/desktop/plasma-workspace/components/keyboardlayout/org.kde.KeyboardLayouts.xml](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/keyboardlayout/org.kde.KeyboardLayouts.xml)
- **Purpose:** DBus introspection contract for keyboard layout operations and state notifications.
- **Important symbols/config:** Signals `layoutChanged(uint)` and `layoutListChanged()`, methods for switching/setting/getting layout, `getLayoutsList` with `a(sss)` and Qt type annotation to `QList<LayoutNames>`.
- **Dependencies:** Consumed by `qt_add_dbus_interface` to generate client stubs.
- **Integration role:** Source of truth for API surface used by `KeyboardLayout`.
- **Risks:** `setLayout` signature places an out `bool` before in `layout` in XML ordering; toolchains usually handle by direction, but this is easy to misread and may confuse manual callers.
- **Study notes:** Compare with provider implementation to ensure method arg ordering and semantics truly match.

### [sources/desktop/plasma-workspace/components/keyboardlayout/virtualkeyboard.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/keyboardlayout/virtualkeyboard.cpp)
- **Purpose:** Constructor-only wrapper binding generated KWin virtual keyboard DBus interface to fixed bus name/path.
- **Important symbols/config:** `KwinVirtualKeyboardInterface::KwinVirtualKeyboardInterface()` calling base with `org.kde.KWin` and `/VirtualKeyboard`.
- **Dependencies:** Generated `OrgKdeKwinVirtualKeyboardInterface` and session bus.
- **Integration role:** Makes the generated DBus proxy available as a QML singleton type declared in header.
- **Risks:** Hardcoded bus/path ties behavior to KWin DBus contract stability.
- **Study notes:** Verify lifecycle/availability behavior when KWin restarts and whether base class emits availability changes as expected.

### [sources/desktop/plasma-workspace/components/keyboardlayout/virtualkeyboard.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-workspace/components/keyboardlayout/virtualkeyboard.h)
- **Purpose:** Declares QML singleton `KWinVirtualKeyboard` derived from generated DBus proxy.
- **Important symbols/config:** `QML_NAMED_ELEMENT(KWinVirtualKeyboard)`, `QML_SINGLETON`, properties (`active`, `mode`, `visible`, `available`, `activeClientSupportsTextInput`), enum `VirtualKeyboardVisibility`.
- **Dependencies:** `virtualkeyboard_interface.h` generated from KWin DBus XML.
- **Integration role:** Directly exposes KWin virtual keyboard control/state to QML with minimal custom logic.
- **Risks:** Property semantics are inherited from generated interface; if upstream DBus API changes, QML contract can break without local compile-time clues beyond generation failures.
- **Study notes:** Track the source XML/version for `virtualkeyboard_interface.h` to map `mode` values to UX behavior.

