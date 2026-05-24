# Research: sources/base-system/systemd/src/libsystemd/sd-bus/fuzz-bus-match.options

Source group: `group-008694-3935d79b07ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-objects.c`
- **Purpose:** Core object registry and dispatch engine for `sd-bus`: registers object callbacks/vtables/enumerators/object-managers, resolves dynamic/fallback objects, handles method/property/introspection/ObjectManager requests, and emits object/property change signals.
- **Important symbols/config:** `bus_process_object()`, `object_find_and_run()`, `add_object_vtable_internal()`, `sd_bus_add_*` registration APIs, `introspect_path()`, `process_get_managed_objects()`, signal emitters (`sd_bus_emit_*`), `nodes_modified` restart loop, capability gating via `check_access()` + `CAPABILITY_SHIFT`.
- **Dependencies:** Heavy use of `bus-message`, `bus-introspect`, `bus-slot`, `bus-signature`, `bus-type`, `set/hashmap/ordered_set`, `strv`; async method path uses `sd_fiber`/`sd_future`.
- **Integration role:** This is the bridge between user-registered object model and incoming D-Bus traffic; also owns correctness of generated standard interface responses (`Properties`, `Introspectable`, `ObjectManager`, `Peer`).
- **Risks:** Re-entrancy/tree mutation complexity (`nodes_modified` loops), callback side effects during traversal, access defaulting to `CAP_SYS_ADMIN` when no explicit flags, duplicated interface merge/override rules for fallback trees, and fiber handlers bypassing `current_slot/current_userdata` introspection APIs by design.
- **Study notes:** Track three layers separately: node tree construction/GC, request dispatch (method/property/introspection), and signal serialization paths (`PropertiesChanged`, `InterfacesAdded/Removed`). The `find` callback + fallback prefix walk is key to dynamic object behavior.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-objects.h`
- **Purpose:** Public internal interface for object-dispatch helpers.
- **Important symbols/config:** `bus_vtable_next()`, `bus_vtable_has_names()`, `bus_process_object()`, `bus_node_gc()`, `introspect_path()`.
- **Dependencies:** `bus-forward.h` types.
- **Integration role:** Declares the cross-file entry points used by slot/disconnect and bus processing code.
- **Risks:** Minimal; mainly API coupling risk if signatures drift from implementation.
- **Study notes:** Use as map of the object subsystem’s externally consumed hooks.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-protocol.h`
- **Purpose:** D-Bus protocol constants (endianness, header fields, bus-name API flags/return codes).
- **Important symbols/config:** `BUS_NATIVE_ENDIAN`, message flags, header IDs, `RequestName`/`ReleaseName`/`StartServiceByName` enums.
- **Dependencies:** `<endian.h>`.
- **Integration role:** Shared protocol vocabulary across parser/serializer/state machine.
- **Risks:** Any mismatch with D-Bus spec breaks interoperability.
- **Study notes:** Useful reference when decoding raw headers and broker replies.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-signature.c`
- **Purpose:** Signature parser/validator for D-Bus type strings.
- **Important symbols/config:** `signature_element_length_internal()`, recursion limits (`array_depth`/`struct_depth` < 32), empty-struct rejection, dict-entry key-type/value-count checks, max length check (`SD_BUS_MAXIMUM_SIGNATURE_LENGTH`).
- **Dependencies:** `sd-bus-protocol.h`, `bus-type`.
- **Integration role:** Guards registration (`vtable` validation) and runtime type checks.
- **Risks:** Parser correctness is security-relevant; recursion/complex signatures are attack surface.
- **Study notes:** `signature_is_single()` and `signature_is_valid()` are used frequently in object/vtable validation paths.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-signature.h`
- **Purpose:** Signature validation API declarations.
- **Important symbols/config:** `signature_is_single/pair/valid`, `signature_element_length`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Contract used by object registration and message handling.
- **Risks:** Low; mostly header/API stability.
- **Study notes:** Keep aligned with `bus-signature.c` semantics on dict-entry allowance.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-slot.c`
- **Purpose:** Allocation, lifetime, disconnection, and metadata APIs for `sd_bus_slot`.
- **Important symbols/config:** `bus_slot_allocate()`, `bus_slot_disconnect()`, public getters/setters, floating ownership toggling (`sd_bus_slot_set_floating`).
- **Dependencies:** `bus-control`, `bus-objects`, `prioq`, `set`, internal list/hash structures.
- **Integration role:** Central cleanup path for all registration kinds (reply/filter/match/object/vtable/enumerator/object-manager).
- **Risks:** Cleanup ordering bugs can leak callbacks/matches; disconnect path mutates global bus state (`nodes_modified`, callback-modified flags). Property-removal path uses `v->x.method.member` in property case (layout-compatible but non-obvious).
- **Study notes:** Read with `bus-objects.c` to understand slot type-specific unlinking and node GC triggers.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-slot.h`
- **Purpose:** Slot allocation/disconnect declarations.
- **Important symbols/config:** `bus_slot_allocate()`, `bus_slot_disconnect()`.
- **Dependencies:** `bus-forward.h`.
- **Integration role:** Shared low-level lifecycle API.
- **Risks:** Low.
- **Study notes:** Thin facade over `bus-slot.c` core logic.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-socket.c`
- **Purpose:** Transport layer for socket connect/auth/read/write and state-machine transitions.
- **Important symbols/config:** auth handlers (`bus_socket_auth_verify_*`, `bus_socket_start_auth_*`), message framing (`bus_socket_read_message_need`), FD/CMSG processing (`bus_process_cmsg`), connect flow (`bus_socket_connect`, `connect_as`), watch-bind inotify fallback.
- **Dependencies:** many util modules (`fd`, `io`, `path`, `process`, `random`, `user`, `utf8`, etc.), `bus-message` parsing/building.
- **Integration role:** Converts raw socket bytes + ancillary data into queued `sd_bus_message`s and performs SASL-like handshake plus runtime I/O.
- **Risks:** High complexity around partial I/O, CMSG truncation (`MSG_CTRUNC` handling), auth state transitions, fork-based privilege drop in `connect_as`, and reconnect/watch-bind race windows.
- **Study notes:** Follow by state (`BUS_OPENING` → `BUS_AUTHENTICATING` → `BUS_RUNNING`), then by data path (auth buffer vs message buffer); `bus->prefer_readv/writev` fallback behavior is important for non-socket FDs.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-socket.h`
- **Purpose:** Public internal interface for socket transport operations.
- **Important symbols/config:** connect/exec/take-fd/auth start, read/write message, per-state processors, `bus_socket_auth_needs_write`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Entry points consumed by bus main loop/state engine.
- **Risks:** Low; mostly API coupling.
- **Study notes:** Use as a quick checklist of transport lifecycle functions.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-track.c`
- **Purpose:** Tracks ownership of bus service names and triggers a handler when tracked names disappear.
- **Important symbols/config:** `sd_bus_track` object, `BusTrackItem`, `MATCH_FOR_NAME`, `sd_bus_track_add_name/remove_name`, queue logic (`bus_track_add_to_queue`), async match install callback pair.
- **Dependencies:** `bus-error`, `bus-internal`, `hashmap`, logging, `sd-bus` APIs (`sd_bus_add_match_async`, `sd_bus_get_name_creds`).
- **Integration role:** Higher-level helper for lifetime coupling to remote peers/services.
- **Risks:** Async race handling is delicate (name may vanish between match install and creds query); iteration invalidation guarded by `modified` flag; recursive refcount mode must avoid overflow.
- **Study notes:** Queue semantics are subtle: handler runs only when tracked set becomes empty and object is in active list.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-track.h`
- **Purpose:** Internal dispatch/close hooks for track objects.
- **Important symbols/config:** `bus_track_dispatch()`, `bus_track_close()`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Called by bus core on dispatch cycles and bus shutdown.
- **Risks:** Low.
- **Study notes:** Behavior is defined in `bus-track.c`; header is intentionally minimal.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-type.c`
- **Purpose:** D-Bus type classification helpers, size/alignment mapping, and public validators for names/paths.
- **Important symbols/config:** `bus_type_is_valid/basic/trivial/container`, `bus_type_get_alignment/size`, `sd_bus_*_is_valid()` wrappers.
- **Dependencies:** `sd-bus.h`, `bus-internal.h` (name/path validators).
- **Integration role:** Shared primitive used by signature validation, message encoding/decoding, and vtable checks.
- **Risks:** Incorrect size/alignment tables can corrupt marshalling.
- **Study notes:** “trivial” here means fixed-size basic types (systemd terminology).

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-type.h`
- **Purpose:** Declarations for type helpers.
- **Important symbols/config:** type predicates and size/alignment accessors (`_const_` annotated).
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Cross-module utility contract.
- **Risks:** Low.
- **Study notes:** `_const_` indicates pure lookup semantics expected by callers/optimizers.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/fuzz-bus-match.c`
- **Purpose:** LibFuzzer harness for bus match parser/tree insertion/stringification/dump consistency.
- **Important symbols/config:** line-splitting input, `bus_match_parse()`, `bus_match_to_string()`, `bus_match_add()`, root node lifecycle.
- **Dependencies:** `bus-match`, fuzz helpers, optional memstream output gating via `SYSTEMD_FUZZ_OUTPUT`.
- **Integration role:** Regression/security testing for match grammar and tree manipulation.
- **Risks:** Good coverage for parser logic; less coverage for full runtime dispatch semantics.
- **Study notes:** It intentionally tolerates `-EINVAL`/`-ENOMEM` parse failures and continues, stressing incremental robustness.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/fuzz-bus-match.options`
- **Purpose:** Fuzzer runtime config.
- **Important symbols/config:** `max_len = 65536`.
- **Dependencies:** libFuzzer options parser.
- **Integration role:** Caps testcase size for harness above.
- **Risks:** Large enough for deep parser cases; may still miss very large pathological constructions.
- **Study notes:** Matches explicit size guard in harness.

## FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/fuzz-bus-message.c`
- **Purpose:** LibFuzzer harness for raw message parsing and dumping (text + JSON).
- **Important symbols/config:** `bus_message_from_malloc()`, ignore `-EBADMSG`, `sd_bus_message_dump()`, `sd_bus_message_dump_json()`, rewind check.
- **Dependencies:** `bus-message`, fuzz/env/memstream utilities.
- **Integration role:** Stress-tests decoder and dump paths against malformed/edge-case blobs.
- **Risks:** Primarily parser robustness; does not validate semantic dispatch behavior.
- **Study notes:** Useful for verifying parser non-crash guarantees and dump-path stability on odd but accepted messages.

