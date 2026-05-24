# Research: sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusplatforminputcontext.cpp

Source group: `group-014548-62c4791bab14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/CMakeLists.txt`
- **Purpose:** Declares the `QIbusPlatformInputContextPlugin` Qt platform input context plugin build target.
- **Important symbols/configuration:** `qt_internal_add_plugin`, `PLUGIN_TYPE platforminputcontexts`, `OUTPUT_NAME ibusplatforminputcontextplugin`, `DEFAULT_IF FALSE` (not default-enabled).
- **Dependencies:** `Qt::Core`, `Qt::DBus`, `Qt::Gui`, `Qt::GuiPrivate`, `XKB::XKB`.
- **Integration role:** Wires all ibus source units into a loadable QPA input context plugin.
- **Risks:** `DEFAULT_IF FALSE` means runtime behavior depends on explicit selection/platform logic; missing DBus/XKB linkage breaks IME support.
- **Study notes:** This file is the canonical map of module composition and external link requirements.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/REUSE.toml`
- **Purpose:** SPDX/REUSE license annotation overrides for selected generated/DBus-proxy files.
- **Important symbols/configuration:** `precedence = "override"`, dual-license expression includes commercial and GPL/LGPL options.
- **Dependencies:** REUSE tooling/compliance pipeline.
- **Integration role:** Ensures license scanners attribute these files correctly despite generator headers.
- **Risks:** If file list drifts from actual generated files, compliance reports can become inconsistent.
- **Study notes:** Useful when auditing licensing of auto-generated artifacts.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/ibus.json`
- **Purpose:** Plugin metadata key for input context selection.
- **Important symbols/configuration:** `"Keys": ["ibus"]`.
- **Dependencies:** Qt plugin metadata loader (`Q_PLUGIN_METADATA` in `main.cpp`).
- **Integration role:** Enables factory lookup by system name `"ibus"`.
- **Risks:** Key mismatch would prevent plugin instantiation.
- **Study notes:** Tiny but critical for runtime discovery.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/main.cpp`
- **Purpose:** Implements plugin entry/factory for creating `QIBusPlatformInputContext`.
- **Important symbols/configuration:** `QIbusPlatformInputContextPlugin`, `Q_PLUGIN_METADATA(... FILE "ibus.json")`, DBus metatype registrations for `QIBus*` types.
- **Dependencies:** Qt QPA plugin API, QtDBus type system, `qibustypes.h`.
- **Integration role:** Bridge from Qt’s platform input context factory to concrete ibus context object.
- **Risks:** Factory condition uses `system.compare(system, "ibus", ...)` static-style call syntax; valid but unusual and easy to misread during maintenance.
- **Study notes:** Metatype registration here is prerequisite for custom DBus payload decoding elsewhere.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusinputcontextproxy.cpp`
- **Purpose:** Generated constructor/destructor implementation for DBus proxy class `org.freedesktop.IBus.InputContext`.
- **Important symbols/configuration:** Inherits `QDBusAbstractInterface`, uses `staticInterfaceName()`.
- **Dependencies:** Generated header and QtDBus runtime.
- **Integration role:** Thin transport object used by `QIBusPlatformInputContextPrivate::context`.
- **Risks:** Regeneration may overwrite hand edits unless explicitly marked.
- **Study notes:** Logic is intentionally minimal; behavior mostly defined inline in header methods.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusinputcontextproxy.h`
- **Purpose:** Generated DBus proxy API for `org.freedesktop.IBus.InputContext`.
- **Important symbols/configuration:** Async methods like `ProcessKeyEvent`, `SetSurroundingText`, `SetCursorLocation*`; signals like `CommitText`, `UpdatePreeditText*`, `ForwardKeyEvent`; DBus properties `ClientCommitPreedit`, `ContentType`.
- **Dependencies:** QtCore, QtDBus, custom metatypes from `qibustypes.h`.
- **Integration role:** Primary IPC surface for IME events/state updates between Qt and IBus.
- **Risks:** Fully async API means ordering/latency concerns are pushed to caller; generated code can lag interface XML changes.
- **Study notes:** This file defines most of the event vocabulary consumed in `qibusplatforminputcontext.cpp`.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusplatforminputcontext.cpp`
- **Purpose:** Core runtime implementation of Qt’s ibus input context behavior.
- **Important symbols/configuration:** `QIBusPlatformInputContextPrivate`, `usePortal` selection (`/.flatpak-info`, `SNAP`, `IBUS_USE_PORTAL`), socket-path discovery, bus/context creation, key filtering path (sync vs async via `IBUS_ENABLE_SYNC_MODE`), preedit commit/clear mode handling.
- **Dependencies:** Qt GUI/input stack (`QPlatformInputContext`, `QInputMethodEvent`, `QWindowSystemInterfacePrivate`), QtDBus, xkb conversion (`QXkbCommon`), generated bus/context proxies.
- **Integration role:** Converts DBus IME protocol to Qt input-method events and reverse (surrounding text/cursor/key events), with reconnection and service watching.
- **Risks:** Async key filtering can introduce timing-sensitive behavior; manual bus/socket lifecycle and watcher reconnection paths are complex; multiple environment-based modes increase test matrix.
- **Study notes:** Most important file for behavior debugging; focus on `filterEvent`, `filterEventFinished`, `createBusProxy`, and cursor/surrounding-text sync paths.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusplatforminputcontext.h`
- **Purpose:** Public/internal class declarations for ibus platform input context and async event watcher helper.
- **Important symbols/configuration:** `QIBusFilterEventWatcher` stores window/modifiers/serialized key args; `QIBusPlatformInputContext` overrides `filterEvent`, `update`, `locale`, etc.
- **Dependencies:** QPA input context API, QtDBus pending call watcher, optional `QFileSystemWatcher`.
- **Integration role:** Defines slot surface bound to DBus signals and reconnection events.
- **Risks:** Stored event argument replay model depends on argument fidelity across async boundary.
- **Study notes:** Header is a good index for runtime responsibilities and signal/slot topology.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusproxy.cpp`
- **Purpose:** Implementation for DBus proxy `org.freedesktop.IBus` (main bus object).
- **Important symbols/configuration:** Connects `GlobalEngineChanged` DBus signal to Qt signal; helper parsers `getGlobalEngine` (and optional `getAddress`/`getEngines` behind macros).
- **Dependencies:** QtDBus extras, `qibustypes` stream operators.
- **Integration role:** Supplies engine metadata and context creation support to input-context private layer.
- **Risks:** Optional macro-gated methods can hide dead/untested parsing branches.
- **Study notes:** `getGlobalEngine()` drives locale updates in the main context class.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusproxy.h`
- **Purpose:** Generated proxy declaration for bus-level methods/properties on `org.freedesktop.IBus`.
- **Important symbols/configuration:** `CreateInputContext`, `GetProperty`, `GlobalEngine`, signal `GlobalEngineChanged`.
- **Dependencies:** QtDBus pending call/message APIs, `qibustypes.h`.
- **Integration role:** Control-plane interface for creating per-client input context and querying engine state.
- **Risks:** Property access is generic string-based (`GetProperty`), so typo/runtime-failure risk exists.
- **Study notes:** Separation between bus-level proxy and input-context proxy is architectural key.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusproxyportal.cpp`
- **Purpose:** Minimal generated implementation for portal-specific bus proxy.
- **Important symbols/configuration:** Constructor binds to `org.freedesktop.IBus.Portal`.
- **Dependencies:** Generated header, QtDBus.
- **Integration role:** Used when sandbox/portal mode is selected.
- **Risks:** Thin wrapper means capability differences vs regular bus are handled by caller, not proxy.
- **Study notes:** Behavior divergence mostly lives in `qibusplatforminputcontext.cpp`, not here.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibusproxyportal.h`
- **Purpose:** Generated proxy declaration for portal interface.
- **Important symbols/configuration:** Only `CreateInputContext` method is exposed.
- **Dependencies:** QtCore/QtDBus.
- **Integration role:** Alternative bus endpoint for Flatpak/Snap or forced portal env.
- **Risks:** Narrow API means some features (like direct engine queries) are unavailable in portal path.
- **Study notes:** Explains why locale handling falls back when `usePortal` is true.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibustypes.cpp`
- **Purpose:** Serialization/deserialization and conversion logic for custom IBus DBus payload types.
- **Important symbols/configuration:** `QIBusSerializable`, `QIBusAttribute{,List}`, `QIBusText`, `QIBusEngineDesc`, property structs `QIBusPropTypeClientCommitPreedit` and `QIBusPropTypeContentType`; logging categories for IM and serialization.
- **Dependencies:** QtDBus argument streaming, Qt text formatting (`QTextCharFormat`), input method event attributes.
- **Integration role:** Decodes DBus variants into Qt-ready structures used by input-context event handlers.
- **Risks:** Backward-compat parsing via signature checks/goto in `QIBusEngineDesc::deserializeFrom` is delicate; malformed DBus payloads can degrade formatting or metadata.
- **Study notes:** `QIBusAttributeList::imAttributes()` merging logic is central to correct preedit styling.

### `sources/desktop/qtbase/src/plugins/platforminputcontexts/ibus/qibustypes.h`
- **Purpose:** Type declarations and DBus stream operators/metatype declarations for all custom IBus payloads.
- **Important symbols/configuration:** `Q_DECLARE_METATYPE` for `QIBus*` types; `operator<<`/`operator>>` overloads; relocatable type hints.
- **Dependencies:** QtCore event/container types, QtDBus argument type.
- **Integration role:** Enables QtDBus marshaling and runtime metatype registration (registered in `main.cpp`).
- **Risks:** ABI/serialization contract changes require synchronized updates with both DBus XML/proxies and parser code.
- **Study notes:** This header is the schema contract for all non-primitive ibus DBus exchanges in this plugin.

