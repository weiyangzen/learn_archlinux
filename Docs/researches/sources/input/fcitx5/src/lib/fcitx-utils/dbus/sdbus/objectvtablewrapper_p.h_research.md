# Research: sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/objectvtablewrapper_p.h

Source group: `group-022577-5f84a4579a18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/bus.cpp`
- **Purpose**: Concrete `fcitx::dbus::Bus` backend on top of systemd `sd-bus`; manages connection lifecycle, event-loop attachment, match/filter/object registration, name ownership, and utility RPCs.
- **Important symbols/config**
  - `BusPrivate { sd_bus *bus_, EventLoop *eventLoop_ }` with RAII close/unref in destructor.
  - Constructors for `BusType` (`sd_bus_open_user/system/open`) and custom address (`sd_bus_new + sd_bus_set_address + sd_bus_start`).
  - `attachEventLoop()` only accepts `EventLoop::implementation()=="sd-event"`.
  - Name request flags map `RequestNameFlag` to `SD_BUS_NAME_*`.
  - `SDMessageCallback` converts `sd_bus_message*` to `Message` and invokes stored callback.
- **Dependencies**
  - Internal DBus abstractions: `bus.h`, `message.h`, `matchrule.h`, `objectvtable.h`.
  - Private glue: `bus_p.h`, `message_p.h`, `objectvtable_p_sdbus.h`.
  - External systemd APIs via `sd-bus-wrap.h` and `sd-event`.
- **Integration role**
  - Bridge between fcitx dbus-agnostic interface and sdbus backend (`impl()=="sdbus"`).
  - Works with `Message::call/callAsync`, vtable registration, and slot-based callback lifetime management.
- **Risks**
  - Callback exceptions call `std::abort()` (process-terminating on handler bug).
  - Non-`sd-event` loop unsupported and throws.
  - `path()/interface()` consumers in vtable side may assume registration state.
- **Study notes**
  - Trace slot ownership through `SDSlot/SDVTableSlot`.
  - Verify thread assumptions around bus usage and callback execution.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/bus_p.h`
- **Purpose**: Private support types for sdbus bus/message callbacks and slot RAII.
- **Important symbols/config**
  - `SDMessageCallback(...)` declaration shared by bus/message async paths.
  - `ScopedSDBusError`: RAII wrapper for `sd_bus_error`.
  - `SDSlot`: stores `MessageCallback` + `sd_bus_slot*`, unrefs slot in destructor.
  - `SDVTableSlot`: slot wrapper carrying `Bus*`, `path_`, `interface_`.
- **Dependencies**
  - Public dbus types (`bus.h`, `message.h`) and `sd-bus-wrap.h`.
- **Integration role**
  - Central lifetime glue ensuring `sd_bus_slot_set_userdata(nullptr)` then unref on destruction.
- **Risks**
  - Raw `Bus*` in `SDVTableSlot` is non-owning; depends on external lifetime discipline.
- **Study notes**
  - Confirm slot destruction order relative to bus destruction in callers.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/message.cpp`
- **Purpose**: Implements `fcitx::dbus::Message` marshaling/unmarshaling, sync/async calls, and container/variant handling on `sd_bus_message`.
- **Important symbols/config**
  - `toSDBusType(Container::Type)` maps fcitx container enum to D-Bus type chars.
  - `createReply()/createError()` for method return/error construction.
  - `call()` uses `sd_bus_call` + `ScopedSDBusError`; returns synthetic error `Message` on failure.
  - `callAsync()` registers `SDMessageCallback` into `SDSlot`.
  - Stream operators `<<`/`>>` for primitives, strings, `ObjectPath`, `Signature`, `UnixFD`, `Container`, `Variant`.
  - `lastError_` gates chaining (`operator bool`, early returns).
- **Dependencies**
  - Private internals (`message_p.h`, `bus_p.h`), variant registry (`variant.h`), fd wrapper (`unixfd.h`), systemd sd-bus.
- **Integration role**
  - Main serialization layer used by bus-level APIs and object vtable handlers.
- **Risks**
  - `errorName()/errorMessage()` dereference `sd_bus_message_get_error(d->msg_)` fields without explicit null check.
  - Variant read of unknown type skips value (`sd_bus_message_skip("v")`), potentially hiding unsupported payloads.
  - Error handling is stateful (`lastError_`); missed `resetError()` can propagate stale failure.
- **Study notes**
  - Check how variant type helpers are registered (`lookupVariantType`) elsewhere.
  - Review fd semantics (`UnixFD`) for duplication/ownership expectations.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/message_p.h`
- **Purpose**: Private `Message` storage and converters between raw sd-bus messages/errors and fcitx `Message`.
- **Important symbols/config**
  - `MessagePrivate` fields: `type_`, `msg_`, `error_`, `message_`, `lastError_`.
  - RAII `~MessagePrivate()` unrefs `sd_bus_message`.
  - `fromSDBusMessage(sdmsg, ref)` maps `SD_BUS_MESSAGE_*` to `MessageType`.
  - `fromSDError(sd_bus_error)` creates error-only `Message`.
- **Dependencies**
  - `message.h` and `sd-bus-wrap.h`.
- **Integration role**
  - Shared conversion path for bus callbacks, sync call replies, and method/property handlers.
- **Risks**
  - `fromSDError` stores pointers as strings; relies on valid `sd_bus_error` content at call time (currently immediate copy is safe).
- **Study notes**
  - Confirm all code paths set `type_` consistently for invalid/unknown message kinds.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/objectvtable_p_sdbus.h`
- **Purpose**: Private state for object-vtable backend mapping fcitx object methods/properties/signals to sd-bus vtable entries.
- **Important symbols/config**
  - `ObjectVTableBasePrivate` maps:
    - `methods_`: `name -> ObjectVTableMethod*`
    - `properties_`: `name -> ObjectVTableProperty*`
    - `sigs_`: `name -> ObjectVTableSignal*`
  - `toSDBusVTable(ObjectVTableBase *q)` declaration.
  - Holds active registration slot (`std::unique_ptr<SDVTableSlot> slot_`) and current message pointer (`msg_`).
- **Dependencies**
  - `objectvtable.h`, `sd-bus-wrap.h`.
- **Integration role**
  - Shared private contract used by `objectvtable_sdbus.cpp` and bus registration.
- **Risks**
  - Raw pointers in maps imply ownership lies elsewhere; dangling risk if caller removes entries incorrectly.
- **Study notes**
  - Validate how `msg_` is set/reset around callback execution in higher-level code.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/objectvtable_sdbus.cpp`
- **Purpose**: Builds sd-bus vtables from fcitx object definitions and dispatches method/property callbacks.
- **Important symbols/config**
  - `ObjectVTablePrivate`: caches built `std::vector<sd_bus_vtable>`, interns strings in `stringPool_`, tracks `hasVTable_`.
  - Callback adapters: `SDMethodCallback`, `SDPropertyGetCallback`, `SDPropertySetCallback`.
  - `PropertyOptionsToSDBusFlags()` currently maps `PropertyOption::Hidden -> SD_BUS_VTABLE_HIDDEN`.
  - `toSDBusVTable()` lazily builds vtable once under mutex.
  - `ObjectVTableBase` methods for add/find method/property/signal and slot registration state (`bus/path/interface/isRegistered`).
- **Dependencies**
  - `objectvtable.h`, `bus_p.h`, `message_p.h`, C wrapper helpers (`objectvtablewrapper_p.h`), sd-bus.
- **Integration role**
  - Core server-side exposure path for dbus objects in this backend.
- **Risks**
  - Callback exceptions abort process.
  - `path()`/`interface()` dereference `d->slot_` without local null guard; caller must ensure registered state.
  - Vtable build is one-shot (`hasVTable_`); dynamic post-registration schema changes may not reflect.
- **Study notes**
  - Inspect how/when `privateDataForType()` invalidates across type reuse.
  - Review thread-safety assumptions between registration and dispatch.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/objectvtablewrapper.c`
- **Purpose**: C wrappers returning `sd_bus_vtable` values from systemd macros.
- **Important symbols/config**
  - `vtable_start`, `vtable_method`, `vtable_signal`, `vtable_property`, `vtable_writable_property`, `vtable_end`.
  - Wraps macro invocations (`SD_BUS_*`) into callable functions.
- **Dependencies**
  - `objectvtablewrapper_p.h`, `sd-bus-wrap.h`.
- **Integration role**
  - Enables C++ code to construct vtables via functions instead of macro-only forms, simplifying generic assembly.
- **Risks**
  - Thin wrapper; correctness depends fully on passed signatures/flags and systemd macro semantics.
- **Study notes**
  - Useful place to add compatibility shims if systemd macro API changes.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/objectvtablewrapper_p.h`
- **Purpose**: C linkage declarations for vtable wrapper functions.
- **Important symbols/config**
  - `extern "C"` guard for C++ callers.
  - Declares function signatures matching `sd_bus_vtable` constructors.
- **Dependencies**
  - `sd-bus-wrap.h`, std C integer/size headers.
- **Integration role**
  - Shared interface between C implementation (`objectvtablewrapper.c`) and C++ vtable builder code.
- **Risks**
  - API drift between declaration and implementation would break at compile/link time.
- **Study notes**
  - Keep this stable if backend codegen or ABI-sensitive modules consume it.

### `sources/input/fcitx5/src/lib/fcitx-utils/dbus/sdbus/sd-bus-wrap.h`
- **Purpose**: Centralized include wrapper for required systemd sd-bus/sd-event headers.
- **Important symbols/config**
  - Coverity-specific include-level workaround:
    - `#if defined(__COVERITY__) && !defined(__INCLUDE_LEVEL__)`
    - defines `__INCLUDE_LEVEL__ 2`
- **Dependencies**
  - systemd headers: `sd-bus-protocol.h`, `sd-bus-vtable.h`, `sd-bus.h`, `sd-event.h`.
- **Integration role**
  - Single include surface for this backend; reduces include churn and tooling issues.
- **Risks**
  - Build portability tied to systemd dev headers availability/version.
- **Study notes**
  - Check project build files for feature detection/fallback when systemd components are missing.

