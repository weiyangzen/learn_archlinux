# Research: sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain-checkpoint.h

Source group: `group-029568-22a4272f6a51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-admin.h`
- **Purpose:** Public admin-plane API for controlling the libvirt daemon/server itself (not VM/hypervisor objects).
- **Important symbols/config:** `virAdmConnectPtr`, `virAdmServerPtr`, `virAdmClientPtr`; server/client listing/lookup; threadpool/client-limit typed-param keys (`VIR_THREADPOOL_*`, `VIR_SERVER_CLIENTS_*`, `VIR_CLIENT_INFO_*`); daemon controls like `virAdmConnectSetDaemonTimeout`, `virAdmConnectDaemonShutdown`.
- **Dependencies:** Includes `libvirt-common.h` for shared types (`virTypedParameterPtr`, `virFreeCallback`, close-reason enum).
- **Integration role:** Companion library surface to regular `libvirt.h`; used by management tooling that needs daemon tuning, logging filter/output changes, TLS file reload, and client/session introspection.
- **Risks:** Many typed parameters are documented read-only; misuse of `flags` or wrong param types will fail. Callback lifecycle (`register/unregister` + `freecb`) needs strict ownership handling.
- **Study notes:** Track `Since:` tags (notably daemon shutdown flags since `11.2.0`) to gate compatibility.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-common.h.in`
- **Purpose:** Shared ABI/API primitives used by both `libvirt` and `libvirt-admin`.
- **Important symbols/config:** version macros (`LIBVIR_VERSION_NUMBER`, `LIBVIR_CHECK_VERSION`); export/deprecation macros; `virFreeCallback`; `virConnectCloseReason`; `virTypedParameter` model + getters/adders/free helpers.
- **Dependencies:** Include is intentionally restricted (`__VIR_LIBVIRT_H_INCLUDES__` or `__VIR_ADMIN_H_INCLUDES__`); generated from template (`@LIBVIRT_VERSION_NUMBER@`).
- **Integration role:** Foundational contract for typed parameter exchange across almost all feature headers.
- **Risks:** Typed parameter type/name mismatches are easy to introduce; string parameter handling has historical compatibility caveat (`VIR_TYPED_PARAM_STRING_OKAY`).
- **Study notes:** This is generated at build time; inspect configured output when auditing exact version number.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain-checkpoint.h`
- **Purpose:** APIs for domain checkpoint metadata/lifecycle (change tracking point, not full VM rollback state).
- **Important symbols/config:** `virDomainCheckpointPtr`; create/list/lookup/get-parent/delete/ref/free APIs; flags for create/list/XML/delete (`VIR_DOMAIN_CHECKPOINT_*`).
- **Dependencies:** Requires inclusion through `libvirt/libvirt.h`; depends on `virDomainPtr`, `virConnectPtr`.
- **Integration role:** Complements backup/incremental-disk workflows and lineage traversal (roots/children/topological listing).
- **Risks:** Semantics differ from snapshots; deletion flags (`CHILDREN`, `CHILDREN_ONLY`, `METADATA_ONLY`) can affect graph integrity if misunderstood.
- **Study notes:** Compare directly with snapshot header to avoid conflating capabilities.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-domain-snapshot.h`
- **Purpose:** APIs for full domain snapshots intended for later revert.
- **Important symbols/config:** `virDomainSnapshotPtr`; create/revert/delete/list/current-parent APIs; rich filtering flags (`ACTIVE/INACTIVE`, `INTERNAL/EXTERNAL`, `TOPOLOGICAL`); revert flags incl. `RESET_NVRAM`.
- **Dependencies:** Included via `libvirt.h`; relies on domain/connect core types and domain XML flags.
- **Integration role:** Core VM state checkpoint/recovery interface for orchestration layers.
- **Risks:** Flag combinations can be risky (`REVERT_FORCE`, disk-only/live/quiesce interactions). Snapshot metadata presence affects deletion behavior.
- **Study notes:** The list flags reuse bit positions contextually (`ROOTS` vs `DESCENDANTS`), so caller must pass them to the intended API only.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-event.h`
- **Purpose:** Event-loop abstraction layer letting applications plug libvirt into external reactors.
- **Important symbols/config:** handle/timer callback typedefs; registration hooks (`virEventRegisterImpl`), default loop (`virEventRegisterDefaultImpl`, `virEventRunDefaultImpl`), and runtime add/update/remove operations.
- **Dependencies:** Uses `virFreeCallback` and inclusion via `libvirt.h`.
- **Integration role:** Backbone for async connection events, stream events, and object lifecycle callbacks.
- **Risks:** Incorrect free-callback timing can deadlock (explicitly warned). Thread/reentrancy assumptions depend on embedding loop behavior.
- **Study notes:** Map `virEventHandleType` to platform poll/select/epoll/kqueue carefully.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-host.h`
- **Purpose:** Core host/connection API surface: connection lifecycle, node info/stats, auth, CPU capability comparison, memory/page management.
- **Important symbols/config:** `virConnectPtr`, `virStreamPtr`, auth structs/callbacks, identity typed keys (`VIR_CONNECT_IDENTITY_*`), node stat keys (`VIR_NODE_CPU_STATS_*`, `VIR_NODE_MEMORY_STATS_*`), SEV keys (`VIR_NODE_SEV_*`), connect flags and CPU baseline/compare flags.
- **Dependencies:** Via `libvirt.h`, plus `libvirt-common.h` typed params and callbacks.
- **Integration role:** Central entry point almost every consumer uses before touching domain/network/storage/etc.
- **Risks:** Many APIs have two-call sizing patterns and typed-param contracts; auth/identity injection has security implications; version-gated fields/flags vary across daemons.
- **Study notes:** `virConnectAuthPtrDefault` is CLI-oriented; production UIs often need custom credential callback handling.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-interface.h`
- **Purpose:** Host network interface object management (define/create/destroy/list/query).
- **Important symbols/config:** `virInterfacePtr`; list-all flags (`ACTIVE/INACTIVE`); XML flags (`INACTIVE`); define validation flag.
- **Dependencies:** Requires `virConnectPtr` types from core libvirt headers.
- **Integration role:** Used for host-side interface configuration orchestration and transactional change control (`ChangeBegin/Commit/Rollback`).
- **Risks:** Distinguish active runtime vs defined persistent objects; transaction APIs imply rollback discipline.
- **Study notes:** Prefer `ListAll` API over legacy list/name-count pairs for richer filtering.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-lxc.h`
- **Purpose:** LXC-driver-specific extension APIs.
- **Important symbols/config:** namespace operations (`virDomainLxcOpenNamespace`, `virDomainLxcEnterNamespace`), security label and cgroup entry helpers.
- **Dependencies:** Includes full `libvirt/libvirt.h`; uses domain/security model structures.
- **Integration role:** Advanced container tooling that must join target container namespaces/cgroups.
- **Risks:** Direct namespace/label/cgroup transitions are privilege-sensitive and process-context-affecting; misuse can break caller environment.
- **Study notes:** Treat returned fd lists as resources requiring strict close/restore handling.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-network.h`
- **Purpose:** Virtual network and network-port management APIs, plus network eventing and metadata.
- **Important symbols/config:** `virNetworkPtr`, `virNetworkPortPtr`; create/define/update/list/lookup APIs; update enums (`COMMAND`, `SECTION`, `AFFECT_*`); DHCP lease struct/API; port bandwidth typed keys; metadata setters/getters and metadata-change event ID.
- **Dependencies:** Uses connection types, typed parameters, and callback/free conventions.
- **Integration role:** Provides lifecycle and runtime mutation of libvirt virtual networks and port-level QoS.
- **Risks:** `virNetworkUpdate` section/command mismatches can mutate wrong XML nodes; live vs config flags can desync intended state.
- **Study notes:** Port APIs (`since 5.5.0`) are separate objects from network definitions and need separate ref/free tracking.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-nodedev.h`
- **Purpose:** Node device discovery, lifecycle, attach/detach/reset, persistence, updates, and events.
- **Important symbols/config:** `virNodeDevicePtr`; extensive capability filter bitmask (`VIR_CONNECT_LIST_NODE_DEVICES_CAP_*` incl. newer s390/vDPA/VPD entries); XML inactive flag; define/create/update flags; event registration and lifecycle enums.
- **Dependencies:** Built on core connection/event callback types.
- **Integration role:** Critical for PCI/USB/SCSI mediated device workflows, passthrough prep, and host hardware inventory.
- **Risks:** Detach/reattach/reset operations can disrupt host drivers; many flags are high-bit values (`1U << 31`) and require unsigned-safe handling.
- **Study notes:** API contains legacy typo alias (`Dettach`) preserved for ABI compatibility.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-nwfilter.h`
- **Purpose:** Network filter and filter-binding management.
- **Important symbols/config:** `virNWFilterPtr`, `virNWFilterBindingPtr`; define/undefine/list/lookup APIs; binding create/lookup/delete; schema validation flags for define/create.
- **Dependencies:** Relies on core connection/object typing.
- **Integration role:** Policy layer for traffic filtering tied to interfaces/ports.
- **Risks:** Binding operations are runtime security controls; mismatched filter names/portdev can silently break intended isolation.
- **Study notes:** Filter definitions and per-port bindings are separate object classes; both need lifecycle management.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-qemu.h`
- **Purpose:** QEMU/KVM-driver-specific escape hatches for monitor and guest-agent commands plus monitor event subscription.
- **Important symbols/config:** monitor command APIs (`virDomainQemuMonitorCommand*`, `HMP` flag), attach by pid, agent command timeout constants, monitor event register/deregister with regex/nocase filters.
- **Dependencies:** Includes `libvirt.h`; uses domain/connection object types and free callback conventions.
- **Integration role:** Advanced integrations when generic libvirt API is insufficient and direct QEMU protocol interactions are needed.
- **Risks:** Monitor/agent commands are backend-specific and can be brittle across QEMU versions; file-descriptor passing API requires careful fd ownership.
- **Study notes:** Use as last resort; prefer stable generic APIs when possible.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-secret.h`
- **Purpose:** Secret object lifecycle/value management and secret-related events.
- **Important symbols/config:** `virSecretPtr`; usage types (`VOLUME`, `CEPH`, `ISCSI`, `TLS`, `VTPM`); list/filter flags (`EPHEMERAL`, `PRIVATE`); define/get/set/undefine/value retrieval APIs; event registration enums.
- **Dependencies:** Core connection types, event callback infrastructure.
- **Integration role:** Credential material storage for storage/network/auth integrations.
- **Risks:** `virSecretGetValue` exposes raw bytes; callers must secure memory and logs. Private/ephemeral semantics must match threat model.
- **Study notes:** Usage tuple (`usageType`, `usageID`) is key for lookup and binding to consuming subsystems.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-storage.h`
- **Purpose:** Storage pool and storage volume APIs: discovery, lifecycle, data transfer, resizing, wiping, and events.
- **Important symbols/config:** `virStoragePoolPtr`, `virStorageVolPtr`; pool/vol state enums, build/create/delete/resize/wipe flags; XML inactive flag; pool source discovery/capabilities; sparse upload/download flags; lifecycle event registration.
- **Dependencies:** Uses core connection and stream APIs (`virStreamPtr`) plus shared typed/event patterns.
- **Integration role:** Main storage control plane for VM disk provisioning and data I/O in libvirt-managed environments.
- **Risks:** Destructive operations (`DELETE_ZEROED`, wipe algorithms, resize shrink) can be irreversible; pool create/build flags have mutual exclusivity constraints.
- **Study notes:** Many APIs return allocated strings/objects requiring free/ref discipline; choose `GetInfoFlags` when physical allocation visibility matters.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt-stream.h`
- **Purpose:** Generic stream transport abstraction for bulk/sparse data transfer with sync or event-driven modes.
- **Important symbols/config:** `virStreamNew`, send/recv primitives, sparse hole APIs, source/sink callback families (`SendAll`, `RecvAll`, sparse variants), stream event callbacks, finish/abort/free lifecycle.
- **Dependencies:** Depends on connection type and event framework conventions.
- **Integration role:** Used by higher-level APIs (e.g., volume upload/download) to move large payloads over libvirt RPC channels.
- **Risks:** Callback error signaling and errno discipline matter; nonblocking/event mode requires robust reactor integration to avoid stalls.
- **Study notes:** Sparse callbacks introduce extra state machine complexity; test hole/data transitions thoroughly.

### `sources/virtualization-containers/libvirt/include/libvirt/libvirt.h`
- **Purpose:** Umbrella public header aggregating core libvirt subsystem headers.
- **Important symbols/config:** Defines `__VIR_LIBVIRT_H_INCLUDES__` gate, then includes common + host/domain/checkpoint/snapshot/event/interface/network/nodedev/nwfilter/secret/storage/stream.
- **Dependencies:** Central include contract for consumers; enables anti-direct-include checks in subheaders.
- **Integration role:** Canonical C include for standard libvirt API consumption.
- **Risks:** None functionally, but direct inclusion of subheaders bypassing this gate is intentionally blocked.
- **Study notes:** Driver-specific extensions (`libvirt-qemu.h`, `libvirt-lxc.h`) are separate includes by design.

### `sources/virtualization-containers/libvirt/include/libvirt/meson.build`
- **Purpose:** Build/install recipe for public libvirt headers.
- **Important symbols/config:** `libvirt_common_h_in`; `libvirt_include` file list; `configure_file` generates `libvirt-common.h` from template using merged configuration; `install_headers` installs both static headers and generated header.
- **Dependencies:** Meson `conf`/`configuration_data` inputs; relies on `includedir`.
- **Integration role:** Ensures generated version/config macros are materialized and headers are exported consistently.
- **Risks:** Omitting a header from `libvirt_include` or misconfigured `conf` affects install completeness/ABI consumer expectations.
- **Study notes:** Generated header path/name parity (`@BASENAME@`) is part of include stability.

### `sources/virtualization-containers/libvirt/include/libvirt/virterror.h`
- **Purpose:** Error model/types and error handling APIs for libvirt.
- **Important symbols/config:** `virError`, `virErrorLevel`, `virErrorDomain`, `virErrorNumber`; global and per-connection error retrieval/reset/copy APIs; error callback registration (`virSetErrorFunc`, `virConnSetErrorFunc`).
- **Dependencies:** Includes `libvirt.h`; references many object pointer types in `virError` (some deprecated fields).
- **Integration role:** Cross-cutting diagnostics layer used after API failures or via async callbacks.
- **Risks:** `virError` object fields may hold non-refcounted object pointers (explicitly warned); deprecated fields should not be relied on for object lifetime.
- **Study notes:** Enum comments document historical compatibility quirks (notably 0.7.x/0.8.0 code shift); useful when debugging mixed-version environments.

