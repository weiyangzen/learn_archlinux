# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_saveimage_format.h

Source group: `group-029634-5079f0168771`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_namespace.c`
- **Purpose:** Implements QEMU mount-namespace device setup/teardown for a VM, including building `/dev` view and hotplug-time node management.
- **Important symbols/configuration:**  
  `qemuDomainBuildNamespace`, `qemuDomainUnshareNamespace`, `qemuDomainNamespaceEnabled/Enable/Destroy/Available`; enum `QEMU_DOMAIN_NS_MOUNT`; `qemuNamespaceMknodPaths` pipeline; `QEMU_DEVPREFIX`, `QEMU_PROC_MOUNTS`, default/device ACL handling.
- **Dependencies:** QEMU domain objects, cgroup ACL defaults, security labeling (`qemuSecurity*`), hostdev/disk/memory definitions, Linux mount/mknod/stat syscalls, ACL/SELinux helpers.
- **Integration role:** Called during domain startup and device hotplug paths to mirror required host device/file endpoints into guest private mount namespace.
- **Risks:**  
  Nested mount pruning logic is subtle; symlink resolution loop guard relies on `_SC_SYMLOOP_MAX`; teardown intentionally incomplete for disk backing chains; Linux-specific behavior and compile-time feature gates (`WITH_LIBACL`, `WITH_SELINUX`).
- **Study notes:** Track flow: collect paths by device class -> preserve existing `/dev` submounts -> bind/mknod in VM mount NS -> cleanup/unlink on detach.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_namespace.h`
- **Purpose:** Public interface for namespace lifecycle and per-device setup/teardown helpers.
- **Important symbols/configuration:** `qemuDomainNamespace` enum, `qemuDomainUnshareNamespace`, `qemuDomainBuildNamespace`, `qemuDomainNamespaceSetup*` and `Teardown*`.
- **Dependencies:** `qemu_conf.h` types (`virDomainObj`, `virStorageSource`, hostdev/input/rng structs).
- **Integration role:** Consumed by process/device management code for startup and hotplug.
- **Risks:** API assumes caller checks namespace enablement semantics consistently.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_nbdkit.c`
- **Purpose:** Manages optional per-storage-source `nbdkit` helper lifecycle, capability probing/caching, command construction, monitoring, and restart/reconnect.
- **Important symbols/configuration:**  
  `qemuNbdkitCaps` GObject and cache handlers; caps flags (`plugin-curl`, `plugin-ssh`, `filter-readahead`); `qemuNbdkitInitStorageSource`; `qemuNbdkitProcessStart/Stop/Restart`; command builders for curl/ssh plugins; pidfd monitoring callback.
- **Dependencies:** `virCommand`, `virFileCache`, XML/XPath parsing, `virSecret` APIs, qemu block URI helpers, security labeling, optional `libnbd` connectivity check, Linux `pidfd_open`.
- **Integration role:** Bridges unsupported/complex network sources to QEMU via local NBD Unix socket; integrates with source backing chains and domain event thread.
- **Risks:**  
  Capability cache staleness logic depends on binary/module mtimes and libvirt self-ctime; secret/cookie pipe passing must avoid leakage; process may appear started before backend usability (mitigated by libnbd probe).
- **Study notes:** Follow control path: detect caps -> attach process object to storage source -> start helper pre-launch -> monitor exit -> restart on reconnect path if stale pid.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_nbdkit.h`
- **Purpose:** Declares nbdkit caps/process data model and lifecycle APIs.
- **Important symbols/configuration:** `qemuNbdkitCapsFlags`, `qemuNbdkitProcess` struct (pid/socket/pidfile/user/group/eventwatch), start/stop/manage functions.
- **Dependencies:** storage/cgroup/file-cache enums and types.
- **Integration role:** Used by qemu process/storage setup code.
- **Risks:** Exposed struct fields require disciplined ownership rules (source owns process attachment).

## `sources/virtualization-containers/libvirt/src/qemu/qemu_nbdkitpriv.h`
- **Purpose:** Test/private exposure for command-building function.
- **Important symbols/configuration:** include guard macro `LIBVIRT_QEMU_NBDKITPRIV_H_ALLOW`; `qemuNbdkitProcessBuildCommand`.
- **Dependencies:** `qemu_nbdkit.h`.
- **Integration role:** Enables focused unit tests of CLI synthesis.
- **Risks:** Misuse outside allowed units blocked at compile time.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_passt.c`
- **Purpose:** Supports `passt` network helper process management and command generation for user/vhostuser networking.
- **Important symbols/configuration:** `QEMU_PASST_RECONNECT_TIMEOUT=5`; socket/pidfile path builders; `qemuPasstBuildCommand`; `qemuPasstPrepareVhostUser`; `qemuPasstAddNetProps`; `qemuPasstStart/Stop`.
- **Dependencies:** qemu caps, virCommand, cgroup/pid helpers, security runner, net def structures (IPs/routes/port forwards).
- **Integration role:** External network backend launched alongside VM; contributes netdev JSON props and vhost-user fixed settings.
- **Risks:** CLI option correctness relies on prior XML validation assumptions; cleanup must remove socket/repair socket/pidfile reliably.
- **Study notes:** Compare with RDP/nbdkit helpers: similar launch/log/security pattern, different argument surface.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_passt.h`
- **Purpose:** Declares passt helper API for command build/start/stop/cgroup/setup.
- **Important symbols/configuration:** `qemuPasstAddNetProps`, `qemuPasstPrepareVhostUser`, `qemuPasstCreateSocketPath`.
- **Dependencies:** qemu config/domain/net/cgroup types.
- **Integration role:** Called by net backend setup and QEMU CLI generation.
- **Risks:** Interface assumes caller provides validated `virDomainNetDef`.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_postparse.c`
- **Purpose:** Main domain/device post-parse normalization and defaulting engine for QEMU XML definitions.
- **Important symbols/configuration:**  
  `qemuDomainDeviceDefPostParse`, `qemuDomainDefPostParse`; numerous per-device post-parse helpers; parse flags (`VIR_DOMAIN_DEF_PARSE_STATUS`, `...ABI_UPDATE`, `...INACTIVE`) drive compatibility behavior.
- **Dependencies:** qemu capabilities cache, domain config models, firmware selector, security verify, architecture/machine helpers.
- **Integration role:** Central transformation step between raw XML parse and runtime definition; ensures ABI-safe defaults and backward compatibility restoration.
- **Risks:**  
  Very high branching complexity across arch/machine/caps; subtle ABI compatibility behavior for old status XML (restoring aliases/TLS/backend names); defaults differ by parse context and can impact migration.
- **Study notes:** Read in layers: (1) per-device defaults, (2) domain-level machine/firmware/default-device injection, (3) CPU/NUMA/IOMMU/vCPU consistency passes.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_postparse.h`
- **Purpose:** Exposes post-parse entry points and data-allocation hooks.
- **Important symbols/configuration:** `qemuDomainDefPostParseBasic`, `qemuDomainDefPostParse`, `qemuDomainPostParseDataAlloc/Free`.
- **Dependencies:** `qemu_capabilities.h`, domain config types.
- **Integration role:** Registered into domain parsing pipeline.
- **Risks:** Call ordering matters (`Basic` before capability-dependent passes).

## `sources/virtualization-containers/libvirt/src/qemu/qemu_process.h`
- **Purpose:** Large public/process-internal header for QEMU VM lifecycle, job control, launch/stop/reconnect, helper integrations.
- **Important symbols/configuration:**  
  Start/stop flags enums, `qemuProcessStart*`, `qemuProcessStop*`, host preparation helpers, QMP bootstrap struct/API, nbdkit exit handler hook.
- **Dependencies:** qemu domain/conf/saveimage, monitor/event thread, migration params, networking and security adjacent modules.
- **Integration role:** Core orchestration surface used across driver operations.
- **Risks:** High coupling; wrong async job/flag usage can break state transitions.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_processpriv.h`
- **Purpose:** Private/test-only declarations for selected `qemu_process.c` internals.
- **Important symbols/configuration:** compile-time allow macro; helpers for device deletion handling, monitor init, passed IOMMU FD retrieval.
- **Dependencies:** domain config, monitor interfaces.
- **Integration role:** Unit-test seam for internal process logic.
- **Risks:** Should remain constrained to tests/core implementation to avoid API leakage.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_qapi.c`
- **Purpose:** Provides query/traversal utilities over QEMU QAPI schema JSON.
- **Important symbols/configuration:**  
  `virQEMUQAPISchemaPathGet/Exists/Convert`; traversal context with recursion depth guard; query mini-language modifiers (`*`, `+`, `^`, `!`, `$`).
- **Dependencies:** JSON/hash infra, error reporting/logging.
- **Integration role:** Capability/introspection logic can ask “does schema expose X path/feature/type/enum value”.
- **Risks:** Malformed schema/query handling is nuanced (`-2` invalid schema, `-3` malformed terminal chaining); recursion guard protects loops but may reject pathological depth.
- **Study notes:** Understand query grammar first; then map each meta-type handler (`object`, `array`, `enum`, `alternate`, etc.).

## `sources/virtualization-containers/libvirt/src/qemu/qemu_qapi.h`
- **Purpose:** Declares schema query/convert APIs.
- **Important symbols/configuration:** `virQEMUQAPISchemaPathGet`, `virQEMUQAPISchemaPathExists`, `virQEMUQAPISchemaConvert`.
- **Dependencies:** hash + JSON types.
- **Integration role:** Shared helper API for QAPI consumers.
- **Risks:** Caller must provide converted schema hash with expected ownership semantics.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_rdp.c`
- **Purpose:** Manages `qemu-rdp` helper detection, capability discovery, process lifecycle, and DBus control hooks.
- **Important symbols/configuration:**  
  `qemuRdpFeature` enum mapping; helper capability probe (`--print-capabilities` JSON); process start with TLS cert/key checks; DBus name watch and `Leaving` signal subscription; `SetCredentials` RPC.
- **Dependencies:** GIO/DBus, virCommand/pid/log/security helpers, qemu dbus address provider.
- **Integration role:** External graphics path for RDP-backed display service tied to VM lifecycle and cgroup placement.
- **Risks:** Missing TLS artifacts hard-fail startup; DBus name vanish after appearance is treated as error; partial cleanup could leave stale artifacts if helper crashes unexpectedly.
- **Study notes:** Lifecycle pattern mirrors other helpers but adds runtime DBus interactions and feature bitmap from helper-reported JSON.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_rdp.h`
- **Purpose:** Declares RDP helper feature model and lifecycle API.
- **Important symbols/configuration:** `qemuRdp` struct (pid, feature bitmap, DBus watch/subscription IDs), start/stop/setup/credentials functions.
- **Dependencies:** qemu config, bitmap/enum/cgroup types.
- **Integration role:** Used by graphics backend management.
- **Risks:** Internal fields imply stateful sequencing (`name_watch`, `leaving_id`).

## `sources/virtualization-containers/libvirt/src/qemu/qemu_saveimage.c`
- **Purpose:** Implements save/restore image metadata handling, compression/decompression plumbing, state-file creation, and restore launch flow.
- **Important symbols/configuration:**  
  Save magic/version/header handling (`QEMU_SAVE_MAGIC`, `QEMU_SAVE_PARTIAL`, version 2); `virQEMUSaveDataNew/Write`; compression command selection; `qemuSaveImageCreate`; metadata open/parse; `qemuSaveImageStartVM`; ABI-compatible XML replacement logic.
- **Dependencies:** migration source-to-file, process start-with-memory-state, security labeling, file-wrapper bypass-cache support, domain XML parsing and ABI checks.
- **Integration role:** Core persistence layer for managed save/restore and snapshots with embedded XML+cookie metadata.
- **Risks:**  
  On-disk header is ABI-sensitive; compression helper failures require careful cleanup; sparse format incompatible with helper-based open paths; restore path mixes ACL validation and parse flags.
- **Study notes:** Separate concerns: header I/O, compression subprocess control, migration invocation, post-restore VM state transition/events.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_saveimage.h`
- **Purpose:** Public declarations for saveimage format constants, header/data structs, and save/restore APIs.
- **Important symbols/configuration:** `virQEMUSaveHeader`, `virQEMUSaveData`, magic strings/version constants, compression/decompression helpers.
- **Dependencies:** qemu domain/save format and migration-related types.
- **Integration role:** Shared contract between save/restore workflow components.
- **Risks:** Struct/layout is part of persistent format; changes must preserve compatibility.

## `sources/virtualization-containers/libvirt/src/qemu/qemu_saveimage_format.h`
- **Purpose:** Defines persistent enum values for save-image compression format.
- **Important symbols/configuration:** `virQEMUSaveFormat` (`RAW`, `GZIP`, `BZIP2`, `XZ`, `LZOP`, `ZSTD`, `SPARSE`), explicit note that values are on-disk ABI.
- **Dependencies:** Included where format must be referenced without heavier headers.
- **Integration role:** Canonical format ID mapping used by save header serialization and compressor selection.
- **Risks:** Reordering/reusing numeric values would break existing save images.

