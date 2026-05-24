# Research: sources/virtualization-containers/qemu/backends/confidential-guest-support.c

Source group: `group-036072-e1f18b7a93e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/backends/Kconfig`
- **Purpose:** Backend-local Kconfig hooks and feature toggles.
- **Important symbols/config:** `IOMMUFD` (bool, depends on `VFIO`), `SPDM_SOCKET` (bool, default `y`), plus `source tpm/Kconfig`.
- **Dependencies:** Tied to VFIO availability and TPM sub-config.
- **Integration role:** Controls whether `iommufd.c`/SPDM-related backend code can be built and selected.
- **Risks/study notes:** Minimal logic here; main risk is config mismatch (feature compiled out unexpectedly).

## FILE: `sources/virtualization-containers/qemu/backends/confidential-guest-support.c`
- **Purpose:** Defines abstract `ConfidentialGuestSupport` base type and default (unsupported) behavior.
- **Important symbols/config:** `OBJECT_DEFINE_ABSTRACT_TYPE`, class hooks `check_support`, `set_guest_state`, `set_guest_policy`, `get_mem_map_entry`.
- **Dependencies:** QOM object model, `qapi/error`.
- **Integration role:** Platform-specific confidential guest implementations override these methods; IGVM path calls these hooks.
- **Risks/study notes:** Defaults always fail/false, so missing subclass wiring will silently disable confidential features except via runtime errors.

## FILE: `sources/virtualization-containers/qemu/backends/cryptodev-builtin.c`
- **Purpose:** In-process crypto backend using QEMU crypto APIs (sym + RSA akcipher).
- **Important symbols/config:** `TYPE_CRYPTODEV_BACKEND_BUILTIN`, `MAX_NUM_SESSIONS=256`, request/key limits, session table, `create_session`/`do_op`/`cleanup`.
- **Dependencies:** `crypto/cipher.h`, `crypto/akcipher.h`, virtio-crypto enums, cryptodev core interface.
- **Integration role:** One cryptodev backend implementation; advertises capabilities and executes crypto ops per virtio requests.
- **Risks/study notes:**  
  - Single queue only; rejects multi-queue configs.  
  - No algorithm chaining support; hash/mac session create unsupported despite capability bits including hash/mac.  
  - Session indexing is fixed array; correctness depends on strict lifecycle.  
  - Error handling maps many failures to generic `VIRTIO_CRYPTO_ERR`.

## FILE: `sources/virtualization-containers/qemu/backends/cryptodev-hmp-cmds.c`
- **Purpose:** HMP `info cryptodev` formatter around QMP query results.
- **Important symbols/config:** `hmp_info_cryptodev`, prints service list and queue/type per backend.
- **Dependencies:** monitor/HMP APIs, `qmp_query_cryptodev`, QAPI list types.
- **Integration role:** Operator/debug visibility into configured cryptodev backends.
- **Risks/study notes:** `qapi_free_QCryptodevInfoList(il)` is called after loop when `il` is NULL, so the original list head is lost and likely leaked.

## FILE: `sources/virtualization-containers/qemu/backends/cryptodev-lkcf.c`
- **Purpose:** Linux kernel crypto framework backend (focused on asymmetric crypto).
- **Important symbols/config:** `TYPE_CRYPTODEV_BACKEND_LKCF`, `MAX_SESSIONS=256`, `NR_WORKER_THREAD=64`, request/response queues, eventfd callback bridge.
- **Dependencies:** keyutils (`add_key`, `keyctl_pkey_*`), threads/locks/condvars, QEMU akcipher fallback.
- **Integration role:** Offloads private-key ops to kernel keyctl when possible; otherwise falls back to QEMU crypto in worker threads.
- **Risks/study notes:**  
  - Thread-heavy design (64 workers) may be expensive.  
  - Async pipeline relies on correct eventfd + queue locking.  
  - Only asymmetric ops supported; single queue only.  
  - Key material lifecycle is sensitive; keyring cleanup is explicit but failure paths need careful audit.

## FILE: `sources/virtualization-containers/qemu/backends/cryptodev-vhost-user.c`
- **Purpose:** Cryptodev backend that proxies session operations to a vhost-user crypto server.
- **Important symbols/config:** `TYPE_CRYPTODEV_BACKEND_VHOST_USER`, `chardev` property, per-queue `vhost_crypto[]`, char events start/stop backend.
- **Dependencies:** vhost-user transport, chardev frontend, cryptodev-vhost helper layer.
- **Integration role:** Userspace offload path; backend readiness follows chardev open/close.
- **Risks/study notes:**  
  - Multi-queue limited by remote `max_queues`.  
  - On `CHR_EVENT_OPENED` start failure calls `exit(1)` (hard process termination).  
  - `do_op` is NULL here; data path is handled through vhost, not local `do_op`.

## FILE: `sources/virtualization-containers/qemu/backends/cryptodev-vhost.c`
- **Purpose:** Shared vhost crypto helper functions (init/start/stop/queue control).
- **Important symbols/config:** `cryptodev_vhost_init`, `cryptodev_vhost_start`, `cryptodev_vhost_stop`, queue masking/pending wrappers.
- **Dependencies:** virtio bus notifier APIs, `vhost_dev_*`, optional `CONFIG_VHOST_CRYPTO`, `CONFIG_VHOST_USER`.
- **Integration role:** Bridge between virtio-crypto device and specific backend type (currently vhost-user case).
- **Risks/study notes:**  
  - Behavior differs strongly under `#ifdef CONFIG_VHOST_CRYPTO` vs stubbed no-op branch.  
  - Assumes queue/client mappings are valid; failure unwinding paths are important.

## FILE: `sources/virtualization-containers/qemu/backends/cryptodev.c`
- **Purpose:** Core cryptodev backend framework: lifecycle, dispatch, throttling, stats, QMP query.
- **Important symbols/config:** `TYPE_CRYPTODEV_BACKEND`, queue/throttle properties, `cryptodev_backend_crypto_operation`, stats callbacks/schema.
- **Dependencies:** QOM, QAPI stats, throttle subsystem, virtio-crypto op codes.
- **Integration role:** Base class every cryptodev backend plugs into; central control plane for session/operation callbacks.
- **Risks/study notes:**  
  - Throttle queue (`opinfos`) ordering and callback behavior affect latency.  
  - Stats accounting only supports selected op codes; unsupported combos return errors.  
  - Cleanup must destroy timers and backend resources in correct order.

## FILE: `sources/virtualization-containers/qemu/backends/dbus-vmstate.c`
- **Purpose:** VM migration helper that serializes/restores external helper state via D-Bus `org.qemu.VMState1`.
- **Important symbols/config:** `TYPE_DBUS_VMSTATE`, properties `addr`/`id-list`, VMState pre_save/post_load hooks, `DBUS_VMSTATE_SIZE_LIMIT` (1 MiB per helper payload).
- **Dependencies:** GIO/GDBus APIs, QEMU vmstate registration interface.
- **Integration role:** Extends migration stream with helper-owned state blobs keyed by helper `Id`.
- **Risks/study notes:**  
  - Enforces one instance only.  
  - Strict ID validation and duplicate/missing checks.  
  - Large or malformed payloads are rejected; error paths abort migration state handling.

## FILE: `sources/virtualization-containers/qemu/backends/dbus-vmstate1.xml`
- **Purpose:** D-Bus contract for VMState helpers.
- **Important symbols/config:** Interface `org.qemu.VMState1`, property `Id`, methods `Load(ay)` and `Save()->(ay)`, path `/org/qemu/VMState1`.
- **Dependencies:** Consumed by helper services and `dbus-vmstate.c`.
- **Integration role:** Defines stable interoperability boundary for external migration helpers.
- **Risks/study notes:** `Id` uniqueness and size constraints are operationally critical.

## FILE: `sources/virtualization-containers/qemu/backends/host_iommu_device.c`
- **Purpose:** Abstract base type for host IOMMU devices.
- **Important symbols/config:** `HostIOMMUDevice` abstract QOM type; finalize frees `name`.
- **Dependencies:** `system/host_iommu_device.h`.
- **Integration role:** Parent class for concrete host-IOMMU integrations (e.g., iommufd-based subclasses).
- **Risks/study notes:** Minimal logic here; subclass contract lives elsewhere.

## FILE: `sources/virtualization-containers/qemu/backends/hostmem-epc.c`
- **Purpose:** SGX EPC host memory backend using `/dev/sgx_vepc`.
- **Important symbols/config:** `TYPE_MEMORY_BACKEND_EPC`, forces `share=true`, `merge=false`, `dump=false`, sets `RAM_PROTECTED`.
- **Dependencies:** SGX device node, host memory backend framework.
- **Integration role:** Supplies EPC memory regions for SGX-capable guests.
- **Risks/study notes:** Type only registered if `/dev/sgx_vepc` is openable; runtime portability depends on host SGX support.

## FILE: `sources/virtualization-containers/qemu/backends/hostmem-file.c`
- **Purpose:** File-backed host memory backend (hugetlbfs/regular files/pmem modes).
- **Important symbols/config:** `mem-path`, `align`, `offset`, `discard-data`, `readonly`, `rom`, optional `pmem`.
- **Dependencies:** POSIX file mapping path, hostmem core, madvise.
- **Integration role:** Flexible backend for explicit file-backed guest RAM configurations.
- **Risks/study notes:**  
  - Complex `rom`/`readonly`/`share` compatibility matrix enforced at allocation.  
  - Property mutability blocked after MR init.  
  - `discard-data` triggers `MADV_REMOVE` on unparent, which is destructive by design.

## FILE: `sources/virtualization-containers/qemu/backends/hostmem-memfd.c`
- **Purpose:** `memfd`-backed host memory backend with optional hugepage + sealing.
- **Important symbols/config:** `hugetlb`, `hugetlbsize`, `seal` (default on), CPR fd reuse (`cpr_find_fd/cpr_save_fd`).
- **Dependencies:** Linux memfd support checks (`MFD_ALLOW_SEALING`, optional `MFD_HUGETLB`).
- **Integration role:** Common Linux backend for shared, sealable, migration-aware anonymous file memory.
- **Risks/study notes:** Requires kernel memfd features; property changes disallowed after MR creation.

## FILE: `sources/virtualization-containers/qemu/backends/hostmem-ram.c`
- **Purpose:** Plain anonymous RAM backend (`memory-backend-ram`).
- **Important symbols/config:** `ram_backend_memory_alloc`, RAM flags from `share/reserve/guest_memfd`.
- **Dependencies:** hostmem core.
- **Integration role:** Default in-memory backend path without external file descriptors.
- **Risks/study notes:** Simple allocator; relies on hostmem base for policy/prealloc/NUMA behavior.

## FILE: `sources/virtualization-containers/qemu/backends/hostmem-shm.c`
- **Purpose:** POSIX shared-memory-object backend (`memory-backend-shm`).
- **Important symbols/config:** enforces `share=on`; uses `qemu_shm_alloc`; CPR fd persistence.
- **Dependencies:** hostmem core, CPR migration helpers.
- **Integration role:** Shared-memory-backed RAM object with explicit shm semantics.
- **Risks/study notes:** Rejects `share=off`; type assumes Linux/host support for shm allocation path.

## FILE: `sources/virtualization-containers/qemu/backends/hostmem.c`
- **Purpose:** Abstract host memory backend framework and common property/policy handling.
- **Important symbols/config:** `TYPE_MEMORY_BACKEND`, properties (`size`, `share`, `reserve`, `merge`, `dump`, `prealloc`, NUMA `host-nodes`/`policy`, compatibility `x-use-canonical-path-for-ramblock-id`).
- **Dependencies:** memory region APIs, NUMA (`mbind`), madvise, preallocation, machine defaults.
- **Integration role:** Central orchestration before/after concrete backend `alloc` methods; validates and applies tuning/policy.
- **Risks/study notes:**  
  - Many runtime constraints (`prealloc` vs `reserve`, NUMA policy/node consistency).  
  - NUMA behavior differs by build flags and host kernel capabilities.  
  - Ordering matters: allocation, policy bind, then preallocation.

## FILE: `sources/virtualization-containers/qemu/backends/igvm-cfg.c`
- **Purpose:** User-creatable IGVM config object tied into reset lifecycle.
- **Important symbols/config:** property `file`, reset phases (`enter/hold/exit`), `uc->complete` loads file handle.
- **Dependencies:** IGVM core (`qigvm_file_init`, `qigvm_process_file`), resettable interface, machine object.
- **Integration role:** Triggers IGVM processing during reset hold phase.
- **Risks/study notes:** If file load succeeds but processing fails during reset hold, it uses `error_fatal` path.

## FILE: `sources/virtualization-containers/qemu/backends/igvm.c`
- **Purpose:** IGVM file parser/dispatcher applying directives to guest memory/CPU/confidential-guest hooks.
- **Important symbols/config:** handler table (`IGVM_VHT_*` types), compatibility mask selection, parameter areas/inserts, memory map synthesis, VP context, SEV SNP ID/policy handling.
- **Dependencies:** external IGVM library (`igvm_*`), machine memory APIs, optional confidential guest support class, target-specific helpers.
- **Integration role:** Converts IGVM metadata+payloads into concrete guest state at boot/reset.
- **Risks/study notes:**  
  - Complex control flow and many format-dependent failure points.  
  - Security-sensitive data paths (SEV ID/auth blocks, measured page typing).  
  - Compatibility mask selection chooses “strongest” supported platform; mismatch aborts processing.

## FILE: `sources/virtualization-containers/qemu/backends/iommufd.c`
- **Purpose:** IOMMUFD backend object and helper API for DMA mapping, hwpt/viommu/vdev/eventq operations.
- **Important symbols/config:** `TYPE_IOMMUFD_BACKEND`, optional `fd` property injection, connect/disconnect refcounting, many ioctl wrappers.
- **Dependencies:** `/dev/iommu`, Linux `iommufd.h` ioctls, VFIO CPR registration, host IOMMU abstraction.
- **Integration role:** Backend plumbing for modern VFIO/IOMMUFD integration and nested IOMMU features.
- **Risks/study notes:**  
  - Heavy ioctl surface; kernel API/version behavior is critical.  
  - CPR incoming paths skip some map/unmap operations intentionally.  
  - Ownership and `users` refcount govern fd lifetime; misuse can leak or close too early.

## FILE: `sources/virtualization-containers/qemu/backends/meson.build`
- **Purpose:** Build wiring for backend sources and conditional feature inclusion.
- **Important symbols/config:** OS-gated files (`hostmem-file/shm/memfd`), feature gates (`CONFIG_IOMMUFD`, `CONFIG_VIRTIO_CRYPTO`, `CONFIG_SPDM_SOCKET`, `gio`, `igvm`, `keyutils`).
- **Dependencies:** Meson options, discovered libs (`keyutils`, `igvm`, `gio`), config defines.
- **Integration role:** Determines which backend subsystems exist in a given binary.
- **Risks/study notes:** Build-time feature matrix is broad; behavior differences across platforms/builds are expected.

## FILE: `sources/virtualization-containers/qemu/backends/rng-builtin.c`
- **Purpose:** Built-in RNG backend using QEMU guest random provider.
- **Important symbols/config:** `TYPE_RNG_BUILTIN`, BH-driven request processing loop.
- **Dependencies:** RNG core queue, bottom halves, replay scheduling.
- **Integration role:** Simple entropy provider without external chardev/file source.
- **Risks/study notes:** Synchronous fill inside BH loop; good for simplicity, but throughput/latency tied to BH execution cadence.

## FILE: `sources/virtualization-containers/qemu/backends/rng-egd.c`
- **Purpose:** RNG backend over EGD protocol via chardev.
- **Important symbols/config:** `TYPE_RNG_EGD`, `chardev` property, request framing (`0x02,len`), read handlers.
- **Dependencies:** chardev frontend APIs, RNG request queue.
- **Integration role:** External entropy daemon integration path.
- **Risks/study notes:** Request send path blocks (`qemu_chr_fe_write_all`) and code explicitly notes this as a limitation.

## FILE: `sources/virtualization-containers/qemu/backends/rng-random.c`
- **Purpose:** RNG backend reading from host random device/file.
- **Important symbols/config:** `TYPE_RNG_RANDOM`, `filename` property (default `/dev/urandom`), nonblocking fd + fd handler.
- **Dependencies:** host file descriptor I/O, main loop fd callbacks.
- **Integration role:** Direct host entropy file source for RNG requests.
- **Risks/study notes:** Handles `EAGAIN` by deferring; assumptions about read behavior and assert on unexpected `-1` need careful host compatibility.

## FILE: `sources/virtualization-containers/qemu/backends/rng.c`
- **Purpose:** Abstract RNG backend base class and request queue management.
- **Important symbols/config:** `TYPE_RNG_BACKEND`, `rng_backend_request_entropy`, `opened` property, UserCreatable completion hook.
- **Dependencies:** QOM/UserCreatable, backend-specific `request_entropy/opened` class methods.
- **Integration role:** Common lifecycle and queue primitives used by all RNG backend variants.
- **Risks/study notes:** Requests are enqueued after calling backend `request_entropy`; backend implementations must tolerate this ordering.

## FILE: `sources/virtualization-containers/qemu/backends/spdm-socket.c`
- **Purpose:** SPDM-EMU-compatible socket transport helpers (connect/send/receive/close) plus QOM enum property info.
- **Important symbols/config:** command validation, 32-bit network-order framing, `SpdmTransport_lookup`, `qdev_prop_spdm_trans`.
- **Dependencies:** TCP sockets, SPDM command constants, qdev property system.
- **Integration role:** Utility layer for SPDM-capable device code to exchange framed SPDM payloads.
- **Risks/study notes:** Strict framing assumptions; invalid command or length returns zero/false without richer diagnostics.

## FILE: `sources/virtualization-containers/qemu/backends/trace-events`
- **Purpose:** Tracepoint declarations for dbus-vmstate, iommufd, and IGVM backend flows.
- **Important symbols/config:** events for connect/disconnect/map/unmap, policy/reset/migration phases.
- **Dependencies:** QEMU trace backend generation pipeline.
- **Integration role:** Enables low-overhead observability for backend runtime behavior and troubleshooting.
- **Risks/study notes:** Trace coverage is selective; absence of tracepoint in a path does not imply inactivity.

## FILE: `sources/virtualization-containers/qemu/backends/trace.h`
- **Purpose:** Local include shim to generated trace backend headers.
- **Important symbols/config:** `#include "trace/trace-backends.h"`.
- **Dependencies:** Trace codegen.
- **Integration role:** Standard include used by backend files with trace calls.
- **Risks/study notes:** None beyond build-system trace generation consistency.

## FILE: `sources/virtualization-containers/qemu/backends/vhost-user.c`
- **Purpose:** Generic `VhostUserBackend` helper object for virtio devices.
- **Important symbols/config:** `vhost_user_backend_dev_init/start/stop`, `chardev` property, `completed`/`started` state.
- **Dependencies:** vhost-user transport, virtio bus notifier APIs, chardev frontend.
- **Integration role:** Reusable backend helper for components needing vhost-user device plumbing.
- **Risks/study notes:**  
  - Startup sequence requires notifier support from bus binding.  
  - Property becomes immutable after setup; wrong chardev naming fails early.  
  - Stop path must clean notifiers consistently to avoid interrupt state issues.

