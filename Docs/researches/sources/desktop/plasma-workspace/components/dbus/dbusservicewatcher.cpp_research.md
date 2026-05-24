# Research: sources/desktop/plasma-workspace/components/dbus/dbusservicewatcher.cpp

Source group: `group-012497-6e0d9288d7e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/components/dbus/CMakeLists.txt`
- **Purpose:** Builds the QML plugin module `org.kde.plasma.workspace.dbus`.
- **Important symbols/configuration:** `ecm_add_qml_module(...)`, `CLASS_NAME DBusPlugin`, `NO_GENERATE_PLUGIN_SOURCE`, logging category `org.kde.plasma.workspace.dbus`, optional `autotests` via `BUILD_TESTING`.
- **Dependencies:** `Qt::DBus`, `Qt::Qml`, `PkgConfig::DBus`, ECM QML/module macros.
- **Integration role:** Declares all DBus component sources and exports a single QML module boundary.
- **Risks:** Build/link failures if `dbus-1` pkg-config target or Qt DBus pieces are missing.
- **Study notes:** Start here to map module composition and test entry point.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusconnection.cpp`
- **Purpose:** Implements async DBus call entrypoints and introspection-signature parsing.
- **Important symbols/configuration:** `DBusConnection::asyncCall(...)` overloads, `parseSignatureFromIntrospection(...)`, `SessionBusConnection`, `SystemBusConnection`, `Qt::SingleShotConnection`.
- **Dependencies:** `QDBusConnection`, `QDBusMessage`, `QQmlEngine/QJSEngine`, `QXmlStreamReader`, `DBusPendingReply`.
- **Integration role:** Front-door QML API that creates pending replies and dispatches promise-style callbacks.
- **Risks:** XML introspection parser is shape-dependent; callback lifetime/GC behavior is subtle but intentionally managed with single-shot connection and JS ownership transfer.
- **Study notes:** Follow callback path into `DBusPendingReply` for actual call execution.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusconnection.h`
- **Purpose:** Declares QML-facing DBus connection abstraction plus session/system singletons.
- **Important symbols/configuration:** `Q_INVOKABLE asyncCall(...)` APIs, `operator QDBusConnection()`, `QML_NAMED_ELEMENT(SessionBus/SystemBus)`, `QML_SINGLETON`.
- **Dependencies:** Qt DBus/QML types, `DBusPendingReply`, `DBusMessage`.
- **Integration role:** Contract for invoking methods from QML and selecting bus scope.
- **Risks:** Implicit `operator QDBusConnection()` can hide copies/conversions at callsites.
- **Study notes:** Doc comments show intended usage patterns and ownership expectations.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusdecoder.cpp`
- **Purpose:** Converts DBus reply argument types into QML-friendly `QVariant` forms.
- **Important symbols/configuration:** `Decoder::dbusToVariant`, `Decoder::decode`, handling for arrays/maps/structs/variants/object paths/signatures and typed wrappers in `dbustype.h`.
- **Dependencies:** `QDBusArgument`, `QDBusVariant`, `QDBusObjectPath`, `QDBusSignature`, Plasma DBus wrapper types.
- **Integration role:** Normalization layer used by pending replies/properties/signal watcher.
- **Risks:** Deep/nested decoding can be expensive; type-shape changes (e.g., byte arrays become `QList<BYTE>`) may surprise callers.
- **Study notes:** Key file for understanding runtime type semantics exposed to QML.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusdecoder.h`
- **Purpose:** Declares decoder API.
- **Important symbols/configuration:** `dbusToVariant(const QVariant&)`, `decode(const QDBusMessage&)`.
- **Dependencies:** `QVariantList`, forward-declared `QDBusMessage`.
- **Integration role:** Shared header for all components consuming decoded DBus values.
- **Risks:** Minimal; behavior risks are in implementation.
- **Study notes:** Keep handy when tracing decode call graph.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusencoder.cpp`
- **Purpose:** Encodes QML/Qt variants into DBus-typed variants according to a DBus signature.
- **Important symbols/configuration:** `Encoder::encode`, `dbus_signature_validate`, recursive array/map/struct/variant handling, `variantListToTypedList`.
- **Dependencies:** `libdbus-1` C API (`dbus_signature_iter_*`), Qt DBus types, custom wrapper types from `dbustype.h`.
- **Integration role:** Argument marshaling before `QDBusConnection::asyncCall`.
- **Risks:** Complex recursion and array/map branches are easy to misuse; invalid signatures silently return empty `QVariant`; behavior depends heavily on exact signature correctness.
- **Study notes:** Most critical serialization logic; pair with decoder for round-trip reasoning.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusencoder.h`
- **Purpose:** Declares encoder API.
- **Important symbols/configuration:** `QVariant encode(const QVariant &arg, const char *signature)`.
- **Dependencies:** `QVariant`.
- **Integration role:** Shared include for call sites that marshal outgoing args.
- **Risks:** Interface is simple but signature string correctness is caller burden.
- **Study notes:** Expect callers to pass structured/top-level list values.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbuserror.cpp`
- **Purpose:** Implements lightweight DBus error value object.
- **Important symbols/configuration:** ctor from `QDBusMessage`, `isValid/message/name` accessors.
- **Dependencies:** `QDBusMessage`.
- **Integration role:** Exposes failures to QML (`DBusPendingReply.error`).
- **Risks:** Treats `InvalidMessage` as error-valid; acceptable but worth remembering in UI logic.
- **Study notes:** Small and stable; mainly data mapping.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbuserror.h`
- **Purpose:** QML value type definition for DBus error metadata.
- **Important symbols/configuration:** `Q_GADGET`, `QML_VALUE_TYPE(dbusError)`, properties `isValid/message/name`.
- **Dependencies:** Qt DBus/QML registration headers.
- **Integration role:** Typed error payload in promise and pending-reply workflows.
- **Risks:** None major; doc typo repeats `message` label for `name` property comment.
- **Study notes:** Good reference for QML-side error contract.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusmessage.cpp`
- **Purpose:** Implements DBus method-call descriptor data container.
- **Important symbols/configuration:** constructors from `QDBusMessage` and `QVariantMap`, property getters/setters.
- **Dependencies:** `QDBusMessage`, Qt string literal helpers.
- **Integration role:** Message specification object passed through `DBusConnection`/`DBusPendingReply`.
- **Risks:** Map constructor reads `"interface"` key while QML property name is `iface`; potential mismatch depending on structured-value mapping path.
- **Study notes:** Validate caller payload keys when debugging missing interface/member fields.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusmessage.h`
- **Purpose:** Declares QML structured value type for DBus method call parameters.
- **Important symbols/configuration:** `QML_VALUE_TYPE(dbusMessage)`, `QML_STRUCTURED_VALUE`, properties `service/path/iface/member/arguments/signature`.
- **Dependencies:** Qt QML registration and variant types.
- **Integration role:** Core request object crossing QML-to-C++ boundary.
- **Risks:** Signature semantics depend on encoder expectations (`output arguments` wording may be confusing vs actual use for input marshaling).
- **Study notes:** Primary schema for user-authored QML DBus calls.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbuspendingreply.cpp`
- **Purpose:** Executes async DBus calls, tracks completion/error, decodes return values.
- **Important symbols/configuration:** ctor decision tree (no args / explicit signature / introspection fallback), `callInternal`, properties `isFinished/isError/isValid/value/values`.
- **Dependencies:** `QDBusPendingCallWatcher`, `QDBusReply`, `DBusConnection`, `Encoder`, `Decoder`.
- **Integration role:** Runtime bridge between request objects and eventual QML-observable results.
- **Risks:** Introspection fallback adds extra round-trip and failure mode; watcher cleanup uses manual `delete` in lambda (works but fragile style); local `msg` in ctor is unused.
- **Study notes:** Central async lifecycle logic; inspect when behavior differs between explicit and inferred signatures.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbuspendingreply.h`
- **Purpose:** Declares QML object representing an in-flight DBus method call.
- **Important symbols/configuration:** `QML_ELEMENT`, `QML_UNCREATABLE`, `finished` signal, read-only state/value/error properties.
- **Dependencies:** Qt DBus/QML, `DBusError`.
- **Integration role:** Observable handle used by both callback and manual-signal styles in QML.
- **Risks:** Manual object destruction requirement in QML can leak if consumers forget.
- **Study notes:** API surface is intentionally minimal; all heavy work in `.cpp`.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusplugin.cpp`
- **Purpose:** Plugin bootstrap for type registration and meta-type converters.
- **Important symbols/configuration:** `DBusPlugin` (`QQmlEngineExtensionPlugin`), `QMetaType::registerConverter(...)`, `qDBusRegisterMetaType<QList<QMap<QString, QVariant>>>()`.
- **Dependencies:** Qt QML plugin system, Qt DBus metatype registration, `dbustype.h`.
- **Integration role:** Ensures QML/DBus wrapper types interoperate at runtime.
- **Risks:** Missing converter registration would manifest as opaque type conversion errors across module.
- **Study notes:** Read this alongside `dbustype.h` to understand type interop guarantees.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusproperties.cpp`
- **Purpose:** Implements reactive property map for `org.freedesktop.DBus.Properties` get/set/getall + change tracking.
- **Important symbols/configuration:** `DBusPropertyMap::update/updateAll/updateIntrospection/updateProperties/updateValue/propertySignature/refreshCallback`, `DBusProperties` lifecycle (`componentComplete`, setters, signal connect/disconnect).
- **Dependencies:** Qt DBus async watchers/replies, `QQmlPropertyMap`, XML introspection parser, `Encoder`/`Decoder`, `BusType`.
- **Integration role:** QML-friendly live property facade with writable property forwarding and refresh signaling.
- **Risks:** Concurrency/state complexity with pending get/set watcher maps; property set requires introspection and may fail/revert; changed-property path inserts raw values while full refresh decodes explicitly (possible representation inconsistency).
- **Study notes:** Highest behavioral complexity in this module; map update semantics are key for UI correctness.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusproperties.h`
- **Purpose:** Declares QML `Properties` type and internal `DBusPropertyMap`.
- **Important symbols/configuration:** QML properties `busType/service/path/iface/properties`, invokables `update`/`updateAll`, signals `propertiesChanged/refreshed`.
- **Dependencies:** `QQmlParserStatus`, `QQmlPropertyMap`, Qt DBus watcher forward decls, `dbusservicewatcher.h` (for `BusType` enum).
- **Integration role:** Public API for binding DBus interface properties into QML state.
- **Risks:** Lifecycle validity (`componentComplete` + required fields) must be satisfied; otherwise silent no-op behavior.
- **Study notes:** Friend relationship gives map direct access to owning config/state.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusservicewatcher.cpp`
- **Purpose:** Watches registration/unregistration of one DBus service.
- **Important symbols/configuration:** `setBusType`, `setWatchedService`, bindable `registered`, `componentComplete`, `checkServiceRegistered`.
- **Dependencies:** `QDBusServiceWatcher`, `QDBusConnectionInterface`, Qt property binding (`QBindable`, `QPropertyNotifier`).
- **Integration role:** Simple availability probe for feature gating in QML.
- **Risks:** Only first watched service is exposed/used; relies on `componentComplete` before checks.
- **Study notes:** Straightforward implementation; good example of Qt bindable property patterns.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbusservicewatcher.h`
- **Purpose:** Declares `BusType` enum namespace and QML `DBusServiceWatcher` API.
- **Important symbols/configuration:** `BusType::Type { Session, System }`, properties `busType/watchedService/registered`, parser-status interface.
- **Dependencies:** Qt DBus watcher, Qt QML registration.
- **Integration role:** Reused bus-type enum across multiple DBus helper classes.
- **Risks:** Shared enum coupling means bus-type changes affect several components.
- **Study notes:** `BusType` being in this header explains why others include it just for enum access.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbussignalwatcher.cpp`
- **Purpose:** Subscribes to DBus signals and dispatches them into QML JS handler functions.
- **Important symbols/configuration:** handler naming convention `dbus<SignalName>`, `enabled`, polymorphic `busType` (`Session/System` or custom address string), `connectToSignals`/`disconnectFromSignals`.
- **Dependencies:** Qt DBus connection APIs, QML JS engine, decoder, plugin logging category.
- **Integration role:** Event-listening counterpart to method-call APIs.
- **Risks:** Silent handler miss except warning; custom bus connections require correct address and cleanup via `disconnectFromBus`; no compile-time check for handler signature/name.
- **Study notes:** Important for reactive integrations where DBus emits state events instead of polling.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbussignalwatcher.h`
- **Purpose:** Declares QML `SignalWatcher` interface.
- **Important symbols/configuration:** properties `enabled/busType/service/path/iface`, slot `onReceivedSignal`, parser-status lifecycle.
- **Dependencies:** Qt DBus/QML, `BusType` definition via `dbusservicewatcher.h`.
- **Integration role:** QML-facing configuration surface for runtime signal subscriptions.
- **Risks:** `busType` is `QVariant`, so invalid types can be passed and coerced loosely.
- **Study notes:** API is intentionally dynamic to support both standard and custom buses.

## FILE: `sources/desktop/plasma-workspace/components/dbus/dbustype.h`
- **Purpose:** Defines QML-constructible wrapper value types for DBus primitive/compound types.
- **Important symbols/configuration:** `DBUS_QML_TYPE` macro-generated classes (`BOOL`, `INT16`, `UINT32`, `SIGNATURE`, `OBJECTPATH`, `DICT`, etc.), custom `VARIANT`, per-type static `signature`.
- **Dependencies:** Qt DBus types (`QDBusSignature`, `QDBusObjectPath`, `QDBusVariant`), QML registration, QVariant conversion.
- **Integration role:** Type-tagging layer enabling precise DBus marshaling from QML through encoder/plugin converters.
- **Risks:** Macro-generated code can obscure per-type behavior; constructor/store-type differences (e.g., JS number to 64-bit) may introduce precision pitfalls if misused.
- **Study notes:** Core schema underpinning encoder/decoder/plugin converter behavior; understand these wrappers first when debugging type mismatches.

