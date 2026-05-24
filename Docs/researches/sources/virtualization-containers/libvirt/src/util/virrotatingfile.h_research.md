# Research: sources/virtualization-containers/libvirt/src/util/virrotatingfile.h

Source group: `group-029663-ae377860c99b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/util/virprocess.h`
- Purpose: public process-management interface (wait/kill/limits/affinity/namespaces/scheduler/stat parsing).
- Important symbols/config: `virProcessSchedPolicy`, `virProcessNamespaceFlags`, `/proc/.../stat` field enum with `G_STATIC_ASSERT(VIR_PROCESS_STAT_EXIT_CODE == 51)`, async-signal-safe callback contracts for namespace/fork helpers.
- Dependencies: `virbitmap`, `virenum`, GLib attributes/macros, POSIX `pid_t`.
- Integration role: shared low-level API used by drivers/utilities that need PID lifecycle control and host process introspection.
- Risks: Linux/procfs and namespace assumptions; callback safety requirements are easy to violate; enum<->proc field count must stay synchronized with kernel docs.
- Study notes: pair with implementation for signal escalation behavior (`virProcessKillPainfully*`) and namespace FD handling guarantees.

### FILE: `sources/virtualization-containers/libvirt/src/util/virqemu.c`
- Purpose: convert selected JSON objects into QEMU comma-delimited `key=value` CLI fragments.
- Important symbols/config: recursive formatter `virQEMUBuildCommandLineJSONRecurse`, array strategies `...JSONArrayNumbered` and `...JSONArrayObjectsStr`, comma escaping via `virQEMUBuildBufferEscapeComma`.
- Dependencies: `virJSONValue*` API, `virBuffer`, libvirt error/log layers.
- Integration role: utility bridge between structured QMP-like properties and legacy CLI option strings.
- Risks: nested arrays explicitly unsupported; array converter fallback paths are subtle; malformed/NULL JSON nodes hard-fail; behavior depends on caller-supplied array formatter.
- Study notes: verify callers always trim trailing commas and pass correct `skipKey`/array formatter for each QEMU option schema.

### FILE: `sources/virtualization-containers/libvirt/src/util/virqemu.h`
- Purpose: declaration surface for QEMU JSON→CLI helpers.
- Important symbols/config: `virQEMUBuildCommandLineJSONArrayFormatFunc`, array formatter variants, top-level `virQEMUBuildCommandLineJSON`.
- Dependencies: `virbuffer.h`, `virjson.h`, libvirt `internal.h`.
- Integration role: shared contract for QEMU commandline-building codepaths.
- Risks: formatter callback contract is implicit; misuse can generate syntactically valid but semantically wrong QEMU args.
- Study notes: map which callers use numbered arrays vs `{"str":...}` arrays.

### FILE: `sources/virtualization-containers/libvirt/src/util/virrandom.c`
- Purpose: random utilities (bits, floats, bounded ints, byte streams, WWN, tokens).
- Important symbols/config: `gnutls_rnd(GNUTLS_RND_RANDOM)`, OUI constants (`QUMRANET`, `XEN`, `VMWARE`, etc.), `virRandomGenerateWWN`, `virRandomToken`.
- Dependencies: GnuTLS crypto, GLib allocation helpers, libvirt error/log layers.
- Integration role: central randomness provider for IDs/secrets-ish tokens and virtualization identifiers.
- Risks: hard dependency on GnuTLS RNG availability; `virRandomToken` hex encodes low nibble before high nibble (nonstandard representation); unsupported `virt_type` is hard error.
- Study notes: confirm all consumers treat generated tokens as opaque and not as canonical hex bytes.

### FILE: `sources/virtualization-containers/libvirt/src/util/virrandom.h`
- Purpose: public API for random generation utilities.
- Important symbols/config: mockable `virRandomBits`/`virRandomBytes`; simple helpers `virRandom`, `virRandomInt`, `virRandomToken`.
- Dependencies: `internal.h` attributes/macros.
- Integration role: testable randomness abstraction across util and driver code.
- Risks: callers may assume cryptographic guarantees beyond what wrappers/documentation state.
- Study notes: check test suites that override `ATTRIBUTE_MOCKABLE` functions for deterministic behavior.

### FILE: `sources/virtualization-containers/libvirt/src/util/virresctrl.c`
- Purpose: implementation of Linux `resctrl` (CAT/MBA/CMT/PERF_PKG_MON) capability discovery, allocation, monitor group management, and stats collection.
- Important symbols/config: `SYSFS_RESCTRL_PATH`, enum mappings (`virCache*`, `virResctrl*`), object types (`virResctrlInfo`, `virResctrlAlloc`, `virResctrlMonitor`), schemata parse/format helpers, `virResctrlAllocGetUnused`/`virResctrlAllocAssign`.
- Dependencies: sysfs files under `/sys/fs/resctrl`, `virBitmap`, `virFile*`, `virDir*`, `virobject`, locking via `flock`.
- Integration role: core host-side resource partitioning/telemetry backend used by higher-level domain CPU tuning and monitoring flows.
- Risks: tightly coupled to evolving kernel resctrl file layout; heavy sparse-array/manual-memory logic is bug-prone; lock discipline relies on cooperative file-lock users; many “file missing” branches distinguish unsupported vs fatal inconsistently.
- Study notes: high-value review targets are collision/fragmentation logic (`virResctrlAllocFindUnused`), schemata parse robustness, and monitor stats parsing for mixed integer/float features.

### FILE: `sources/virtualization-containers/libvirt/src/util/virresctrl.h`
- Purpose: public API/types for resctrl capabilities, allocations, and monitor objects/stats.
- Important symbols/config: `virCacheType`, `virResctrlMonitorType`, `virResctrlInfoPerCache`, `virResctrlInfoMemBWPerNode`, `virResctrlMonitorStats`.
- Dependencies: `virobject`, `virenum`, common libvirt macros.
- Integration role: stable interface used by XML parsing/formatting and runtime orchestration code.
- Risks: API consumers must respect object lifecycle and sparse semantics (`*_IsEmpty`, callback iteration contracts).
- Study notes: verify feature consumers understand that monitor stats may be in `vals` or `dvals` depending on resource class.

### FILE: `sources/virtualization-containers/libvirt/src/util/virresctrlpriv.h`
- Purpose: private-only extension header exposing internal helper `virResctrlAllocGetUnused`.
- Important symbols/config: include guard enforcement via `LIBVIRT_VIRRESCTRLPRIV_H_ALLOW`.
- Dependencies: `virresctrl.h`.
- Integration role: limits internal/test-only API leakage while enabling targeted tests.
- Risks: accidental external include is compile-time error (intentional); private API stability is not guaranteed.
- Study notes: check test suites for assumptions about exact unused-mask calculation behavior.

### FILE: `sources/virtualization-containers/libvirt/src/util/virrotatingfile.c`
- Purpose: rolling file writer/reader with bounded size and backup chain (`base`, `base.0`, ...).
- Important symbols/config: `VIR_MAX_MAX_BACKUP=32`, writer rollover logic (`rename` cascade), reader multi-entry consume/seek by inode+offset.
- Dependencies: POSIX file APIs (`open`, `fstat`, `lseek`, `rename`, `unlink`), libvirt safe I/O wrappers and error/log modules.
- Integration role: reusable log-like persistence primitive for components needing bounded history files.
- Risks: no fsync/durability guarantees across rollover; inode stored in `off_t` internally; seek fallback assumes oldest entry handling when inode disappeared.
- Study notes: test edge cases at boundary writes (`maxlen`, newline split heuristic, `maxbackup==0` truncation mode).

### FILE: `sources/virtualization-containers/libvirt/src/util/virrotatingfile.h`
- Purpose: API for rotating writer/reader lifecycle and operations.
- Important symbols/config: constructors with `maxlen/maxbackup/trunc/mode`, append/consume/seek, metadata getters (`INode`, `Offset`).
- Dependencies: `internal.h` types.
- Integration role: abstraction boundary for callers that should not manage backup naming/rotation mechanics themselves.
- Risks: contract assumes single-writer semantics; concurrent external file mutation can break inode/offset expectations.
- Study notes: ensure callers persist inode+offset pairs if they expect resumable reads.

### FILE: `sources/virtualization-containers/libvirt/src/util/virscsi.c`
- Purpose: host SCSI device discovery/representation and list management.
- Important symbols/config: `virSCSIDevice` identity tuple `(adapter,bus,target,unit)`, sysfs probe helpers (`GetSgName`, `GetDevName`), `used_by` tracking, `virSCSIDeviceList`.
- Dependencies: Linux sysfs layout `/sys/bus/scsi/devices`, `virFile*`, `virDir*`, `virobject`.
- Integration role: backing utility for hostdev assignment and conflict tracking across domains/drivers.
- Risks: assumes single `scsi_generic`/`block` entry; relies on sysfs naming conventions; usage tracking correctness depends on callers pairing add/remove metadata.
- Study notes: verify list operations under lock in callers (list type is lockable but functions shown do not self-lock).

### FILE: `sources/virtualization-containers/libvirt/src/util/virscsi.h`
- Purpose: public declarations for SCSI device and list helpers.
- Important symbols/config: constructors/getters, usage markers, `virSCSIDeviceFileActor`, list CRUD-like helpers.
- Dependencies: `virobject`, `internal.h`.
- Integration role: typed interface for SCSI host device lifecycle in drivers/pools.
- Risks: ownership semantics are mixed (`Add`/`Steal`/`Del`); misuse can cause leaks or double-free patterns.
- Study notes: map each API to expected ownership transfer in consumers.

### FILE: `sources/virtualization-containers/libvirt/src/util/virscsihost.c`
- Purpose: generic `scsi_host` utilities (unique_id read, lookup by PCI parent, adapter-name parsing).
- Important symbols/config: Linux sysfs path `/sys/class/scsi_host`, accepted adapter prefixes (`scsi_host`, `fc_host`, `host`), platform `ENOSYS` stubs.
- Dependencies: sysfs, `virFile*`, `virDir*`, string parsing helpers.
- Integration role: resolves host adapter identity for storage/networking flows that refer to HBA topology.
- Risks: substring PCI matching on resolved symlink path may be brittle; non-Linux always unsupported.
- Study notes: confirm unique_id assumptions across HBAs and NPIV/vHBA scenarios.

### FILE: `sources/virtualization-containers/libvirt/src/util/virscsihost.h`
- Purpose: declarations for `scsi_host` helper functions.
- Important symbols/config: `virSCSIHostGetNumber` has nonnull attributes; lookup-by-parentaddr API.
- Dependencies: `internal.h`.
- Integration role: thin contract consumed by host adapter parsing and pool code.
- Risks: API returns raw strings/ints with minimal typing; caller-side validation remains important.
- Study notes: audit callsites for robust handling of `-1`/`NULL` fallback on unsupported platforms.

### FILE: `sources/virtualization-containers/libvirt/src/util/virscsivhost.c`
- Purpose: manage vhost-scsi target objects and usage tracking.
- Important symbols/config: configfs path `/sys/kernel/config/target/vhost/`, device node `/dev/vhost-scsi`, `virSCSIVHostDevice(List)` operations.
- Dependencies: filesystem checks/open, `virobject`, libvirt alloc/error/log helpers.
- Integration role: host capability and bookkeeping layer for vhost-scsi mediated device assignment.
- Risks: assumes fixed kernel paths; single `used_by` slot (not multi-tenant list like `virSCSIDevice`); no in-file synchronization despite lockable list type.
- Study notes: compare concurrency/ownership model vs `virscsi.c` to avoid inconsistent semantics.

### FILE: `sources/virtualization-containers/libvirt/src/util/virscsivhost.h`
- Purpose: public API for vhost-scsi device/list management.
- Important symbols/config: list operations, file iteration actor, `virSCSIVHostOpenVhostSCSI` marked mockable.
- Dependencies: `virobject`, `internal.h`.
- Integration role: shared interface for drivers that need vhost-scsi hostdev prep and conflict checks.
- Risks: caller must enforce locking discipline externally.
- Study notes: inspect tests mocking open failure and duplicate-device insertion behavior.

### FILE: `sources/virtualization-containers/libvirt/src/util/virseclabel.c`
- Purpose: constructors/copy/free helpers for security label config structs.
- Important symbols/config: `virSecurityLabelDefNew` defaults `relabel=true`; separate domain vs device label objects.
- Dependencies: GLib alloc/free.
- Integration role: low-level memory management utility for domain/device security XML handling.
- Risks: simple POD helpers; correctness depends on higher layers enforcing model/type compatibility.
- Study notes: check where `implicit`/`labelskip` flags are interpreted, since this file only stores them.

### FILE: `sources/virtualization-containers/libvirt/src/util/virseclabel.h`
- Purpose: defines security label data structures and APIs.
- Important symbols/config: `virDomainSeclabelType`, `virSecurityLabelDef`, `virSecurityDeviceLabelDef`.
- Dependencies: standard bool/types via compiler environment.
- Integration role: common schema representation shared by domain config/security drivers.
- Risks: no intrinsic validation; malformed combinations can exist until later processing.
- Study notes: correlate with XML parser/formatter and per-security-driver enforcement paths.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsecret.c`
- Purpose: secret lookup parsing/formatting/copying and secret value retrieval via secret driver hooks.
- Important symbols/config: `VIR_ENUM_IMPL(virSecretUsage)`, `virSecretLookupTypeDef` handlers, XML parse rules (`uuid` XOR `usage`), `virSecretGetSecretString`.
- Dependencies: libvirt connection/secret driver interfaces, UUID helpers, XML property helpers.
- Integration role: utility glue between XML config references and runtime secret fetch.
- Risks: assumes `conn->secretDriver` callbacks are valid; wrong usage-type mismatch becomes runtime error; returned secret buffer lifecycle/zeroization left to caller.
- Study notes: verify all consumers securely erase/free secret bytes after use.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsecret.h`
- Purpose: declarations/types for secret lookup and retrieval helpers.
- Important symbols/config: `virSecretLookupType` union with UUID/usage, API annotations for nonnull and warn-unused.
- Dependencies: `virxml`, `virenum`, `internal.h`.
- Integration role: shared secret reference contract across storage/network/auth features.
- Risks: union field validity depends entirely on `type`; manual clear/copy required.
- Study notes: prefer `virSecretLookupDefClear` in teardown paths to avoid stale usage strings.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsecureerase.c`
- Purpose: memory wiping helpers.
- Important symbols/config: `virSecureErase`, `virSecureEraseString`, optional `WITH_EXPLICIT_BZERO`.
- Dependencies: libc `memset`/`strlen`, build-time feature macro.
- Integration role: common primitive for best-effort sensitive-data cleanup.
- Risks: fallback to `memset` may be optimized away; comment explicitly acknowledges non-ideal security.
- Study notes: identify high-sensitivity callsites and prefer builds with `explicit_bzero` support.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsecureerase.h`
- Purpose: declarations for secure erase helpers.
- Important symbols/config: two simple APIs for raw buffers and C strings.
- Dependencies: `internal.h`.
- Integration role: small utility header for consistent explicit cleanup calls.
- Risks: API name implies stronger guarantees than fallback implementation can provide.
- Study notes: document threat model expectations at callsites using long-lived secret buffers.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsocket.c`
- Purpose: socket portability wrappers plus FD-passing helpers over Unix domain sockets.
- Important symbols/config: Windows errno mapping wrapper set (`vir_accept`, etc.), `virSocketSendFD`, `virSocketRecvFD`, generic `virSocketSendMsgWithFDs`.
- Dependencies: WinSock on Windows, `sendmsg/recvmsg` + SCM_RIGHTS on non-Windows, `virSetCloseExec`.
- Integration role: normalizes socket behavior and exposes cross-process descriptor transfer utility.
- Risks: FD passing unavailable on Windows (`ENOSYS`); strict control-message validation may reject unexpected ancillary layouts; caller must handle EINTR/partial-send semantics around payload protocol.
- Study notes: inspect higher-level protocols to ensure payload framing with passed FDs is unambiguous.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsocket.h`
- Purpose: platform abstraction header for sockets and FD-passing helpers.
- Important symbols/config: Windows macro remapping (`#define socket vir_socket` etc.), non-Windows includes and aliases (`closesocket -> close`).
- Dependencies: platform socket headers, `internal.h`.
- Integration role: ensures shared code can use POSIX-like names across OSes.
- Risks: macro remapping can surprise external includes/order; mixed direct/indirect socket calls may bypass wrappers.
- Study notes: verify compilation units include this header before raw socket API use on Windows builds.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsocketaddr.c`
- Purpose: comprehensive IP/socket-address parsing, formatting, mask/prefix math, range checks, PTR-domain and byte extraction.
- Important symbols/config: `virSocketAddrParse*`, `Format*`, mask/broadcast/prefix conversion helpers, `virSocketAddrGetRange`, `virSocketAddrPTRDomain`.
- Dependencies: `getaddrinfo/getnameinfo`, sockaddr families, libvirt error/buffer/string helpers.
- Integration role: foundational networking utility used by XML validation, network backend logic, and service binding code.
- Risks: several legacy constraints (IPv6 range limited to 16-bit span in `GetRange`); `SubnetToPrefix` uses popcount and does not enforce contiguous-mask validity; behavior differs for UNIX sockets and platform support.
- Study notes: high-value tests are family mismatch paths, prefix edge values, and wildcard/localhost detection correctness.

### FILE: `sources/virtualization-containers/libvirt/src/util/virsocketaddr.h`
- Purpose: type/macros/API declarations for socket address utilities.
- Important symbols/config: `virSocketAddr` union wrapper, family macros, ARPA constants, range structs.
- Dependencies: `virsocket.h` for socket platform types.
- Integration role: central address abstraction used across util/network modules.
- Risks: callers must maintain `len` and `ss_family` coherence; many functions assume AF_INET/AF_INET6 only.
- Study notes: ensure new callsites use `VIR_SOCKET_ADDR_VALID`/family checks before operations.

### FILE: `sources/virtualization-containers/libvirt/src/util/virstoragefile.c`
- Purpose: storage helper utilities for device identity keys and backing-store string parsing.
- Important symbols/config: optional udev-backed SCSI/NPIV key extraction via `/lib/udev/scsi_id`; parsing `target[index]` with default chain index `0`.
- Dependencies: build flag `WITH_UDEV`, `virCommand`, string parsing utilities.
- Integration role: provides stable identifiers for storage devices and parsing of backing-chain selectors.
- Risks: hardcoded helper path and output parsing are environment-sensitive; non-udev builds degrade features (`ENOSYS`/`-1`).
- Study notes: review caller handling of return codes `-1` vs `-2` (unsupported vs command execution failure).

### FILE: `sources/virtualization-containers/libvirt/src/util/virstoragefile.h`
- Purpose: declarations for storage-file helper functions.
- Important symbols/config: `virStorageFileParseBackingStoreStr`, SCSI/NPIV key APIs.
- Dependencies: `internal.h`.
- Integration role: exposes small storage utility surface to pool/backing-chain code.
- Risks: key retrieval APIs return nullable keys even on success; callers must distinguish “no key” from hard error.
- Study notes: validate all callers propagate `ignoreError` semantics appropriately for optional SCSI key lookup.

