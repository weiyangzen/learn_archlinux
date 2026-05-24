# Research: sources/virtualization-containers/libvirt/src/libvirt-domain-checkpoint.c

Source group: `group-029576-c58ba369ca93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/README`
- **Purpose:** Top-level map of `src/` responsibilities: core library code, driver layout, and module boundaries.
- **Important config/contracts:** `util/` is globally includable; `conf/` is only for driver implementations; hypervisor and secondary drivers may be loadable modules.
- **Dependencies:** Drivers may depend only on public API plus `util/` and `conf/`; cross-driver build dependencies are explicitly forbidden.
- **Integration role:** Defines architectural layering for how `libvirt.so`, `libvirtd`, and per-driver convenience libraries are composed.
- **Risks:** Violating dependency rules can break modular `dlopen()` builds and create hidden link/runtime coupling.
- **Study notes:** Treat this file as a governance spec for where new code should live.

## FILE: `sources/virtualization-containers/libvirt/src/admin_protocol-structs`
- **Purpose:** Wire-level admin RPC data model (XDR-like structs + procedure enum) for daemon administration operations.
- **Important symbols/configuration:** `admin_typed_param(_value)` typed union; entity handles `admin_nonnull_server/client`; `enum admin_procedure` IDs 1..20 map API calls to RPC opcodes.
- **Dependencies:** Uses fixed-width integer types and string typedefs (`admin_nonnull_string`, `admin_string`) defined elsewhere in protocol headers.
- **Integration role:** Shared contract between admin client library and server dispatcher; procedure numbers must stay consistent.
- **Risks:** ABI/protocol drift if enum order/values change; typed union misuse can cause decoding/type mismatches.
- **Study notes:** Track this alongside generated RPC stubs and admin API wrappers to confirm opcode-to-handler mapping.

## FILE: `sources/virtualization-containers/libvirt/src/datatypes.c`
- **Purpose:** Implements allocation/disposal lifecycle for libvirt public handle objects (connect, domain, network, storage, admin objects, etc.).
- **Important symbols/configuration:** `virDataTypesOnceInit` class registration; `virGet*` constructors; `*Dispose` destructors; thread-local dispose flags `connectDisposed`/`admConnectDisposed`; close-callback helper objects with locking.
- **Dependencies:** `datatypes.h`, `virobject` class/refcount system, GLib alloc/string helpers, `viruuid`, error/logging subsystems, driver callbacks (`conn->driver->connectClose`).
- **Integration role:** Central object-factory layer used by API entry points and drivers; enforces refcount ownership chains (child object refs parent connection/domain/server).
- **Risks:** Callback registration/unregistration misuse, driver-private cleanup callbacks, and object lifetime cycles can cause leaks/UAF if invariants are broken.
- **Study notes:** Follow each `virGet*` with matching `Dispose` to understand ownership and where driver hooks run during teardown.

## FILE: `sources/virtualization-containers/libvirt/src/datatypes.h`
- **Purpose:** Declares internal object layouts and validation macros for all major libvirt handle types.
- **Important symbols/configuration:** `virCheck*Return/Goto` macros for runtime type validation + error dispatch; `VIR_DOMAIN_DEBUG` formatting macro family; structs `_virConnect`, `_virDomain`, `_virNetwork`, `_virAdm*`, etc.
- **Dependencies:** Includes `internal.h`, `driver.h`, thread/object/UUID internals; heavily tied to `virObject` class system.
- **Integration role:** Shared internal contract between API wrappers and drivers for type safety, object identity, and callback metadata.
- **Risks:** Macro-based checks rely on proper class initialization; incorrect direct field access without lock rules (documented in `_virConnect`) can cause races.
- **Study notes:** Use this header as canonical ownership/shape reference when reading any `libvirt-*.c` API file.

## FILE: `sources/virtualization-containers/libvirt/src/driver-hypervisor.h`
- **Purpose:** Declares the hypervisor driver vtable ABI (`virHypervisorDriver`) and all function-pointer signatures for domain/host operations.
- **Important symbols/configuration:** Hundreds of `virDrv*` typedefs; final `_virHypervisorDriver` struct is the dispatch surface from public APIs to backend drivers.
- **Dependencies:** Requires inclusion via `driver.h`; depends on many libvirt core types (`virDomainPtr`, `virTypedParameterPtr`, streams, snapshots, checkpoints, etc.).
- **Integration role:** Primary polymorphic interface implemented by backends like QEMU/Xen/ESX; `conn->driver->...` calls in API code land here.
- **Risks:** Signature/order changes are high-impact ABI breaks for in-tree and module drivers; many legacy entry points require careful compatibility handling.
- **Study notes:** Group methods by domain lifecycle, migration, storage/block, events, snapshots/checkpoints for manageable comprehension.

## FILE: `sources/virtualization-containers/libvirt/src/driver-interface.h`
- **Purpose:** Defines vtable contract for host network interface management drivers.
- **Important symbols/configuration:** `virInterfaceDriver` with list/lookup/XML define/undefine/create/destroy and transactional change methods (`ChangeBegin/Commit/Rollback`).
- **Dependencies:** Included only through `driver.h`; uses `virInterfacePtr`/`virConnectPtr`.
- **Integration role:** Secondary/shared driver slot (`conn->interfaceDriver`) serving interface-related public APIs.
- **Risks:** Partial driver implementations can expose inconsistent behavior across list/lookup/state APIs.
- **Study notes:** Transactional change hooks indicate drivers may support staged config updates.

## FILE: `sources/virtualization-containers/libvirt/src/driver-network.h`
- **Purpose:** Defines network virtualization driver interface (virtual networks and network ports).
- **Important symbols/configuration:** `virNetworkDriver` includes network lifecycle ops, XML ops, autostart/status, DHCP leases, per-network metadata, and network-port CRUD/params.
- **Dependencies:** Via `driver.h`; uses event callback types and typed parameters.
- **Integration role:** Shared/driver-specific network backend behind `virNetwork*` and `virNetworkPort*` APIs.
- **Risks:** Event registration, metadata semantics, and port parameter handling can diverge per backend.
- **Study notes:** Pay attention to `_Flags` variants and port-level APIs; these are newer extension points.

## FILE: `sources/virtualization-containers/libvirt/src/driver-nodedev.h`
- **Purpose:** Defines node device discovery/control driver contract.
- **Important symbols/configuration:** `virNodeDeviceDriver` includes enumerate, lookup (including SCSI WWN), XML inspect, capability listing, define/create/destroy/update, autostart, events.
- **Dependencies:** Through `driver.h`; relies on `virNodeDevicePtr` and node-device event callbacks.
- **Integration role:** Backend for host hardware inventory and mediated lifecycle operations.
- **Risks:** Hardware-specific behavior and capability filtering can vary; persistent vs active semantics may be backend-dependent.
- **Study notes:** Note coexistence of legacy and newer define/undefine/update APIs.

## FILE: `sources/virtualization-containers/libvirt/src/driver-nwfilter.h`
- **Purpose:** Defines network filter and filter-binding driver entry points.
- **Important symbols/configuration:** `virNWFilterDriver` includes filter lookup/define/undefine/XML plus binding lookup/create/delete/list/XML.
- **Dependencies:** Included via `driver.h`; uses `virNWFilterPtr` and `virNWFilterBindingPtr`.
- **Integration role:** Backend for network traffic filter policy objects consumed by domain/network stack.
- **Risks:** Binding lifecycle correctness is critical; dangling bindings can desync policy vs attached interfaces.
- **Study notes:** `Ref/Free` typedefs exist but are not in struct, suggesting older/auxiliary interfaces nearby.

## FILE: `sources/virtualization-containers/libvirt/src/driver-secret.h`
- **Purpose:** Defines secret storage driver interface.
- **Important symbols/configuration:** `virSecretDriver` supports lookup by UUID/usage, define/XML, set/get value, undefine, list APIs, and secret events.
- **Dependencies:** Through `driver.h`; uses `virSecretPtr` plus event callbacks.
- **Integration role:** Pluggable backend for sensitive material used by storage/network/auth integrations.
- **Risks:** Secret value handling is security-critical; backend mistakes can leak plaintext or mishandle sizes/flags.
- **Study notes:** Compare set/get value flag semantics with callers to ensure secure-path assumptions.

## FILE: `sources/virtualization-containers/libvirt/src/driver-state.h`
- **Purpose:** Defines daemon/driver lifecycle hooks for initialization, reload, stop, cleanup, and shutdown phases.
- **Important symbols/configuration:** `virDrvStateInitResult`; `virStateDriver` with `initialized` flag and lifecycle callbacks.
- **Dependencies:** Via `driver.h`; uses `virStateInhibitCallback`.
- **Integration role:** Coordinates process-level driver state management outside per-connection APIs.
- **Risks:** Incorrect init/cleanup ordering can leave global resources stale or block shutdown.
- **Study notes:** Distinguish per-driver state lifecycle from per-connection driver vtables.

## FILE: `sources/virtualization-containers/libvirt/src/driver-storage.h`
- **Purpose:** Defines storage pool/volume driver contract.
- **Important symbols/configuration:** `virStorageDriver` includes pool discovery/lifecycle/build/refresh/autostart, volume CRUD/clone/wipe/resize/path/XML, stream upload/download, and pool events.
- **Dependencies:** Through `driver.h`; depends on storage structs, typed params, streams, event callbacks.
- **Integration role:** Backend for `virStoragePool*` and `virStorageVol*` APIs used by hypervisor and management tooling.
- **Risks:** Data-destructive ops (`delete`, `wipe`, `resize`) and stream paths demand strict backend validation.
- **Study notes:** Signature names show some historical parameter naming inconsistencies; check call sites, not just typedef names.

## FILE: `sources/virtualization-containers/libvirt/src/driver-stream.h`
- **Purpose:** Defines stream transport abstraction used by multiple subsystems.
- **Important symbols/configuration:** `virStreamDriver` methods for send/recv, sparse hole send/recv, event callback lifecycle, finish/abort.
- **Dependencies:** Included via `driver.h`; bound to `virStreamPtr` and event callback types.
- **Integration role:** Common I/O layer for console/channels, migration, storage transfers, screenshots, etc.
- **Risks:** Event callback lifecycle bugs can leak callbacks or deadlock async paths; sparse hole semantics must match backend capabilities.
- **Study notes:** `RecvFlags`/hole APIs indicate support for advanced stream modes beyond plain byte transport.

## FILE: `sources/virtualization-containers/libvirt/src/driver.c`
- **Purpose:** Implements driver loading helpers, autostart marker logic, per-thread cached secondary connections, URI-path validation, and global feature classification.
- **Important symbols/configuration:** `virDriverLoadModule`, `DEFAULT_DRIVER_DIR`, `virDriverShouldAutostart`, thread-local caches (`connectInterface` etc.), `virConnectValidateURIPath`, `virDriverFeatureIsGlobal`.
- **Dependencies:** Module/file/thread utilities, identity delegation (`virIdentity*`), typed params, core connect APIs.
- **Integration role:** Glue between module system and runtime connection dispatch; provides utility behavior shared across drivers.
- **Risks:** Thread-local cache lifetime/override correctness; identity delegation failures during cached connection creation; compatibility exception for root `qemu:///session` and `vbox:///session`.
- **Study notes:** Global feature handling intentionally overrides per-driver claims for certain RPC-level features.

## FILE: `sources/virtualization-containers/libvirt/src/driver.h`
- **Purpose:** Aggregates all driver interface headers and defines driver registration/selection structures.
- **Important symbols/configuration:** `virDrvOpenStatus`, `VIR_DRV_SUPPORTS_FEATURE`, `virConnectDriver` (URI scheme constraints + pointers to subsystem drivers), registration APIs (`virRegisterConnectDriver`, shared driver setters).
- **Dependencies:** Internal headers plus included per-subsystem driver headers guarded by `__VIR_DRIVER_H_INCLUDES___`.
- **Integration role:** Central internal API for connecting driver implementations into libvirt core.
- **Risks:** Misdeclared URI scheme/flags in `virConnectDriver` can cause incorrect driver probing or routing.
- **Study notes:** This is the top-level index for all driver-facing internal contracts.

## FILE: `sources/virtualization-containers/libvirt/src/internal.h`
- **Purpose:** Core internal utility header for libvirt library code: portability, diagnostics, string/flag helpers, validation macros, compile-time behavior.
- **Important symbols/configuration:** `IN_LIBVIRT`, translation `_()`, string macros (`STREQ`, `NULLSTR_*`), flag validation macros (`virCheckFlags*`, exclusivity/requirement helpers), arg validators, overflow helpers, warning pragmas, attribute helpers (`ATTRIBUTE_MOCKABLE`, conditional `ATTRIBUTE_NONNULL`).
- **Dependencies:** Standard C headers, GLib compat, public libvirt headers.
- **Integration role:** Foundational include used almost everywhere; standardizes error reporting and guard patterns.
- **Risks:** Macro-heavy design can hide control flow and variable assumptions (`flags`, `ctl` expected in scope); misuse leads to subtle bugs.
- **Study notes:** When auditing APIs, first identify which `virCheck*` and flag macros gate execution paths.

## FILE: `sources/virtualization-containers/libvirt/src/libvirt-admin.pc.in`
- **Purpose:** `pkg-config` template for building admin language bindings against an in-tree (build-dir) libvirt.
- **Important symbols/configuration:** `prefix/libdir/includedir/source_includedir` point at build/source tree; `Libs: -lvirt-admin`; `libvirt_admin_api` path exported.
- **Dependencies:** Substituted by build system placeholders like `@abs_top_builddir@`, `@VERSION@`.
- **Integration role:** Developer/build tooling metadata, not runtime code.
- **Risks:** Intended as “dummy” source-tree helper; installing/using it in production paths could point consumers at non-installed artifacts.
- **Study notes:** Useful for local binding generation and CI against uninstalled builds.

## FILE: `sources/virtualization-containers/libvirt/src/libvirt-domain-checkpoint.c`
- **Purpose:** Public API wrappers for `virDomainCheckpointPtr` lifecycle and operations.
- **Important symbols/configuration:** Getter APIs (`GetName/GetDomain/GetConnect`), create/list/lookup/parent/delete, ref/free; strict flag checks (`VIR_EXCLUSIVE_FLAGS_GOTO`, `VIR_REQUIRE_FLAG_GOTO`, read-only checks).
- **Dependencies:** `datatypes.h` validation macros, `conn->driver->domainCheckpoint*` vtable methods, error/log dispatch framework.
- **Integration role:** Thin validation/dispatch layer from public API into hypervisor driver implementations.
- **Risks:** Behavior is backend-dependent for unsupported features; callers must handle `VIR_ERR_NO_DOMAIN_CHECKPOINT` and read-only restrictions correctly.
- **Study notes:** Good exemplar of libvirt API wrapper pattern: reset error, validate object/args/flags, delegate driver call, dispatch error on failure.

