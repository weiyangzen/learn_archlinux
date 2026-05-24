# Research: sources/virtualization-containers/libvirt/src/libvirt_driver_modules.syms

Source group: `group-029578-a83b34cac42d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/libvirt-secret.c`
- **Purpose:** Public `virSecret*` API entrypoints; thin wrappers over `conn->secretDriver` callbacks.
- **Important symbols/config:** Lookup/list/define/value APIs, event APIs (`virConnectSecretEventRegisterAny/DeregisterAny`), refcount APIs (`virSecretRef/Free`), UUID helpers (`virUUIDParse/Format`), common validation/error pattern (`virResetLastError`, `virCheck*`, `virDispatchError`).
- **Dependencies:** `datatypes.h` object layouts (`virSecretPtr`, `virConnectPtr`), driver vtable in `conn->secretDriver`, logging via `virlog`.
- **Integration role:** Stable frontend contract; backend-specific behavior delegated to secret drivers (local/remote).
- **Risks:** Capability variance (`virReportUnsupportedError` paths common), strict connection matching for event registration, RO-connection checks on some operations (notably `virSecretGetValue`) can surprise callers; returned strings/pointers may be internal object storage.
- **Study notes:** This file is mostly policy/validation glue; real semantics live in driver implementations.

### `sources/virtualization-containers/libvirt/src/libvirt-storage.c`
- **Purpose:** Public storage pool/volume API surface (`virStoragePool*`, `virStorageVol*`) and storage-pool event registration.
- **Important symbols/config:** Modern list-all APIs (`virConnectListAllStoragePools`, `virStoragePoolListAllVolumes`), deprecated racy list APIs kept for compatibility, lifecycle ops (define/create/build/destroy/delete/refresh), stream-integrated upload/download, capabilities query (`virConnectGetStoragePoolCapabilities`).
- **Dependencies:** `conn->storageDriver` callback table; stream object compatibility checks (`vol->conn == stream->conn`); UUID and generic validation macros.
- **Integration role:** Main abstraction layer between applications and storage backend drivers.
- **Risks:** Deprecated name-list APIs are explicitly race-prone; many operations are backend-optional; mutating calls enforce RO checks; cross-object consistency is validated in some paths (stream) but less explicit in others (e.g., clone volume connection assumptions delegated to driver).
- **Study notes:** Good map of which storage operations are synchronous wrappers vs async-stream setup points.

### `sources/virtualization-containers/libvirt/src/libvirt-stream.c`
- **Purpose:** Public stream transport API plus convenience bulk-transfer helpers (normal and sparse).
- **Important symbols/config:** Core I/O (`virStreamSend/Recv/RecvFlags`), sparse helpers (`SendHole`, `RecvHole`, `SparseSendAll`, `SparseRecvAll`), lifecycle (`Finish`, `Abort`, `Free`, `Ref`), event callbacks for nonblocking streams, payload cap `VIR_NET_MESSAGE_LEGACY_PAYLOAD_MAX`.
- **Dependencies:** Stream driver callbacks (`stream->driver->...`), GLib alloc helpers (`g_new0`, `g_autofree`), shared error framework.
- **Integration role:** Generic transport primitive used by higher APIs (notably storage upload/download, migration tunnels).
- **Risks:** Helper callbacks must obey strict contracts (negative on error, progress on success) or loops can stall; nonblocking streams cannot use `SendAll/RecvAll` helpers; return codes `-2`/`-3` add stateful handling requirements.
- **Study notes:** Error-preservation pattern in helper cleanup is important (`virErrorPreserveLast` + `virStreamAbort`).

### `sources/virtualization-containers/libvirt/src/libvirt.c`
- **Purpose:** Core library bootstrap, driver registration, connection opening/closing, global state-driver lifecycle, and default auth behavior.
- **Important symbols/config:** Global driver registries (`virConnectDriverTab`, `virStateDriverTab`, `MAX_DRIVERS`), shared secondary drivers, `virGlobalInit`/`virInitialize`, URI resolution/probing in `virConnectOpenInternal`, feature-sensitive driver selection (compile-time `WITH_*`), typed parameter validation.
- **Dependencies:** Large cross-subsystem set (`driver.h`, URI/parser/conf, TLS/RPC/event, access manager, optional curl and hypervisor driver modules).
- **Integration role:** Central orchestrator deciding which backend driver handles a connection and initializing library-wide facilities.
- **Risks:** Global mutable registries imply ordering/thread-safety sensitivity (noted by TODO comments); embedded mode (`/embed`) has strict path/module constraints; auth default is interactive stdin/stdout and unsuitable for noninteractive contexts.
- **Study notes:** Driver selection logic (scheme filters, `localOnly`/`remoteOnly`, alias/default URI handling) is key to understanding connection behavior.

### `sources/virtualization-containers/libvirt/src/libvirt.conf`
- **Purpose:** Client-side config template for URI aliases and default URI.
- **Important symbols/config:** `uri_aliases` array format, `uri_default`.
- **Dependencies:** Parsed by config loader used in `virConnectOpenInternal`.
- **Integration role:** Influences implicit connection target resolution when apps pass no URI.
- **Risks:** Misconfigured alias/default can silently redirect connections.
- **Study notes:** Environment variable `LIBVIRT_DEFAULT_URI` takes precedence over this file in code path shown.

### `sources/virtualization-containers/libvirt/src/libvirt.pc.in`
- **Purpose:** Build-tree `pkg-config` template for language bindings/tooling against source checkout.
- **Important symbols/config:** Build-dir paths (`prefix/libdir/includedir`), API XML paths, `Libs: -lvirt`, include flags for build + source include dirs.
- **Dependencies:** Autotools substitution (`@...@` variables).
- **Integration role:** Developer/build integration metadata, not runtime logic.
- **Risks:** Intended as “dummy” source-tree aid; installed/packaged contexts need correct generated paths.
- **Study notes:** Includes compatibility variables for qemu/lxc API XML.

### `sources/virtualization-containers/libvirt/src/libvirt_driver_modules.syms`
- **Purpose:** Symbol export list gated by `--with-driver-modules`.
- **Important symbols/config:** `virDriverLoadModule`.
- **Dependencies:** Linker/version-script machinery.
- **Integration role:** Controls visibility of module-loader entrypoint when modular drivers are enabled.
- **Risks:** ABI/export drift if symbol lists and code diverge.
- **Study notes:** Minimal, feature-gated export surface.

### `sources/virtualization-containers/libvirt/src/libvirt_esx.syms`
- **Purpose:** ESX-specific exported symbol list enabled with `WITH_ESX`.
- **Important symbols/config:** VMX parsing, datastore path utilities, VI lookup/type allocation helpers.
- **Dependencies:** ESX submodules (`esx_driverpriv`, `esx_util`, `esx_vi*`).
- **Integration role:** Exposes selected ESX internals for dependent components/tests/tools.
- **Risks:** Tight ABI coupling to ESX internals; generated-type symbols are especially sensitive.
- **Study notes:** Presence indicates non-public but link-visible ESX helper API surface.

### `sources/virtualization-containers/libvirt/src/libvirt_hyperv.syms`
- **Purpose:** Hyper-V specific symbol export list.
- **Important symbols/config:** `facility` (from `hyperv_wmi.c`).
- **Dependencies:** Hyper-V WMI implementation.
- **Integration role:** Very small Hyper-V private export surface.
- **Risks:** Single-symbol exposure suggests fragile dependency if renamed/removed.
- **Study notes:** Minimalist compared to other backend `.syms` files.

### `sources/virtualization-containers/libvirt/src/libvirt_internal.h`
- **Purpose:** Internally exported header for cross-module/private APIs; explicitly ABI-sensitive.
- **Important symbols/config:** State lifecycle APIs, `virDrvFeature` enum (migration/remote/capability flags), migration helper prototypes (v1/v2/v3 and params variants), `virTypedParameterValidateSet`, `virStreamInData`.
- **Dependencies:** `internal.h`, driver/remote protocol expectations.
- **Integration role:** Contract between core, remote driver, and other internal modules.
- **Risks:** Header warns append-only ABI discipline; reordering/changing definitions can break remote wire compatibility.
- **Study notes:** `virDrvFeature` values are protocol-significant and must stay stable.

### `sources/virtualization-containers/libvirt/src/libvirt_libssh.syms`
- **Purpose:** Export list for libssh-backed RPC SSH session/channel helpers.
- **Important symbols/config:** Session auth method registration, connection, host key verification, channel read/write.
- **Dependencies:** `rpc/virnetlibsshsession.h` implementation.
- **Integration role:** Private SSH transport plumbing for remote connections.
- **Risks:** Security-sensitive surface (auth + host key policy); ABI changes impact remote transport stack.
- **Study notes:** Mirrors libssh2 variant conceptually, with library-specific implementation.

### `sources/virtualization-containers/libvirt/src/libvirt_libssh2.syms`
- **Purpose:** Export list for libssh2-backed RPC SSH session/channel helpers.
- **Important symbols/config:** Auth method hooks, callback setup, connect, host key verification, channel I/O, auth reset.
- **Dependencies:** `rpc/virnetsshsession.h`.
- **Integration role:** Alternative SSH transport backend for remote driver.
- **Risks:** Same security/ABI concerns as libssh variant; dual backend parity must be maintained.
- **Study notes:** Useful for comparing capability parity between libssh and libssh2 transports.

### `sources/virtualization-containers/libvirt/src/libvirt_linux.syms`
- **Purpose:** Linux-specific private symbol exports.
- **Important symbols/config:** Host CPU topology/stat helpers (`virHostCPUGet*`, `virHostCPUGetStatsLinux`).
- **Dependencies:** `util/virhostcpu.h` and Linux platform data sources.
- **Integration role:** Shared Linux CPU introspection helpers available across internal components.
- **Risks:** Kernel/sysfs/proc variability can affect behavior; API consumers assume Linux semantics.
- **Study notes:** Platform-conditional internals separated from generic code.

### `sources/virtualization-containers/libvirt/src/libvirt_logging.syms`
- **Purpose:** Export list for domain log context and log manager internals.
- **Important symbols/config:** `domainLogContext*` APIs and `virLogManager*` APIs.
- **Dependencies:** `hypervisor/domain_logcontext.h`, `logging/log_manager.h`.
- **Integration role:** Internal logging subsystem interfaces used across daemon/hypervisor layers.
- **Risks:** Logging paths can carry sensitive VM output; ABI changes can break log tooling/consumers.
- **Study notes:** Distinct separation between per-domain context and central manager responsibilities.

### `sources/virtualization-containers/libvirt/src/libvirt_lxc.syms`
- **Purpose:** Versioned public symbol map for `libvirt-lxc.so`.
- **Important symbols/config:** Version blocks (`LIBVIRT_LXC_1.0.2`, `1.0.4`, `2.0.0`) and symbol inheritance chains.
- **Dependencies:** Public LXC APIs (`virDomainLxcEnterNamespace`, security label, cgroup enter).
- **Integration role:** Enforces symbol-version ABI compatibility for LXC-specific client library.
- **Risks:** Incorrect version script edits can break runtime compatibility guarantees despite stable SONAME.
- **Study notes:** Unlike private `.syms` lists, this one encodes strict introduced-in-version semantics.

### `sources/virtualization-containers/libvirt/src/libvirt_openvz.syms`
- **Purpose:** OpenVZ-specific exported symbol list gated by `WITH_OPENVZ`.
- **Important symbols/config:** Config/capability helpers (`openvzCapsInit`, config param readers, XML option symbol).
- **Dependencies:** `openvz/openvz_conf.h`.
- **Integration role:** Internal/backend support surface for OpenVZ integration.
- **Risks:** Feature-gated backend surface can bit-rot when OpenVZ builds are less common.
- **Study notes:** Mainly configuration and capability bootstrap helpers.

