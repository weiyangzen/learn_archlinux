# Research: sources/base-system/systemd/src/libsystemd/sd-bus/bus-message.h

Source group: `group-008693-9e11ff75de8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/libsystemd/sd-bus/bus-match.c`
- **Purpose**: Implements sd-bus match-rule lifecycle and dispatch engine: parse textual match rules, normalize/sort components, build/remove a match tree, run callbacks for matching messages, and classify match scope (`GENERIC/LOCAL/DRIVER`).
- **Important symbols/configuration**:
  - Tree/node helpers: `BUS_MATCH_IS_COMPARE()`, `BUS_MATCH_CAN_HASH()`, `bus_match_node_free()`, `bus_match_node_maybe_free()`.
  - Matching logic: `value_node_test()` (runtime matching, includes special sender semantics and namespace/path patterns) vs `value_node_same()` (exact match identity for dedup).
  - Dispatcher: `bus_match_run()` recursively traverses tree, uses hash fast-path for hashable compare nodes, rewinds message before callback, enforces callback gating (`install_slot`, `after`, `last_iteration`), and aborts traversal if callbacks modified.
  - Rule parsing/serialization: `bus_match_node_type_from_string()`, `bus_match_parse()`, `bus_match_to_string()`, `bus_match_node_type_to_string()`.
  - Tree mutation: `bus_match_add_compare_value()`, `bus_match_add_leaf()`, `bus_match_add()`, `bus_match_remove()`, `bus_match_free()`.
  - Scope classifier: `bus_match_get_scope()`.
- **Dependencies**:
  - `bus-message.*` for message metadata and argument extraction (`bus_message_get_arg`, `bus_message_get_arg_strv`, `sd_bus_message_rewind`).
  - Hashing/sorting/string utilities (`hashmap`, `typesafe_qsort`, `strv`, path/namespace pattern helpers).
  - `bus-internal.h`/slot callback state (iteration counters, callback mutation flags).
- **Integration role**:
  - Core of incoming-message subscription routing in libsystemd’s D-Bus layer.
  - Bridges user-provided AddMatch strings to efficient runtime callback execution.
  - Relies on parsed message header/body fields populated by `bus-message.c`.
- **Risks / edge cases**:
  - Sender matching degrades when well-known-name creds are unavailable (commented fallback “hope dbus-daemon…”), so semantics can be less strict off-kdbus.
  - Traversal is mutation-sensitive (`match_callbacks_modified` short-circuit), making callback-side tree edits correctness-critical.
  - Parser is strict about duplicate keys and quoting/escaping; malformed but common variants may fail with `-EINVAL`.
- **Study notes**:
  - Read the top-of-file tree example first; it explains structure better than API names.
  - Trace `bus_match_parse()` → sorted components → `bus_match_add()` to understand deterministic tree shape.
  - For runtime behavior, follow `bus_match_run()` with focus on hash path vs linear path and callback gating fields.

## `sources/base-system/systemd/src/libsystemd/sd-bus/bus-match.h`
- **Purpose**: Public/internal contract for bus match subsystem data structures and APIs.
- **Important symbols/configuration**:
  - `BusMatchNodeType`: root/value/leaf + compare dimensions (`sender`, `type`, `path`, `arg*`, `arg*path`, `arg*namespace`, `arg*has`) with explicit 0..63 ranges.
  - `BusMatchCallback`: callback pointers, install tracking (`install_slot`), iteration suppression (`last_iteration`), non-retroactive barrier (`after`), match string, backpointer to leaf.
  - `BusMatchNode`: intrusive tree links with union payload (`value`, `leaf`, or compare `Hashmap *children`).
  - `BusMatchComponent`: normalized parsed match key-value pair.
  - `BusMatchScope`: `GENERIC`, `LOCAL`, `DRIVER`.
- **Dependencies**:
  - `bus-forward.h` for forward types (`sd_bus`, `sd_bus_slot`, `sd_bus_message`).
  - `Hashmap` type (through included headers chain).
- **Integration role**:
  - Defines ABI expectations between parser/tree engine (`bus-match.c`) and bus core/callback machinery.
- **Risks / edge cases**:
  - Enum range math is relied on heavily in switch ranges and arithmetic offsets; edits must preserve contiguous layout.
  - `match_node` backpointer lifecycle must stay synchronized with add/remove to avoid stale callback state.
- **Study notes**:
  - Keep this header open while reading `bus-match.c`; many range-based switch cases depend on exact enum ordering.

## `sources/base-system/systemd/src/libsystemd/sd-bus/bus-message.c`
- **Purpose**: Full D-Bus message construction, sealing, parsing, validation, container traversal, read/write APIs, fd/memfd handling, and remarshal utilities for `sd_bus_message`.
- **Important symbols/configuration**:
  - Lifetime/memory core: `message_free_part()`, `message_reset_parts()`, `message_free()`, dual ref model (`sd_bus_message_ref/unref` + queued refs).
  - Header/field build+parse: `message_extend_fields()`, `message_append_field_*()`, `message_parse_fields()`, strict header validation and required fields by message type.
  - Body growth and layout: `message_extend_body()` with alignment/padding, body split into `BusMessageBodyPart` chain, optional memfd-backed parts.
  - Serialization API: `sd_bus_message_append_basic()`, `sd_bus_message_append[v]()`, container open/close helpers for array/variant/struct/dict.
  - Deserialization API: `sd_bus_message_read_basic()`, `sd_bus_message_read[v]()`, `sd_bus_message_skip()`, container enter/exit/peek.
  - Sealing/finalization: `sd_bus_message_seal()` adds signature/fd header fields, validates enforced reply signature, sets serial/timeout, optionally seals memfd payload parts.
  - Argument extraction helpers used by matcher: `bus_message_get_arg()`, `bus_message_get_arg_strv()`.
  - Safety flags: `poisoned` state for allocation/consistency failures; `sensitive` data zeroization paths.
- **Dependencies**:
  - Type/signature validators (`bus-signature.h`, `bus-type.h`, UTF-8 checks, object path/interface/member/service validators).
  - FD/memfd utilities, iovec helpers, logging, memory/string utilities.
  - Protocol constants and byte-order helpers from `bus-protocol.h` + header macros.
- **Integration role**:
  - Canonical wire-format boundary for sd-bus: incoming bytes → validated structured message; outgoing message object → sealed wire payload.
  - Feeds matcher (`bus-match.c`) through header pointers (`sender/interface/member/path`) and typed argument accessors.
  - Supports higher-level method-call/reply/error convenience APIs.
- **Risks / edge cases**:
  - Complex container/signature state machine: mismatched open/close or signature drift returns protocol-style errors (`-ENXIO`, `-EBUSY`, `-EBADMSG`).
  - `got_ctrunc` fd truncation handling intentionally permissive in one direction; misuse could surface later as read-time fd index errors.
  - `poisoned` transitions are sticky; once set, many operations fail with `-ESTALE`.
  - Mixed bus queued-reference behavior can leak via cross-bus cyclic enqueue (explicitly documented).
  - Memfd sealing/mapping logic is subtle; wrong assumptions about mapped writable state can break sensitive data guarantees.
- **Study notes**:
  - Start from `sd_bus_message_new*()` + `sd_bus_message_seal()` for write path.
  - Then follow `bus_message_from_malloc()` + `message_parse_fields()` + `sd_bus_message_read*()` for read path.
  - Treat container stack handling (`BusTypeStack`, enter/exit APIs) as a separate subsystem; it underpins all variadic read/append operations.

## `sources/base-system/systemd/src/libsystemd/sd-bus/bus-message.h`
- **Purpose**: Internal structure/layout contract and inline helpers for `sd_bus_message` wire/header/body handling.
- **Important symbols/configuration**:
  - Wire header struct: `BusMessageHeader` (`endian/type/flags/version/body_size/serial/fields_size`).
  - Parse/write state structs: `BusMessageContainer`, `BusMessageBodyPart`.
  - Main object: `struct sd_bus_message` with dual refs (`n_ref`, `n_queued`), header/body bookkeeping, fd table, container stack, signature cache, timeout, header offsets, read counter.
  - Endianness/cookie/size helpers: `BUS_MESSAGE_NEED_BSWAP*`, `BUS_MESSAGE_COOKIE()`, `BUS_MESSAGE_SIZE()`, `BUS_MESSAGE_BODY_BEGIN()`, `BUS_MESSAGE_FIELDS()`.
  - Exported internal helpers: blob export/import, arg accessors, map/unmap part, remarshal, synthetic errors, sender presets.
- **Dependencies**:
  - Protocol/type headers (`sd-bus-protocol.h`, `bus-protocol.h`), creds (`bus-creds.h`), memory/util macros.
- **Integration role**:
  - Defines invariants consumed by `bus-message.c` and matcher/call-dispatch code elsewhere in sd-bus.
  - Macros provide safe size/arithmetic boundaries used during serialization/parsing.
- **Risks / edge cases**:
  - Bitfields and mutable pointers (`path/interface/...`) depend on careful pointer adjustment after realloc.
  - Struct field invariants are implicit; external edits can easily desynchronize with parser/writer assumptions.
- **Study notes**:
  - Use this header as a map of message state machine data when stepping through `bus-message.c`.
  - Pay special attention to `n_body_parts`, `rindex`, container indices, and `header_offsets`; these drive most subtle bugs.

