# Research: sources/input/fcitx5/src/lib/fcitx-utils/dbus/servicewatcher.cpp

Source group: `group-022575-57420f35f52b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/bus.h`
- **Purpose:** Public DBus connection facade (`fcitx::dbus::Bus`) with RAII registration handles (`Slot`) and core bus operations (connect, send/call, name ownership, object/match registration).
- **Important symbols/config:** `BusType` (`Default/Session/System`), `RequestNameFlag` bitflags, `addMatch/addFilter/addObject/addObjectVTable`, `createSignal/createMethodCall`, `serviceOwner` + async variant, `impl()` backend identifier, `nativeHandle()`.
- **Dependencies:** `Message`, `MatchRule`, `ObjectVTableBase`, `EventLoop`, `Flags`, private pimpl (`BusPrivate`).
- **Integration role:** Central hub for all other DBus utilities in this group (match rules, object vtables, service watcher, message send/call lifecycle).
- **Risks:** `eventLoop()` explicitly warns pointer may outlive validity; backend-specific behavior hidden behind `nativeHandle()`/`impl()`; `Slot` ownership must be kept alive or registrations disappear.
- **Study notes:** Follow into bus backend implementation to confirm error semantics, thread constraints, and exact async callback execution model.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/matchrule.cpp`
- **Purpose:** Implements `MatchRule` parsing/matching logic and canonical rule-string generation used for DBus `AddMatch`.
- **Important symbols/config:** `MatchRulePrivate::buildRule()`, `check(Message&, alterName)`, `MatchRule::nullArg` sentinel (skip specific positional arg checks).
- **Dependencies:** `Message` accessors/stream extraction, `splitDBusSignature()` (`utils_p.h`), string concat helpers.
- **Integration role:** Bridges declarative match criteria to both DBus subscription string and local post-filter verification.
- **Risks:** `buildRule()` always `pop_back()`; assumes at least one clause (true via constructors today); arg checking supports only string (`"s"`) comparisons; check mutates message cursor and depends on final `rewind()`.
- **Study notes:** Validate where `alterName` is sourced (likely unique-name aliasing) and whether non-string arg matching is intentionally unsupported.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/matchrule.h`
- **Purpose:** Public value-type API for DBus match rules.
- **Important symbols/config:** Two constructors (signal-focused shorthand and full typed constructor), `rule()` canonical string, `check()`, `nullArg`, equality/hash by `rule()`.
- **Dependencies:** `MessageType`/`Message`, pimpl (`MatchRulePrivate`), STL hash specialization.
- **Integration role:** Input contract for `Bus::addMatch`; also usable for local filtering/lookup in hashed containers.
- **Risks:** Equality/hash collapse to generated string only; semantically equivalent but differently ordered rules could diverge if generation changes.
- **Study notes:** Keep constructor usage consistent to avoid subtle rule-string mismatches across call sites.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/message.h`
- **Purpose:** Core typed DBus message abstraction with serialization/deserialization operators, sync/async call, send, and metadata access.
- **Important symbols/config:** `Message`, `MessageType`, `MessageCallback`; helper types `DBusStruct`, `DictEntry`, `ObjectPath`, `Signature`, `Container/ContainerEnd`; tuple/vector marshalling templates; `VariantHelperBase/VariantHelper`.
- **Dependencies:** `message_details.h` type-signature traits/meta parsing, logging, tuple/meta helpers, `UnixFD`, pimpl.
- **Integration role:** Foundational transport/codec layer used by bus, match checking, object method/property adaptors, variant support.
- **Risks:** Stream-style API requires strict read/write order and signature agreement; error state is sticky until `resetError`; cursor-sensitive operations (`rewind/skip/end`) can cause hard-to-debug logic errors.
- **Study notes:** Inspect backend implementation for `operator bool()` rules, container boundary validation, and async callback threading guarantees.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/message_details.h`
- **Purpose:** Compile-time DBus signature/type mapping and signature parsing metaprogramming utilities.
- **Important symbols/config:** `DBusSignatureTraits`, `DBusContainerSignatureTraits`, `DBusSignatureToType`, `MetaStringToDBusTupleType`, macros `FCITX_STRING_TO_DBUS_TUPLE/TYPE`.
- **Dependencies:** `MetaString`, tuple helper templates, forward declarations of DBus wrapper types.
- **Integration role:** Enables static signature validation and adaptor macros in object vtable layer; powers generic `Message` operators.
- **Risks:** Heavy template machinery can produce opaque compile errors; correctness depends on exact DBus signature grammar handling (`a`, `()`, `{}` nesting).
- **Study notes:** Good target for unit tests around edge signatures (nested arrays/structs/dict entries) and ambiguity handling noted in comments.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/objectvtable.cpp`
- **Purpose:** Runtime implementations for DBus object vtable method/signal/property registration wrappers.
- **Important symbols/config:** `ObjectVTableMethod::setClosureFunction`, `ObjectVTableSignal::createSignal`, writable vs read-only property construction.
- **Dependencies:** `ObjectVTableBase`, `Bus`, private structs in `objectvtable_p.h`, macro-generated property accessors.
- **Integration role:** Connects declarative vtable members to bus registration and message creation flow.
- **Risks:** `ObjectVTableSignal` depends on valid `vtable_->bus()` registration state; closure wrapping can alter method behavior unexpectedly if layered incorrectly.
- **Study notes:** Pair with `objectvtable.h` adaptors and bus-side dispatch code to trace full method invocation path.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/objectvtable.h`
- **Purpose:** High-level DBus object API, including method/signal/property declaration macros and callback adaptors.
- **Important symbols/config:** Exceptions `MethodCallError`, `MethodCallNoReply`; macros `FCITX_OBJECT_VTABLE_METHOD/SIGNAL/PROPERTY/WRITABLE_PROPERTY`; `ObjectVTableBase` lifecycle APIs; adaptor templates for method/property get/set.
- **Dependencies:** `Message`, `Flags`, `TrackableObject`, `message_details` conversion macros.
- **Integration role:** Primary developer-facing layer for exposing C++ objects over DBus with compile-time signature coupling.
- **Risks:** Macro misuse can produce complex template diagnostics; property set adaptor currently always sends success reply after callback (no explicit bool check in shown code path); current-message pointer is contextual and only safe during callback.
- **Study notes:** Verify bus dispatch code for exception handling boundaries and thread model when callbacks mutate object state.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/objectvtable_p.h`
- **Purpose:** Private storage structs for object vtable entities.
- **Important symbols/config:** `ObjectVTableMethodPrivate`, `ObjectVTableSignalPrivate`, `ObjectVTablePropertyPrivate`, `ObjectVTableWritablePropertyPrivate`.
- **Dependencies:** Public `objectvtable.h` types (`ObjectMethod`, property methods/options).
- **Integration role:** Encapsulates immutable metadata (name/signature/ret) plus handlers and writable flag for runtime dispatch/introspection.
- **Risks:** Mostly straightforward; mutability of handler fields means wrapping/replacement order matters.
- **Study notes:** Useful reference when debugging property writability and closure handler precedence.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/servicewatcher.cpp`
- **Purpose:** Implements service ownership monitoring with race-reduced startup behavior.
- **Important symbols/config:** `ServiceWatcherPrivate::watcherMap_` with add/remove hooks, DBus match on `NameOwnerChanged`, initial `serviceOwnerAsync` probe, `slots_`/`querySlots_` lifetime maps.
- **Dependencies:** `Bus`, `MatchRule`, `Message`, `MultiHandlerTable`, `TrackableObject`.
- **Integration role:** Higher-level utility on top of bus/match/message to track appearance/disappearance or owner changes of named services.
- **Risks:** Lambda lifetime complexity mitigated via `watch()` protector; callback ordering between initial query and later signals can still be subtle for consumers.
- **Study notes:** Confirm `MultiHandlerTable` semantics (especially add/remove during iteration) for callback safety guarantees.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/servicewatcher.h`
- **Purpose:** Public API for watching DBus service owner changes.
- **Important symbols/config:** `ServiceWatcherCallback(name, oldOwner, newOwner)`, `watchService()` returning RAII handler entry.
- **Dependencies:** `Bus`, `HandlerTableEntry`, pimpl.
- **Integration role:** Consumer-friendly wrapper that hides match/query plumbing from clients.
- **Risks:** Watch registration remains active only while returned entry is retained; callers must handle callback cases `(name, "", "")` (no current owner) and startup synthetic events.
- **Study notes:** Use alongside bus event loop attachment to ensure callbacks are actually dispatched.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/utils_p.h`
- **Purpose:** Internal helpers for splitting DBus signature strings into top-level type tokens.
- **Important symbols/config:** `findMatched`, `consumeSingle`, `splitDBusSignature`.
- **Dependencies:** STL string/vector only.
- **Integration role:** Used by `MatchRule::check` to align argument positions/types during runtime filtering.
- **Risks:** Minimal validation; malformed signatures may produce partial/undefined parsing behavior rather than explicit errors.
- **Study notes:** Candidate for dedicated tests with nested composites (`a{sv}`, `(is)`, arrays of structs).

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/variant.cpp`
- **Purpose:** Implements variant type registry and lookup, plus variant serialization hook.
- **Important symbols/config:** `VariantTypeRegistry` default registrations (strings, integers, bool, `a{sv}`, `as`, `ObjectPath`, nested `Variant`), thread-safe map via `shared_timed_mutex`.
- **Dependencies:** `VariantHelperBase`, `Message`, signature conversion macros, map lookup helper.
- **Integration role:** Supplies runtime type-erased handlers for DBus `variant` payload encode/decode.
- **Risks:** Unsupported signatures resolve to null helper; UnixFD registration intentionally absent (commented), so variants containing FD are not default-supported.
- **Study notes:** Check where lookup failures are handled to avoid silent drop/crash when decoding unknown variant signatures.

## FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/variant.h`
- **Purpose:** Public boxed DBus variant type and registry API for registering/using typed variant payloads.
- **Important symbols/config:** `VariantTypeRegistry::registerType`, `lookupVariantType`, `registerVariantType`, `Variant::setData/dataAs/signature/writeToMessage`.
- **Dependencies:** `Message`, signature traits/macros, `VariantHelper` from `message.h`, logging.
- **Integration role:** Complements `Message` operators for dynamic-value DBus APIs (notably settings-like `a{sv}` patterns).
- **Risks:** `dataAs<T>()` uses assertion-based signature check (debug-time only); wrong type usage in release builds can be unsafe if unchecked externally.
- **Study notes:** Ensure callers validate `signature()` (or helper presence) before `dataAs<T>()`; inspect message-side `Variant` deserialization path for error handling.

