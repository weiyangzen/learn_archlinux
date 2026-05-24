# Research: sources/virtualization-containers/qemu/qapi/qobject-output-visitor.c

Source group: `group-036566-2083e6c5db17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/qapi/misc.json`
- **Purpose:** Defines miscellaneous QMP commands/events not tied to one subsystem (VM control, fd passing, monitor passthrough, iothreads, command-line schema queries).
- **Important symbols/config:** `add_client`, `query-name`, `query-iothreads`, `stop`, `cont`, `x-exit-preconfig`, `human-monitor-command`, `getfd`/`closefd`/`add-fd`/`remove-fd`/`query-fdsets`, `query-command-line-options`; structs `IOThreadInfo`, `FdsetInfo`; events `RTC_CHANGE`, `VFU_CLIENT_HANGUP`.
- **Dependencies:** Includes `common.json`; platform guards `CONFIG_POSIX` (`getfd`) and `CONFIG_WIN32` (`get-win32-socket`); relies on SCM_RIGHTS/host fd semantics.
- **Integration role:** Core operational control surface for management layers (pause/resume/preconfig exit, pass descriptors, introspect CLI options).
- **Risks:** `human-monitor-command` is explicitly unstable; fd-sets are shared across monitor connections; `skipauth`/`tls` flags on `add_client` are security-sensitive.
- **Study notes:** Track `allow-preconfig` fields and feature tags (`unstable`, `savevm-monitor-nodes`) because they affect client compatibility behavior.

## FILE: `sources/virtualization-containers/qemu/qapi/net.json`
- **Purpose:** Defines QMP schema for netdev lifecycle, backend options, NIC rx-filter querying, announce/self-healing ops, and network-related events.
- **Important symbols/config:** `netdev_add`/`netdev_del`, `set_link`, `query-rx-filter`, `announce-self`; union `Netdev` with discriminator `NetClientDriver`; many backend structs (`NetdevUserOptions`, `NetdevTapOptions`, `NetdevVhostUserOptions`, `NetdevPasstOptions`, `NetdevAFXDPOptions`, vmnet structs).
- **Dependencies:** Includes `sockets.json`; conditional backends via `CONFIG_PASST`, `CONFIG_AF_XDP`, `CONFIG_VMNET`.
- **Integration role:** Main typed interface for creating/modifying networking backends used by devices and object model.
- **Risks:** Several options remain string-parsed (`hostfwd`, `guestfwd`, `sock-fds`), which is validation-fragile; many backend-specific constraints are documented but not schema-enforced.
- **Study notes:** Focus on discriminator-driven union handling and per-backend feature gating for cross-build compatibility.

## FILE: `sources/virtualization-containers/qemu/qapi/opts-visitor.c`
- **Purpose:** Implements an input `Visitor` that maps `QemuOpts` (CLI-style options) into typed QAPI structures.
- **Important symbols/config:** `OptsVisitor`, `ListMode` state machine, `opts_start_struct`, `opts_start_list`/`opts_next_list`, `lookup_scalar`, `processed`, typed parsers (`opts_type_*`), range expansion for `int64`/`uint64`.
- **Dependencies:** `qemu/option_int.h`, GLib `GHashTable`/`GQueue`, `qapi_bool_parse`, `qemu_strtosz`.
- **Integration role:** Bridge between parsed option sets and generated QAPI visitors; enforces “all parameters consumed” checks.
- **Risks:** List support is intentionally narrow (single mandatory scalar member); range parsing semantics are subtle; partial-consumption can yield late “invalid parameter” failures.
- **Study notes:** Understand how `unprocessed_opts` drives strict argument validation and how repeated options become QAPI lists.

## FILE: `sources/virtualization-containers/qemu/qapi/pci.json`
- **Purpose:** Schema for PCI topology introspection through QMP.
- **Important symbols/config:** `query-pci`; structs `PciInfo`, `PciDeviceInfo`, `PciBridgeInfo`, `PciBusInfo`, `PciMemoryRegion`, `PciDeviceId`.
- **Dependencies:** Uses shared scalar/struct types from core schema.
- **Integration role:** Exposes guest-visible PCI bus/device/region metadata to management tooling.
- **Risks:** Some fields are informational (`desc`) and not stability-grade; large topology responses can be heavy.
- **Study notes:** `PciDeviceInfo` nests bridge/device trees recursively via `*pci_bridge`.

## FILE: `sources/virtualization-containers/qemu/qapi/pragma.json`
- **Purpose:** Defines global QAPI generator/documentation pragmas and exception lists.
- **Important symbols/config:** `doc-required: true`; exception lists for command naming, non-dict returns, undocumented members, uppercase member-name exceptions.
- **Dependencies:** Consumed by schema tooling (`qapi-gen.py`) and docs generation.
- **Integration role:** Encodes technical debt and compatibility exceptions without changing runtime behavior.
- **Risks:** Exception lists can normalize non-ideal patterns and expand over time.
- **Study notes:** Useful for understanding why specific schema items violate preferred QAPI style rules.

## FILE: `sources/virtualization-containers/qemu/qapi/qapi-clone-visitor.c`
- **Purpose:** Implements clone visitor to deep-copy QAPI objects.
- **Important symbols/config:** `QapiCloneVisitor`, `qapi_clone_start_struct`, `qapi_clone_next_list`, `qapi_clone_type_str`, `qapi_clone_type_null`, `qapi_clone_members_visitor_new`.
- **Dependencies:** `visitor-impl.h`, `qnull()`, GLib allocation helpers.
- **Integration role:** Generic clone path used by generated visit code for object duplication.
- **Risks:** Relies on `g_memdup` + targeted fixups (notably strings/list tails), so correctness depends on visit traversal discipline.
- **Study notes:** Alternate handling is special: branch storage already copied in `start_alternate`, so depth handling differs.

## FILE: `sources/virtualization-containers/qemu/qapi/qapi-dealloc-visitor.c`
- **Purpose:** Implements visitor that walks QAPI objects and frees owned allocations.
- **Important symbols/config:** `qapi_dealloc_*` methods for struct/list/scalars, `type_any`/`type_null` unref via `qobject_unref`.
- **Dependencies:** `qobject/qnull.h`, GLib free routines.
- **Integration role:** Central cleanup path for generated QAPI dealloc helpers.
- **Risks:** Ownership assumptions must match generated object layout; mismatch risks double-free/leak.
- **Study notes:** List nodes are freed incrementally in `next_list`; container memory is released in `end_struct`/`end_alternate`.

## FILE: `sources/virtualization-containers/qemu/qapi/qapi-forward-visitor.c`
- **Purpose:** Wraps a visitor to forward one field name to another at top level.
- **Important symbols/config:** `visitor_forward_field(target, from, to)`, `forward_field_translate_name`, depth tracking, forwarding of policy hooks.
- **Dependencies:** Generic visitor API; only valid for `VISITOR_INPUT`/`VISITOR_OUTPUT`.
- **Integration role:** Compatibility shim for field renames/aliases without duplicating handlers.
- **Risks:** Only top-level name remap (`depth==0`); wrong assumptions about nesting can break behavior.
- **Study notes:** Missing translation reports as missing parameter; optional/policy paths intentionally short-circuit similarly.

## FILE: `sources/virtualization-containers/qemu/qapi/qapi-schema.json`
- **Purpose:** Root schema aggregator and documentation preamble for QMP.
- **Important symbols/config:** Includes `pragma.json`, then ordered includes for all subsystem schema files.
- **Dependencies:** Entire QAPI schema tree; source order drives generated docs/code ordering.
- **Integration role:** Single entry point for generator and QMP manual output.
- **Risks:** Include order affects generated stability/ordering; duplicate includes are intentionally ignored after first insertion.
- **Study notes:** This file is the best map for subsystem coverage and schema layering.

## FILE: `sources/virtualization-containers/qemu/qapi/qapi-type-helpers.c`
- **Purpose:** Small helper conversions for common generated QAPI types.
- **Important symbols/config:** `human_readable_text_from_str`, `strv_from_str_list`.
- **Dependencies:** `HumanReadableText`, `strList`, `QAPI_LIST_LENGTH`.
- **Integration role:** Convenience glue between GLib strings/QAPI lists and C APIs expecting `char **`.
- **Risks:** Caller owns returned memory; misuse can leak.
- **Study notes:** `human_readable_text_from_str` steals `GString` buffer pointer, avoiding extra copy.

## FILE: `sources/virtualization-containers/qemu/qapi/qapi-util.c`
- **Purpose:** Shared utility logic for compatibility policy checks, enum parsing, bool parsing, and QAPI name parsing.
- **Important symbols/config:** global `compat_policy`; `compat_policy_input_ok`; `qapi_enum_lookup/parse`; `qapi_bool_parse`; `parse_qapi_name`.
- **Dependencies:** `compat-policy.h`, `qerror.h`, ctype helpers.
- **Integration role:** Used across visitors/dispatch to validate deprecations, unstable features, and textual values.
- **Risks:** `COMPAT_POLICY_INPUT_CRASH` path aborts intentionally; parser consistency must match generator (`qapi-gen.py`).
- **Study notes:** `parse_qapi_name` supports downstream `__RFQDN_` extension prefix.

## FILE: `sources/virtualization-containers/qemu/qapi/qapi-visit-core.c`
- **Purpose:** Core visitor API wrappers, invariants, range checks, and enum conversion logic.
- **Important symbols/config:** `visit_start_*`/`visit_end_*`, `visit_type_*`, `visit_policy_*`, `visit_set_policy`, `visit_type_enum`.
- **Dependencies:** `visitor.h`/`visitor-impl.h`, trace hooks, compat policy utilities.
- **Integration role:** Common dispatch layer every concrete visitor relies on.
- **Risks:** Assertions enforce strict contracts; invalid visitor implementations fail hard.
- **Study notes:** Integer width guards (`visit_type_uintN/intN`) centralize overflow diagnostics for input visitors.

## FILE: `sources/virtualization-containers/qemu/qapi/qdev.json`
- **Purpose:** QMP schema for qdev/device management (property listing, hotplug/unplug, config sync).
- **Important symbols/config:** `device-list-properties`, `device_add` (`gen:false`, extra args), `device_del`, `device-sync-config`; events `DEVICE_DELETED`, `DEVICE_UNPLUG_GUEST_ERROR`.
- **Dependencies:** Includes `qom.json`; relies on runtime hotplug support and guest cooperation.
- **Integration role:** Main guest device lifecycle control interface from management stack.
- **Risks:** `device_add` explicitly bypasses normal strict QAPI typing; unplug is asynchronous and may fail guest-side.
- **Study notes:** Feature flags `json-cli` and `json-cli-hotplug` document CLI/QMP parity and historical leak fix behavior.

## FILE: `sources/virtualization-containers/qemu/qapi/qmp-dispatch.c`
- **Purpose:** Validates, dispatches, and formats QMP command execution/replies.
- **Important symbols/config:** `qmp_dispatch_check_obj`, `qmp_dispatch`, `qmp_error_response`, `qobject_input_visitor_new_qmp`, OOB detection via `qmp_is_oob`.
- **Dependencies:** QMP registry, QObject visitors, coroutine/AIO/monitor context.
- **Integration role:** Central runtime path from parsed request to command handler invocation and response assembly.
- **Risks:** Context switching between coroutine/non-coroutine paths is delicate; OOB restrictions and command flags must stay coherent.
- **Study notes:** When schema has no `returns`, dispatcher inserts `{}` success payload automatically.

## FILE: `sources/virtualization-containers/qemu/qapi/qmp-event.c`
- **Purpose:** Helper to build standard QMP event dictionary with timestamp.
- **Important symbols/config:** `qmp_event_build_dict`, internal `timestamp_put`.
- **Dependencies:** `QDict`, JSON formatting helpers, `g_get_real_time`.
- **Integration role:** Shared event envelope constructor used before adding event-specific payload.
- **Risks:** Timestamp uses host realtime clock (subject to wall-clock adjustments).
- **Study notes:** Timestamp is seconds + microseconds fields per QMP event convention.

## FILE: `sources/virtualization-containers/qemu/qapi/qmp-registry.c`
- **Purpose:** Command registry management (register/find/enable/disable/enumerate).
- **Important symbols/config:** `qmp_register_command`, `qmp_find_command`, `qmp_disable_command`, `qmp_enable_command`, `qmp_for_each_command`.
- **Dependencies:** QTAILQ command list structures.
- **Integration role:** Static/runtime command catalog backing dispatch.
- **Risks:** Lookup is linear scan; acceptable for command count but not indexed.
- **Study notes:** Enforces incompatibility of `QCO_COROUTINE` and `QCO_ALLOW_OOB` at registration time.

## FILE: `sources/virtualization-containers/qemu/qapi/qobject-input-visitor.c`
- **Purpose:** Input visitor that parses QObject trees (JSON/keyval-derived) into typed QAPI C objects.
- **Important symbols/config:** `QObjectInputVisitor`, stack of `StackObject`, `full_name()` error-path construction, keyval-specific scalar parsers, strict unvisited-key checks.
- **Dependencies:** QObject types (`QDict`, `QList`, `QNum`, `QString`, etc.), keyval parser, compat policy.
- **Integration role:** Primary argument decoder for QMP and other QObject-fed interfaces.
- **Risks:** Back-compat allowances (e.g., negative accepted for uint64 path) can surprise strict clients; nested path error handling is intricate.
- **Study notes:** Distinguishes JSON mode vs keyval mode via different `type_*` callbacks and `keyval` formatting of error names.

## FILE: `sources/virtualization-containers/qemu/qapi/qobject-output-visitor.c`
- **Purpose:** Output visitor that serializes typed QAPI C objects into QObject trees.
- **Important symbols/config:** `QObjectOutputVisitor`, stack-based container construction, `qobject_output_complete`, `policy_skip` for deprecated/unstable output hiding.
- **Dependencies:** QObject constructors (`qdict_new`, `qlist_new`, `qnum_*`, `qstring_*`), compat policy.
- **Integration role:** Core serialization path for QMP command returns/events and other QObject outputs.
- **Risks:** Visitor object is single-root use; missing completion discipline can break invariants.
- **Study notes:** Null strings are serialized as empty strings for compatibility with existing semantics.

## FILE: `sources/virtualization-containers/qemu/qapi/qom.json`
- **Purpose:** QEMU Object Model schema: object/property introspection and object lifecycle (`object-add`/`object-del`) plus large catalog of object option types.
- **Important symbols/config:** commands `qom-list`, `qom-get`, `qom-set`, `qom-list-types`, `qom-list-properties`, `qom-list-get`, `object-add`, `object-del`; unions `ObjectOptions`, enum `ObjectType`.
- **Dependencies:** Includes `authz.json`, `block-core.json`, `common.json`, `crypto.json`; many `if` conditionals (`CONFIG_LINUX`, `CONFIG_POSIX`, `CONFIG_IGVM`, etc.).
- **Integration role:** Extensible typed control plane for non-device and device-adjacent runtime objects.
- **Risks:** Very broad surface with platform/feature conditionals; object-specific constraints are often semantic, not fully schema-enforced.
- **Study notes:** `ObjectOptions` discriminator (`qom-type`) is key to generated visitor routing and command argument validation.

## FILE: `sources/virtualization-containers/qemu/qapi/replay.json`
- **Purpose:** QMP schema for record/replay mode introspection and control.
- **Important symbols/config:** enum `ReplayMode`; struct `ReplayInfo`; commands `query-replay`, `replay-break`, `replay-delete-break`, `replay-seek`.
- **Dependencies:** Includes `common.json`; depends on replay subsystem runtime state.
- **Integration role:** Deterministic execution tooling and replay-time navigation.
- **Risks:** Commands are mode-sensitive (`play` required for break/seek semantics); invalid instruction counts can fail.
- **Study notes:** `icount` is the anchor for breakpoint/seek workflows.

## FILE: `sources/virtualization-containers/qemu/qapi/rocker.json`
- **Purpose:** Schema for Rocker virtual switch introspection (switch, ports, OF-DPA flows/groups).
- **Important symbols/config:** `query-rocker`, `query-rocker-ports`, `query-rocker-of-dpa-flows`, `query-rocker-of-dpa-groups`; structs `RockerOfDpaFlow*`, `RockerOfDpaGroup`.
- **Dependencies:** Rocker device model support at runtime.
- **Integration role:** Specialized network-switch observability/control for Rocker-backed setups.
- **Risks:** Many optional flow/group fields depend on table/type context; consumers must handle sparse payloads.
- **Study notes:** Good example of deeply nested telemetry schemas with optional members.

## FILE: `sources/virtualization-containers/qemu/qapi/run-state.json`
- **Purpose:** Defines VM lifecycle states, lifecycle events, and action-control commands.
- **Important symbols/config:** enums `RunState`, `ShutdownCause`, `WatchdogAction`, `RebootAction`, `ShutdownAction`, `PanicAction`; commands `query-status`, `watchdog-set-action`, `set-action`; events `SHUTDOWN`, `RESET`, `STOP`, `RESUME`, `GUEST_PANICKED`, etc.
- **Dependencies:** Cross-links with panic/watchdog/migration subsystems and common types.
- **Integration role:** Canonical VM state/event contract used by orchestration layers.
- **Risks:** Event ordering nuances (e.g., `SHUTDOWN` then `STOP` with `-no-shutdown`); some enum values are internal-only in docs.
- **Study notes:** `GuestPanicInformation` union shows architecture-specific panic payload extension pattern.

## FILE: `sources/virtualization-containers/qemu/qapi/sockets.json`
- **Purpose:** Common socket/address types shared by multiple QAPI subsystems.
- **Important symbols/config:** `SocketAddress` union and `SocketAddressType`; `InetSocketAddress`, `UnixSocketAddress`, `VsockSocketAddress`, `FdSocketAddress`; legacy wrapper union `SocketAddressLegacy`.
- **Dependencies:** Platform guards for Linux-only abstract UNIX fields and TCP keepalive option availability macros.
- **Integration role:** Reusable transport address schema for chardev/netdev/vfio/etc command arguments and event payloads.
- **Risks:** Legacy/new address forms coexist; callers must know wire-shape differences.
- **Study notes:** `FdSocketAddress.str` accepts name or numeric fd depending on context (monitor vs startup).

## FILE: `sources/virtualization-containers/qemu/qapi/stats.json`
- **Purpose:** Runtime statistics query API and schema introspection.
- **Important symbols/config:** `query-stats`, `query-stats-schemas`; `StatsFilter` union (`target` discriminator), `StatsRequest`, `StatsResult`, `StatsSchema`, `StatsValue` alternate.
- **Dependencies:** Provider-specific backends (`kvm`, `cryptodev`) and target object exposure.
- **Integration role:** Typed telemetry channel for VM/vCPU/cryptodev metrics with discoverable schema.
- **Risks:** Docs explicitly warn statistic names/availability are less stable than core QMP schema guarantees.
- **Study notes:** Consumers should call `query-stats-schemas` to drive resilient parsing/UI generation.

## FILE: `sources/virtualization-containers/qemu/qapi/string-input-visitor.c`
- **Purpose:** Input visitor that parses plain strings into typed QAPI scalars/lists (including numeric ranges).
- **Important symbols/config:** `StringInputVisitor`, `ListMode` state machine, `RANGE_MAX_ELEMENTS`, `parse_type_int64/uint64/size/bool/str/number/null`, list helpers `start_list/next_list/check_list/end_list`.
- **Dependencies:** `qemu/cutils` parsers, `parse_option_size`, `qapi_bool_parse`.
- **Integration role:** Supports CLI/string-origin argument conversion paths where full QObject input is not used.
- **Risks:** Range/list grammar is strict; malformed separators or oversized ranges fail with generic parameter errors.
- **Study notes:** List parsing reuses scalar visit calls with internal mode transitions (`LM_UNPARSED` -> range -> `LM_END`).

