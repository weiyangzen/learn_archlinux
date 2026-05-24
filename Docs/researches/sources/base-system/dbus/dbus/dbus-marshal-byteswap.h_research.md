# Research: sources/base-system/dbus/dbus/dbus-marshal-byteswap.h

Source group: `group-001422-ce4a45064171`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/dbus/dbus-mainloop.c`
- **Purpose**: Implements D-Bus internal event loop (`DBusLoop`) for watch FDs, timeouts, and deferred connection dispatch.
- **Important symbols/config**:
  - `struct DBusLoop`: refcount, watch hash (`DBusPollable -> DBusList*`), `DBusPollableSet`, timeout list, recursion `depth`, `need_dispatch`, OOM watch handling flags.
  - Core APIs: `_dbus_loop_add/remove/toggle_watch`, `_dbus_loop_add/remove_timeout`, `_dbus_loop_iterate`, `_dbus_loop_run/quit`, `_dbus_loop_dispatch/queue_dispatch`.
  - OOM behavior: `_dbus_get_oom_wait()` (500ms unless embedded tests), `_dbus_wait_for_memory()`, `_dbus_watch_get/set_oom_last_time`.
- **Dependencies**: `dbus-hash`, `dbus-list`, `dbus-pollable-set`, `dbus-timeout`, `dbus-watch`, `DBusConnection` dispatch API, monotonic time helpers.
- **Integration role**: Bridges transport readiness + timeout expiry into connection dispatch; reused by daemon/test internals as a generic poll/dispatch driver.
- **Risks**:
  - Callback mutation complexity (`callback_list_serial`, `depth`) can cause restart/starvation patterns (explicit FIXME notes watch starvation risk).
  - O(n) timeout scans each iteration; scalability concern with many timeouts.
  - Correctness relies on watch lifecycle discipline (remove before invalidate assertion).
- **Study notes**: Trace `_dbus_loop_iterate()` control flow first; it centralizes poll timeout calculation, timeout firing, watch callbacks, OOM re-enable logic, then dispatch.

## `sources/base-system/dbus/dbus/dbus-mainloop.h`
- **Purpose**: Internal interface for `DBusLoop`.
- **Important symbols/config**:
  - Opaque `DBusLoop`.
  - Lifecycle/run APIs and watch/timeout/dispatch mutators.
  - `_dbus_clear_loop()` inline helper for pointer cleanup.
- **Dependencies**: `dbus/dbus.h` (types like `DBusWatch`, `DBusTimeout`, `DBusConnection`).
- **Integration role**: Contract used by internal components needing loop integration without exposing implementation details.
- **Risks**: Internal/private API; misuse of ownership/refcount or callback registration order can break runtime assumptions.
- **Study notes**: Use alongside `.c` to map ownership semantics (`_ref/_unref`, queued dispatch refs).

## `sources/base-system/dbus/dbus/dbus-marshal-basic.c`
- **Purpose**: Core primitive marshalling/demarshalling for D-Bus wire format (basic types, fixed arrays, alignment, byte-order conversion).
- **Important symbols/config**:
  - Static alignment/size assertions for ABI assumptions.
  - Pack/unpack helpers: `pack_{2,4,8}_octets`, `_dbus_unpack_uint16/32`.
  - Main APIs: `_dbus_marshal_write_basic`, `_dbus_marshal_read_basic`, `_dbus_marshal_set_basic`, `_dbus_marshal_write_fixed_multi`, skip helpers, `_dbus_type_get_alignment`, `_dbus_type_to_string`.
  - Byte swap utility: `_dbus_swap_array`.
  - Embedded tests (`DBUS_ENABLE_EMBEDDED_TESTS`) include round-trip coverage for many types.
- **Dependencies**: `dbus-string`, signature helpers, protocol typecodes, endian macros from `dbus-marshal-basic.h`, internal assertions/logging.
- **Integration role**: Foundational serialization layer used by higher-level header/message/body marshalling and validation paths.
- **Risks**:
  - Strict aliasing/alignment sensitivity (mitigated via assertions/volatile patterns; still architecture-sensitive).
  - In-place `set_string/set_signature` can shift lengths without re-aligning subsequent data (explicit caution in comments).
  - Bounds safety depends on callers providing validated offsets/type context.
- **Study notes**: Focus first on alignment rules (`_DBUS_ALIGN_VALUE`) and how string/signature differ from fixed-width types; many later modules assume this behavior exactly.

## `sources/base-system/dbus/dbus/dbus-marshal-basic.h`
- **Purpose**: Endianness macros + public/private declarations for primitive marshalling helpers.
- **Important symbols/config**:
  - `DBUS_COMPILER_BYTE_ORDER` from `WORDS_BIGENDIAN`.
  - Constant/runtime swap macros for 16/32/64-bit values.
  - TO/FROM LE/BE conversion macro family.
  - Optional macro fast-paths when `DBUS_DISABLE_ASSERT` is set.
  - Function declarations for read/write/set/skip/type helpers.
- **Dependencies**: `dbus-protocol.h`, `dbus-types.h`, `dbus-arch-deps.h`, `dbus-string.h`, optional `<byteswap.h>`.
- **Integration role**: Shared low-level contract for all marshalling codepaths; centralizes byte-order policy.
- **Risks**: Macro-heavy API can hide type-cast pitfalls; build-time config (`WORDS_BIGENDIAN`, asserts on/off) changes behavior/perf characteristics.
- **Study notes**: Keep this header open while reading marshalling `.c` files; conversion macros explain most data-path transformations.

## `sources/base-system/dbus/dbus/dbus-marshal-byteswap.c`
- **Purpose**: In-place byte-order conversion for already-marshaled message bodies based on a signature/type-reader walk.
- **Important symbols/config**:
  - `byteswap_body_helper(...)`: recursive walker for all D-Bus types (basic, arrays, structs, variants).
  - `_dbus_marshal_byteswap(...)`: entry point; no-op if byte order unchanged.
- **Dependencies**: `dbus-marshal-recursive` type readers, `dbus-marshal-basic` swap helpers/alignment, `dbus-signature`.
- **Integration role**: Used when messages/headers need conversion between sender/receiver byte order while preserving wire-layout semantics.
- **Risks**:
  - Correctness tightly coupled to validated signatures and accurate array lengths.
  - Pointer arithmetic and recursive descent make malformed input dangerous unless pre-validated.
- **Study notes**: Examine array/variant branches; they combine dynamic signature handling with alignment-sensitive pointer movement.

## `sources/base-system/dbus/dbus/dbus-marshal-byteswap.h`
- **Purpose**: Declaration for header/body byte-swap API.
- **Important symbols/config**: `_dbus_marshal_byteswap(...)` with signature slice + old/new endianness + target buffer position.
- **Dependencies**: protocol constants, recursive marshalling types.
- **Integration role**: Small interface layer consumed by header/message code to request canonical endianness transformation.
- **Risks**: Caller must provide correct signature/offset context; function assumes structurally valid data.
- **Study notes**: Pair with `.c` and `dbus-marshal-recursive` reader semantics for full understanding.

## `sources/base-system/dbus/dbus/dbus-marshal-header.c`
- **Purpose**: Constructs, mutates, validates, loads, caches, and byte-swaps D-Bus message headers.
- **Important symbols/config**:
  - Static signature/path/interface constants and fixed offsets (`BYTE_ORDER_OFFSET`, `FIELDS_ARRAY_LENGTH_OFFSET`, etc.).
  - Field type map `_dbus_header_field_types[]` + `EXPECTED_TYPE_OF_FIELD`.
  - Padding management (`reserve_header_padding`, `correct_header_padding`) and cache invalidation/revalidation.
  - Major APIs: `_dbus_header_create`, `_dbus_header_have_message_untrusted`, `_dbus_header_load`, `_dbus_header_set/get/delete_field_*`, `_dbus_header_byteswap`, `_dbus_header_remove_unknown_fields`.
  - Validation path checks protocol version, field duplicates/types, mandatory fields by message type, local path/interface restrictions, serial constraints.
- **Dependencies**: `dbus-marshal-header.h`, recursive marshal reader/writer, byteswap, body validator (`dbus-marshal-validate`), string validators (bus/interface/member/error/path).
- **Integration role**: Gatekeeper for wire-level header correctness and compatibility; central to trusted/untrusted message ingestion.
- **Risks**:
  - Complex mutable state (header bytes + field cache + padding) can desync if mutation paths skip invalidation.
  - Security-relevant parsing: length arithmetic, unknown fields, duplicate field handling.
  - Behavior differs by validation mode (trusted vs untrusted), so call-site discipline matters.
- **Study notes**: Read in three passes: (1) header layout constants, (2) create/mutate flow, (3) untrusted validation/load flow.

## `sources/base-system/dbus/dbus/dbus-marshal-header.h`
- **Purpose**: Data model + API declarations for header marshalling/validation operations.
- **Important symbols/config**:
  - `DBusHeaderField.value_pos` cache with sentinel values `_UNKNOWN`/`_NONEXISTENT`.
  - `struct DBusHeader`: `DBusString data`, per-field cache array, `padding` bitfield.
  - Rich API surface for init/create/load/update field access, flags, byteswap, unknown field stripping.
  - Inline header diagram documents exact wire layout and semantic offsets.
- **Dependencies**: `dbus-marshal-basic.h`, `dbus-marshal-validate.h`.
- **Integration role**: Canonical interface for message-header lifecycle across transport/message layers.
- **Risks**: Consumers must respect alignment/layout semantics and expected field types; misuse can produce invalid wire headers.
- **Study notes**: The comment diagram is high-value; use it to map every offset and length check in `dbus-marshal-header.c`.

