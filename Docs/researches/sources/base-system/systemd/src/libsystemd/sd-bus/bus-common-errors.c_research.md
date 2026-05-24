# Research: sources/base-system/systemd/src/libsystemd/sd-bus/bus-common-errors.c

Source group: `group-008692-0d401914fe42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-common-errors.c`
- **Purpose:** Registers `bus_common_errors[]`, a large D-Bus error-name ↔ `errno` mapping table for systemd service families (`systemd1`, `machine1`, `login1`, `resolve1`, `home1`, etc.).
- **Important symbols/config:** `BUS_ERROR_MAP_ELF_REGISTER`, `SD_BUS_ERROR_MAP(...)`, `SD_BUS_ERROR_MAP_END`.
- **Dependencies:** `sd-bus.h`, local constants from `bus-common-errors.h`, map macros from `bus-error.h`.
- **Integration role:** Contributes entries into the linker section consumed by bus error translation (`sd_bus_error_get_errno`, etc.).
- **Risks/study notes:** Header defines and map entries can drift (some names in header are not mapped here). A few mappings are semantically non-obvious (e.g., some “not found” cases mapped to non-`ENOENT`), so client behavior should rely on documented API semantics, not assumptions.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-common-errors.h`
- **Purpose:** Central string constants for systemd-specific D-Bus error names.
- **Important symbols/config:** `BUS_ERROR_*` defines across domains; `_BUS_ERROR_DNS` prefix builder for DNS error names; `BUS_ERROR_MAP_ELF_USE(bus_common_errors)`.
- **Dependencies:** `bus-error.h` for ELF map usage macro.
- **Integration role:** Shared source of canonical error-name strings for services and mapping tables.
- **Risks/study notes:** This header is broader than the map in `.c`; unmapped constants fall back to generic handling unless mapped elsewhere.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-container.c`
- **Purpose:** Connects sd-bus sockets into container/namespace context, resolving machine leaders and entering namespaces when needed.
- **Important symbols/config:** `container_get_leader()`, `bus_container_connect_namespace()`, `bus_container_connect_socket()`.
- **Dependencies:** namespace/process/path/env parsing helpers (`namespace_open/fork`, `parse_env_file`, `parse_pid`, `runtime_directory_generic`, socket helpers).
- **Integration role:** Used when bus targets a machine or PID namespace (`b->machine` / `b->nspid`) to establish D-Bus transport.
- **Risks/study notes:** Namespace/leader PID can race with process lifetime; class must be `"container"`; returns `1` for async `-EINPROGRESS` path; explicit errno propagation from child via pipe is critical.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-container.h`
- **Purpose:** Internal declarations for container leader lookup and namespace socket connect.
- **Important symbols/config:** `container_get_leader(...)`, `bus_container_connect_socket(sd_bus *b)`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Narrow internal API boundary for container-aware transport setup.
- **Risks/study notes:** Caller must ensure `sd_bus` fields (`nspid`, `machine`, socket state) are prepared correctly.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-control.c`
- **Purpose:** High-level control-plane operations on D-Bus connection: request/release names, list names, query creds, add/remove matches, machine-id lookup.
- **Important symbols/config:** `sd_bus_request_name*`, `sd_bus_release_name*`, `sd_bus_list_names`, `sd_bus_get_name_creds`, `sd_bus_get_owner_creds`, `bus_add_match_internal*`, `sd_bus_get_name_machine_id`.
- **Dependencies:** message/call primitives, `bus-internal` validators/state, `pidref` and creds augmentation.
- **Integration role:** Implements most “management” APIs on top of core method-call transport.
- **Risks/study notes:**  
  - Fallback path from `GetConnectionCredentials` to legacy per-field methods handles older bus daemons.  
  - Authorization-sensitive logic disables augmentation on non-local links.  
  - Async default handlers can force bus closing on protocol surprises/errors.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-control.h`
- **Purpose:** Internal prototypes for match-rule add/remove helpers.
- **Important symbols/config:** `bus_add_match_internal`, `bus_add_match_internal_async`, `bus_remove_match_internal`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Shared internal control helper API for match management.
- **Risks/study notes:** Async remove is fire-and-forget by design; callers should not assume confirmed removal.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-convenience.c`
- **Purpose:** Convenience wrappers for common send/call/reply/property/match/credential operations.
- **Important symbols/config:** `sd_bus_emit_signal*`, `sd_bus_call_method*`, `sd_bus_reply_method_*`, `sd_bus_get_property*`, `sd_bus_set_property*`, `sd_bus_query_sender_*`, `sd_bus_match_signal*`.
- **Dependencies:** core message API, signature/type validators, `bus-internal` state/origin checks.
- **Integration role:** User-facing ergonomic layer reducing boilerplate for standard D-Bus patterns.
- **Risks/study notes:** Privilege checks explicitly reject augmented creds for auth decisions (avoids `/proc` race-based trust); no-reply methods intentionally become no-ops for replies.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-creds.c`
- **Purpose:** Implements `sd_bus_creds` lifecycle, getters, capability checks, and augmentation from process metadata (`/proc`, cgroup, audit, tty, SELinux).
- **Important symbols/config:** `sd_bus_creds_ref/unref`, `bus_creds_new`, `bus_creds_add_more`, many `sd_bus_creds_get_*`, `sd_bus_creds_has_*_cap`.
- **Dependencies:** pidref, procfs readers, cgroup/audit/capability utilities, label helpers.
- **Integration role:** Backend for credential introspection used by control/convenience paths and dumps.
- **Risks/study notes:**  
  - Augmentation is best-effort with privilege-aware partial failures.  
  - Strong PID/TID revalidation attempts to reduce TOCTOU issues.  
  - Embedded-vs-allocated creds refcount model is subtle and easy to misuse in modifications.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-creds.h`
- **Purpose:** Defines internal `sd_bus_creds` struct layout and augmentation APIs.
- **Important symbols/config:** `sd_bus_creds` fields, `SD_BUS_CREDS_INIT_FIELDS`, `bus_creds_add_more`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Shared internal contract for credential storage and enrichment.
- **Risks/study notes:** Field/mask coupling is strict; adding new credential bits requires synchronized getter/dump/augmentation updates.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-dump-json.c`
- **Purpose:** Converts D-Bus message payload (and optionally header) into `sd_json_variant`.
- **Important symbols/config:** `sd_bus_message_dump_json`, recursive transformers (`json_transform_one`, array/variant/dict helpers).
- **Dependencies:** bus message traversal API, json util builders, time util.
- **Integration role:** Structured debug/export path suitable for machine processing.
- **Risks/study notes:** Dict keys that are non-string basic types are stringified; invalid/unsupported type states return `-EINVAL` with debug logging.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-dump.c`
- **Purpose:** Human-readable message dump, credential dump, and PCAPNG frame/header emitters.
- **Important symbols/config:** `sd_bus_message_dump`, `bus_creds_dump`, `bus_pcap_header`, `bus_message_pcap_frame`.
- **Dependencies:** message/type helpers, ANSI formatting, capability naming, pcapng structs.
- **Integration role:** Core observability/debug tooling for sd-bus traffic and metadata.
- **Risks/study notes:** Dumps raw strings/metadata for diagnostics; sensitive fields can appear in logs/captures if used in production contexts.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-dump.h`
- **Purpose:** Declarations for dump and PCAP export helpers.
- **Important symbols/config:** `bus_creds_dump`, `bus_pcap_header`, `bus_message_pcap_frame`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Internal include surface for dump utilities.
- **Risks/study notes:** None beyond caller-controlled output handling.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-error.c`
- **Purpose:** Error translation and lifecycle: D-Bus name ↔ errno mapping, error object creation/copy/move/formatting, custom map registration.
- **Important symbols/config:** `bus_standard_errors[]`, `sd_bus_error_set*`, `sd_bus_error_get_errno`, `sd_bus_error_add_map`, ELF map section scanning.
- **Dependencies:** errno name tables/utilities, UTF-8 escaping, allocator/string helpers.
- **Integration role:** Centralized error semantics used across all sd-bus API layers.
- **Risks/study notes:** Global `additional_error_maps` is mutable process-wide state; map correctness and non-duplication are key for stable errno behavior.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-error.h`
- **Purpose:** Internal error macros/contracts, including ELF-section registration helpers for error maps.
- **Important symbols/config:** `BUS_ERROR_MAP_ELF_REGISTER`, `BUS_ERROR_MAP_ELF_USE`, `BUS_ERROR_MAP_END_MARKER`, `bus_error_message(...)`.
- **Dependencies:** `sd-bus-protocol.h`, `errno-util.h`, `sd-forward.h`.
- **Integration role:** Enables compile/link-time map aggregation across compilation units.
- **Risks/study notes:** Requires at least one `BUS_ERROR_MAP_ELF_USE(...)` reference to keep map symbols from being dropped by linker GC.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-forward.h`
- **Purpose:** Forward declarations for internal sd-bus types to reduce include coupling.
- **Important symbols/config:** typedefs for auth/state/slot/message/node/introspection structures.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Shared lightweight type visibility across many internal headers.
- **Risks/study notes:** Mostly structural; mismatches with real definitions would break ABI/internal contracts.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-future.c`
- **Purpose:** Bridges async bus calls with `sd_future` and fiber suspension/resume.
- **Important symbols/config:** `BusFuture`, `bus_call_future`, `future_get_bus_reply`, `bus_call_suspend`, `bus_future_handler`.
- **Dependencies:** `sd-future`, bus async call API, fiber runtime expectations.
- **Integration role:** Async composition layer that preserves full reply message while exposing resolve status (`0`/`-errno`).
- **Risks/study notes:** Cancellation/timeout semantics depend on future state; callers must handle “resolved error reply” vs “no reply arrived” distinction.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-future.h`
- **Purpose:** Prototypes for future-based bus call utilities.
- **Important symbols/config:** `bus_call_future`, `future_get_bus_reply`, `bus_call_suspend`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Internal API for coroutine/fiber-aware call paths.
- **Risks/study notes:** Valid only with matching `bus_future_ops`-created futures.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-internal.c`
- **Purpose:** Core validation/parsing utilities for names/paths/patterns, message type conversion, address escaping, and generic error-reply helper.
- **Important symbols/config:** `object_path_is_valid`, `service_name_is_valid`, `interface_name_is_valid`, pattern checkers, `bus_maybe_reply_error`.
- **Dependencies:** string/ascii helpers, logging, escaping, error helpers.
- **Integration role:** Foundational utilities used throughout sd-bus to enforce protocol constraints.
- **Risks/study notes:** Pattern semantics (`simple` vs `complex`) are subtle and security-relevant for match/filter logic.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-internal.h`
- **Purpose:** Primary internal sd-bus definitions: `sd_bus`, `sd_bus_slot`, states, limits, helper macros/prototypes.
- **Important symbols/config:** `BusState`, `BUS_IS_OPEN`, `SD_BUS_VTABLE_METHOD_FIBER`, queue/buffer limits, timeout constants, full struct field map.
- **Dependencies:** many internal modules (`bus-match`, kernel/memfd, runtime-scope, socket util, pidref, etc.).
- **Integration role:** Central coordination header tying together transport, dispatch, auth, events, callbacks, and object registry.
- **Risks/study notes:** High-complexity stateful object; modifications require careful invariants across event loop, callbacks, and lifecycle/ownership rules.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-introspect.c`
- **Purpose:** Builds D-Bus introspection XML from registered vtables and child nodes.
- **Important symbols/config:** default interface XML snippets, `introspect_begin/write_*/finish`, flag-to-annotation mapping.
- **Dependencies:** vtable/signature helpers, ordered set, memstream utilities.
- **Integration role:** Runtime implementation of `org.freedesktop.DBus.Introspectable.Introspect`.
- **Risks/study notes:** Relies on valid names/signatures from vtables; trusted/untrusted mode affects `Privileged` annotation emission.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-introspect.h`
- **Purpose:** Introspection builder state + API declarations.
- **Important symbols/config:** `BusIntrospect` struct (`MemStream`, interface cursor, trust flag), writer/finalizer functions.
- **Dependencies:** `bus-forward.h`, `memstream-util.h`.
- **Integration role:** Encapsulates XML generation lifecycle.
- **Risks/study notes:** Caller must pair begin/finish or begin/done for cleanup safety.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-kernel.c`
- **Purpose:** Small kernel-facing helpers for memfd mapping lifecycle.
- **Important symbols/config:** `close_and_munmap`, `bus_flush_memfd`.
- **Dependencies:** mmap/munmap, fd utilities, page alignment helpers, `sd_bus` memfd cache fields.
- **Integration role:** Cleanup path for memfd-backed message body caching.
- **Risks/study notes:** Uses `assert_se(munmap(...) >= 0)`; unexpected mapping corruption could hard-fail in assert-enabled builds.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-bus/bus-kernel.h`
- **Purpose:** Memfd cache constants, structure, and kernel-helper declarations.
- **Important symbols/config:** `MEMFD_CACHE_MAX`, `MEMFD_CACHE_ITEM_SIZE_MAX`, `MEMFD_MIN_SIZE`, `struct memfd_cache`.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Shared policy/config for when/how sd-bus uses memfd transport buffers.
- **Risks/study notes:** Tuning constants affect memory footprint vs copy overhead tradeoff for large message payloads.

