# Research: sources/base-system/systemd/man/sd_bus_interface_name_is_valid.xml

Source group: `group-008440-ef2c6baf51c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/man/sd-login.xml`
- **Purpose:** Overview manpage for `sd-login` APIs (`<systemd/sd-login.h>`) to passively inspect seats, sessions, and users.
- **Key symbols/config:** References core APIs (`sd_pid_get_session`, `sd_uid_get_state`, `sd_login_monitor_new`, etc.); `conditional='HAVE_PAM'`; seat naming constraints and `seat0` default semantics.
- **Dependencies:** `libsystemd`; runtime data from `/proc`, `/sys/fs/cgroup`, `/run`; `systemd-logind` D-Bus for active operations; udev tags/properties (`seat`, `master-of-seat`, `uaccess`, `xaccess-*`, `ID_SEAT`, `ID_AUTOSEAT`, `ID_FOR_SEAT`).
- **Integration role:** Conceptual anchor for login/seat model used by applications, seat-management UIs, and services combining sync queries with async logind signals.
- **Risks:** Race conditions when mixing synchronous `sd-login` reads with asynchronous D-Bus event streams; ownership/freeing requirements for returned strings/arrays.
- **Study notes:** Distinguish passive API vs active logind control paths; understand udev-driven seat existence rules.

### FILE: `sources/base-system/systemd/man/sd-path.xml`
- **Purpose:** Top-level manpage for filesystem path lookup APIs in `<systemd/sd-path.h>`.
- **Key symbols/config:** Points to `sd_path_lookup(3)`; links to CLI equivalent `systemd-path(1)`.
- **Dependencies:** `libsystemd` (`pkg-config --cflags --libs libsystemd`).
- **Integration role:** Entry point for consumers needing standardized runtime/config/cache/etc path resolution.
- **Risks:** Actual semantics live in `sd_path_lookup(3)`; this page is intentionally minimal.
- **Study notes:** Read this together with `systemd-path(1)` and `sd_path_lookup(3)` for concrete path classes.

### FILE: `sources/base-system/systemd/man/sd-varlink.xml`
- **Purpose:** Overview manpage for Varlink IPC APIs in `<systemd/sd-varlink.h>`.
- **Key symbols/config:** Canonical encoding rule: omit `"parameters"` when empty; accept omitted/null/`{}` on receive; bridge helper directory `/usr/lib/systemd/varlink-bridges/`.
- **Dependencies:** `sd-json` for JSON handling; `varlinkctl(1)` tooling; optional scheme bridge executables.
- **Integration role:** Defines libsystemd Varlink behavior and interoperability expectations for clients/services.
- **Risks:** Non-native URL schemes depend on external bridge binaries; encoding-tolerance mismatches may break interoperability if peers are strict.
- **Study notes:** Important wire-level nuance is `parameters` omission tolerance, not just API calls.

### FILE: `sources/base-system/systemd/man/sd_booted.xml`
- **Purpose:** Documents `sd_booted()` in `<systemd/sd-daemon.h>` to detect whether PID1 is systemd.
- **Key symbols/config:** `int sd_booted(void)`; internally checks `/run/systemd/system/`.
- **Dependencies:** Filesystem state only; no bus dependency.
- **Integration role:** Fast feature gate before using systemd-specific runtime behavior.
- **Risks:** Presence check is simple by design; callers should still handle partial environment differences.
- **Study notes:** Return contract is tri-state style: positive (booted), zero (not), negative errno on failure.

### FILE: `sources/base-system/systemd/man/sd_bus_add_match.xml`
- **Purpose:** Registers D-Bus match rules and signal match helpers for inbound dispatch.
- **Key symbols/config:** `sd_bus_add_match(_async)`, `sd_bus_match_signal(_async)`, callback type `sd_bus_message_handler_t`, slot lifetime semantics.
- **Dependencies:** D-Bus match syntax/spec; bus broker behavior for sync vs async install.
- **Integration role:** Core receive-path filtering; foundational for event-driven consumers/services.
- **Risks:** Async install with `NULL install_callback` may terminate bus on install failure; borrowed message lifetime in callbacks; direct-connection behavior differs from brokered bus.
- **Study notes:** Understand callback return semantics (`<0` error, `0` continue, `>0` stop further handlers).

### FILE: `sources/base-system/systemd/man/sd_bus_add_node_enumerator.xml`
- **Purpose:** Adds dynamic child-node enumeration for a D-Bus path prefix.
- **Key symbols/config:** `sd_bus_add_node_enumerator`, callback `sd_bus_node_enumerator_t`, `ret_nodes` NULL-terminated child-path list.
- **Dependencies:** Works with introspection/object-manager queries; related to `sd_bus_add_fallback_vtable`.
- **Integration role:** Enables dynamic object trees to appear in introspection and managed-object listings.
- **Risks:** Incorrect node lists break introspection consistency; callback error mapping prioritizes `ret_error` over return code.
- **Study notes:** Enumerator is for listing nodes, not handling method/property access (that needs vtables/fallback handlers).

### FILE: `sources/base-system/systemd/man/sd_bus_add_object.xml`
- **Purpose:** Main registration API for object handlers, vtables, fallback handlers, and filters.
- **Key symbols/config:** `sd_bus_add_object`, `sd_bus_add_fallback`, `sd_bus_add_object_vtable`, `sd_bus_add_fallback_vtable`, `sd_bus_add_filter`, full `SD_BUS_*` vtable macro set and flags.
- **Dependencies:** D-Bus introspection annotations, capabilities/policy model, related reply/error helpers.
- **Integration role:** Central server-side contract for exposing methods/properties/signals and dispatch ordering.
- **Risks:** Callback ordering/return semantics can cause unexpected fallthrough; privilege flags (`UNPRIVILEGED`, `CAPABILITY`) are subtle; async reply responsibility can cause caller timeouts.
- **Study notes:** Prefer `*_WITH_ARGS`/`SIGNAL_WITH_ARGS` macros for safer type/name locality.

### FILE: `sources/base-system/systemd/man/sd_bus_add_object_manager.xml`
- **Purpose:** Registers ObjectManager `GetManagedObjects()` handler for a subtree.
- **Key symbols/config:** `sd_bus_add_object_manager`; pair with `sd_bus_emit_interfaces_added/removed`.
- **Dependencies:** D-Bus ObjectManager interface semantics.
- **Integration role:** Required for clients expecting standard managed-object enumeration and change signals.
- **Risks:** Emitting added/removed signals without proper manager placement causes inconsistency.
- **Study notes:** Slot ownership/floating behavior mirrors other sd-bus registration APIs.

### FILE: `sources/base-system/systemd/man/sd_bus_attach_event.xml`
- **Purpose:** Attaches/detaches bus I/O processing to `sd-event`.
- **Key symbols/config:** `sd_bus_attach_event`, `sd_bus_detach_event`, `sd_bus_get_event`, priority parameter.
- **Dependencies:** `sd-event` loop and bus close-on-exit behavior.
- **Integration role:** One of three bus I/O models (attached event loop vs manual fd polling vs `sd_bus_wait`).
- **Risks:** Mixing multiple I/O models incorrectly can duplicate or starve processing.
- **Study notes:** Once attached, explicit `sd_bus_wait/process` is normally unnecessary.

### FILE: `sources/base-system/systemd/man/sd_bus_call.xml`
- **Purpose:** Synchronous and asynchronous low-level D-Bus method invocation for prepared messages.
- **Key symbols/config:** `sd_bus_call`, `sd_bus_call_async`; timeout `usec`; callback semantics and borrowed reply message.
- **Dependencies:** Message construction APIs; error mapping via `sd_bus_error`.
- **Integration role:** Base RPC primitive used directly or via convenience wrappers.
- **Risks:** Async callback `ret_error` is output-only (not remote error input); misuse can mis-handle failures; timeout/loop conditions (`ELOOP`, `ETIMEDOUT`) need handling.
- **Study notes:** For async, detect method errors with `sd_bus_message_is_method_error()`.

### FILE: `sources/base-system/systemd/man/sd_bus_call_method.xml`
- **Purpose:** Convenience wrappers that create+append+call in one step (sync/async, variadic/va_list).
- **Key symbols/config:** `sd_bus_call_method`, `sd_bus_call_methodv`, `sd_bus_call_method_async`, `sd_bus_call_method_asyncv`.
- **Dependencies:** Internally composes `sd_bus_message_new_method_call`, `sd_bus_message_append`, `sd_bus_call/_async`.
- **Integration role:** Higher-level call path for common method RPC usage.
- **Risks:** Variadic type/signature mismatch remains possible; error surface spans all underlying APIs.
- **Study notes:** Prefer this API for straightforward calls; drop to low-level when message customization is needed.

### FILE: `sources/base-system/systemd/man/sd_bus_can_send.xml`
- **Purpose:** Checks whether a bus connection can transmit a given D-Bus type (notably FD passing).
- **Key symbols/config:** `sd_bus_can_send(sd_bus*, char type)` with `SD_BUS_TYPE*` constants.
- **Dependencies:** Active bus connection capabilities.
- **Integration role:** Runtime capability gating before appending unsupported payload types.
- **Risks:** Calling before connection readiness or across fork/module boundaries yields operational errors.
- **Study notes:** Use primarily for `'h'`/FD transport compatibility checks.

### FILE: `sources/base-system/systemd/man/sd_bus_close.xml`
- **Purpose:** Close and/or flush bus connections, including defaults cleanup helper.
- **Key symbols/config:** `sd_bus_close`, `sd_bus_flush`, `sd_bus_default_flush_close`.
- **Dependencies:** Works with refcount APIs (`sd_bus_unref`, flush-close-unref helpers).
- **Integration role:** Shutdown/teardown correctness for message delivery and resource release.
- **Risks:** `sd_bus_flush()` can block; closing drops queued messages; forgetting unref leaks objects.
- **Study notes:** Recommended termination sequence: flush, close, unref.

### FILE: `sources/base-system/systemd/man/sd_bus_creds_get_pid.xml`
- **Purpose:** Field-access API surface for `sd_bus_creds` objects (IDs, names, caps, cgroup/session, SELinux, audit, etc.).
- **Key symbols/config:** Large getter set plus capability testers and `sd_bus_creds_get_pidfd_dup` (v256).
- **Dependencies:** Credential object provenance (`new_from_pid`, name creds, owner creds, message creds); `/proc`, cgroup, logind, SELinux/audit availability.
- **Integration role:** Structured peer/process introspection for policy, logging, and diagnostics.
- **Risks:** `-ENODATA` (field absent) vs `-ENXIO` (not applicable) must be distinguished; augmented/non-atomic provenance affects trust.
- **Study notes:** Returned string/string-array pointers are borrowed from creds object lifetime.

### FILE: `sources/base-system/systemd/man/sd_bus_creds_new_from_pid.xml`
- **Purpose:** Creates/refcounts credential objects from PID or pidfd and exposes field masks.
- **Key symbols/config:** `sd_bus_creds_new_from_pid`, `sd_bus_creds_new_from_pidfd`, `sd_bus_creds_get_mask`, `sd_bus_creds_get_augmented_mask`, `SD_BUS_CREDS_*` bitmask constants.
- **Dependencies:** Kernel/process metadata availability; pidfd support for pidfd path.
- **Integration role:** Entry point for obtaining creds objects consumed by getters and authorization/logging flows.
- **Risks:** `SD_BUS_CREDS_AUGMENT` not allowed for these constructors; augmented fields are unsuitable for authorization decisions.
- **Study notes:** `get_augmented_mask()` is key when mixing atomic vs `/proc`-augmented data sources.

### FILE: `sources/base-system/systemd/man/sd_bus_default.xml`
- **Purpose:** Describes acquiring shared per-thread default buses vs independent bus connections.
- **Key symbols/config:** `sd_bus_default*`, `sd_bus_open*`, remote/machine variants, description variants, env vars `DBUS_SESSION_BUS_ADDRESS`/`DBUS_SYSTEM_BUS_ADDRESS`.
- **Dependencies:** D-Bus daemon availability, user runtime env (`XDG_RUNTIME_DIR`), SSH/machinectl/systemd-machined for remote/container flows.
- **Integration role:** Main connection-entry policy and lifecycle model for clients/libraries.
- **Risks:** Default bus lifecycle leaks if thread owner does not flush/close/unref; library code can accidentally interfere with app-owned default buses.
- **Study notes:** Prefer default/shared buses in application-owned threads; libraries may prefer private `sd_bus_open_system()`.

### FILE: `sources/base-system/systemd/man/sd_bus_emit_signal.xml`
- **Purpose:** Convenience APIs for generic and standard ObjectManager/Properties signal emission.
- **Key symbols/config:** `sd_bus_emit_signal(_v/_to/_tov)`, `sd_bus_emit_interfaces_added/removed(_strv)`, `sd_bus_emit_properties_changed(_strv)`, `sd_bus_emit_object_added/removed`.
- **Dependencies:** Message creation/send internals; ObjectManager registration requirement for object/interface lifecycle signals.
- **Integration role:** Standardized outbound notification layer for state changes.
- **Risks:** Varargs APIs require `NULL` terminator for interface/property lists; missing object manager yields `-ESRCH`.
- **Study notes:** `*_to` variants support unicast signals; default variants broadcast.

### FILE: `sources/base-system/systemd/man/sd_bus_enqueue_for_read.xml`
- **Purpose:** Re-queues an incoming message to local read queue for re-dispatch.
- **Key symbols/config:** `sd_bus_enqueue_for_read(sd_bus*, sd_bus_message*)`.
- **Dependencies:** Existing bus/message objects and dispatcher semantics.
- **Integration role:** Supports deferred authorization/async prerequisite workflows before retrying original request.
- **Risks:** Re-enqueue loops if state does not actually change; ordering shifts (always enqueued at queue tail).
- **Study notes:** Function takes an additional message reference; caller keeps its own.

### FILE: `sources/base-system/systemd/man/sd_bus_error-example.c`
- **Purpose:** Minimal example of propagating `errno` plus structured D-Bus error message.
- **Key symbols/config:** `sd_bus_error_set_errnof(error, errno, ...)` used in return path.
- **Dependencies:** `write(2)`, libc `strerror`, sd-bus error helpers.
- **Integration role:** Demonstrates recommended callback/helper pattern for simultaneous human+machine error propagation.
- **Risks:** Example assumes caller correctly initializes/frees `sd_bus_error`.
- **Study notes:** Pattern: return positive success data, or negative errno-style error while setting `sd_bus_error`.

### FILE: `sources/base-system/systemd/man/sd_bus_error.xml`
- **Purpose:** Full sd-bus error model, lifecycle, conversion, and helper API documentation.
- **Key symbols/config:** `sd_bus_error` struct; `SD_BUS_ERROR_NULL`; set/setf/set_errno/set_errnof; copy/move/free; name checks; mapping behavior.
- **Dependencies:** D-Bus error naming rules; errno conversion tables; optional custom maps.
- **Integration role:** Canonical error transport between callback code, method replies, and local errno-style handling.
- **Risks:** Re-setting already-set error (`-EINVAL`), memory management misuse, confusion between output params and return codes.
- **Study notes:** APIs intentionally return mapped negative values so they can be used directly in `return` statements.

### FILE: `sources/base-system/systemd/man/sd_bus_error_add_map.xml`
- **Purpose:** Registers application-specific D-Bus-error↔errno mappings.
- **Key symbols/config:** `sd_bus_error_map`, `SD_BUS_ERROR_MAP`, `SD_BUS_ERROR_MAP_END`, `sd_bus_error_add_map`.
- **Dependencies:** Consumed by `sd_bus_error_set/get_errno` conversion logic.
- **Integration role:** Extends global process-local mapping for custom domains.
- **Risks:** Mapping array is referenced, not copied; must remain static/valid for process lifetime.
- **Study notes:** Idempotent per-array registration; intentional non-freed process-lifetime allocation model.

### FILE: `sources/base-system/systemd/man/sd_bus_get_current_handler.xml`
- **Purpose:** Introspection helpers to query currently executing callback context.
- **Key symbols/config:** `sd_bus_get_current_handler/message/slot/userdata`.
- **Dependencies:** Valid only during sd-bus-dispatched user callback execution.
- **Integration role:** Debugging/introspection utility for generic handlers and helper layers.
- **Risks:** Returns `NULL` outside callback context; easy to misuse as general state API.
- **Study notes:** Useful for framework glue that needs ambient callback context without extra threading through arguments.

### FILE: `sources/base-system/systemd/man/sd_bus_get_fd.xml`
- **Purpose:** Manual event-loop integration primitives for bus fd, interest mask, and absolute timeout.
- **Key symbols/config:** `sd_bus_get_fd`, `sd_bus_get_events`, `sd_bus_get_timeout`.
- **Dependencies:** `poll/ppoll`-style loop and subsequent `sd_bus_process()`.
- **Integration role:** Alternative to `sd_bus_attach_event`; enables integration with foreign event frameworks.
- **Risks:** Timeout is absolute `CLOCK_MONOTONIC` in µs; incorrect conversion can busy-loop or oversleep; `-EPERM` when separate in/out fds were configured.
- **Study notes:** Recompute fd/events/timeout before each poll cycle.

### FILE: `sources/base-system/systemd/man/sd_bus_get_n_queued_read.xml`
- **Purpose:** Reports pending message counts in read/write queues.
- **Key symbols/config:** `sd_bus_get_n_queued_read`, `sd_bus_get_n_queued_write`.
- **Dependencies:** Queue draining via `sd_bus_process`; write draining via `sd_bus_flush`.
- **Integration role:** Observability/backpressure metric for bus traffic handling.
- **Risks:** Counters are point-in-time; they do not by themselves imply progress or deadlock cause.
- **Study notes:** Useful for diagnostics in custom loops and shutdown behavior analysis.

### FILE: `sources/base-system/systemd/man/sd_bus_get_name_creds.xml`
- **Purpose:** Fetches credential snapshots for a bus peer name or bus owner.
- **Key symbols/config:** `sd_bus_get_name_creds`, `sd_bus_get_owner_creds`, `mask` of `SD_BUS_CREDS_*`.
- **Dependencies:** sd-bus credential subsystem and bus-resolvable peer identity.
- **Integration role:** Security/logging/attribution by querying remote peer metadata.
- **Risks:** `-EPERM` case (“bus already started”) for owner creds path is non-obvious; caller owns/unrefs returned creds.
- **Study notes:** Select minimal mask to reduce overhead and avoid unnecessary augmented fields.

### FILE: `sources/base-system/systemd/man/sd_bus_get_name_machine_id.xml`
- **Purpose:** Retrieves machine ID of a bus peer via `org.freedesktop.DBus.Peer.GetMachineId`.
- **Key symbols/config:** `sd_bus_get_name_machine_id(sd_bus*, name, sd_id128_t*)`.
- **Dependencies:** Peer implementing standard D-Bus Peer interface; machine-id semantics.
- **Integration role:** Host/container identity correlation across bus peers.
- **Risks:** Remote/bridged peers may fail or map differently; handle transport and broker errors.
- **Study notes:** On systemd Linux this generally corresponds to `/etc/machine-id`.

### FILE: `sources/base-system/systemd/man/sd_bus_interface_name_is_valid.xml`
- **Purpose:** Validates interface/service/member/path strings against D-Bus syntax.
- **Key symbols/config:** `sd_bus_interface_name_is_valid`, `sd_bus_service_name_is_valid`, `sd_bus_member_name_is_valid`, `sd_bus_object_path_is_valid`.
- **Dependencies:** D-Bus naming rules.
- **Integration role:** Input validation guard before registration/call construction.
- **Risks:** Returns `-EINVAL` for `NULL` vs `0` for invalid non-NULL string; callers should distinguish.
- **Study notes:** Added in v246; useful for defensive checks in tooling and config ingestion.

### FILE: `sources/base-system/systemd/man/sd_bus_is_open.xml`
- **Purpose:** State checks for bus lifecycle (`open` vs fully `ready`).
- **Key symbols/config:** `sd_bus_is_open`, `sd_bus_is_ready`; mentions `Connected()`/`Disconnected()` signals for transitions.
- **Dependencies:** Bus start/auth/Hello handshake progression.
- **Integration role:** Lightweight readiness gating and transition monitoring support.
- **Risks:** Misinterpreting “open” as “ready to exchange normal messages.”
- **Study notes:** `NULL` bus returns zero, enabling safe optional checks.

### FILE: `sources/base-system/systemd/man/sd_bus_list_names.xml`
- **Purpose:** Retrieves acquired and activatable names from broker (`ListNames`, `ListActivatableNames`).
- **Key symbols/config:** `sd_bus_list_names(sd_bus*, char*** acquired, char*** activatable)`.
- **Dependencies:** Connected broker implementing standard methods.
- **Integration role:** Discovery/introspection utility for bus topology and activation capabilities.
- **Risks:** Caller must free returned string arrays and entries; docs text appears to repeat `acquired` in second condition where `activatable` is intended.
- **Study notes:** At least one of `acquired`/`activatable` must be requested.

