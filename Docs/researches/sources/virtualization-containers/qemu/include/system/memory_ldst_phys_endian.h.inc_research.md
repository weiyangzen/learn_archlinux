# Research: sources/virtualization-containers/qemu/include/system/memory_ldst_phys_endian.h.inc

Source group: `group-036463-90852351c292`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/system/memory.h`
- **Purpose:** Core system-emulation memory API: models `MemoryRegion`, `AddressSpace`, RAM/ROM/MMIO init, mapping, dirty logging, IOMMU, listeners, and transactions.
- **Important symbols/config:** `MemoryRegionOps`, `MemoryRegion`, `AddressSpace`, `FlatView`, `MemoryListener`, `IOMMUMemoryRegionClass`, RAM flags (`RAM_SHARED`, `RAM_GUEST_MEMFD`, etc.), global dirty flags (`GLOBAL_DIRTY_*`), helper inlines for direct access and IOMMU checks.
- **Dependencies:** QOM/object model, RCU primitives, memory attributes (`MemTxAttrs`), memop helpers, notifier/eventfd infrastructure, `ram_addr_t`/`RAMBlock`.
- **Integration role:** This is the contract almost all devices/accelerators/migration code rely on to expose guest physical memory and react to topology/logging changes.
- **Risks:** Strong BQL/RCU lifetime assumptions; subtle behavior differences between RAM, ROMD, MMIO, RAM device; migration/discard/resize interactions can cancel migration or break consistency if misused.
- **Study notes:** Read in layers: region creation APIs, region graph updates, dispatch path (`address_space_*`), then dirty logging and IOMMU notifier flows.

### `sources/virtualization-containers/qemu/include/system/memory_cached.h`
- **Purpose:** Cached RAM access wrapper (`MemoryRegionCache`) for repeated accesses to one translated RAM span.
- **Important symbols/config:** `MemoryRegionCache`, `address_space_cache_init/destroy/invalidate`, fast-path inline `{ld,st}{b,w,l,q}` cached ops, slow-path fallbacks.
- **Dependencies:** `system/memory.h`, generated ldst templates, fuzz hook `fuzz_dma_read_cb`.
- **Integration role:** Used by DMA-style paths that need many accesses with minimal repeated translation overhead.
- **Risks:** Cache is RAM-only; bounds assertions are strict; stale cache misuse after topology changes can corrupt behavior.
- **Study notes:** Trace lifecycle: `init` -> repeated cached IO -> `invalidate` (writes) -> `destroy`.

### `sources/virtualization-containers/qemu/include/system/memory_ldst.h.inc`
- **Purpose:** Macro template declaring `address_space_ld/st*` function families.
- **Important symbols/config:** `SUFFIX`, `ARG1`, `ARG1_DECL`, include of endian sub-template.
- **Dependencies:** Requires includer to predefine macro context.
- **Integration role:** Reused by multiple headers (`memory.h`, cached variants) to keep API families consistent.
- **Risks:** Mis-set macros before include can generate wrong prototypes/names.
- **Study notes:** Understand as preprocessor metaprogramming, not standalone API text.

### `sources/virtualization-containers/qemu/include/system/memory_ldst_cached.h.inc`
- **Purpose:** Inline cached load/store template expansions for 16/32/64-bit LE/BE/native variants.
- **Important symbols/config:** `ADDRESS_SPACE_LD_CACHED*`, `ADDRESS_SPACE_ST_CACHED*`, `LD_P`/`ST_P`, fast `cache->ptr` path.
- **Dependencies:** `MemoryRegionCache`, endian/load-store primitives, fuzz callback for reads.
- **Integration role:** Performance-critical typed accessors used by cached DMA/memory paths.
- **Risks:** Assumes valid cache length/addressing; wrong endian variant usage yields silent data bugs.
- **Study notes:** Compare with non-cached template to see where translation and access checks are skipped.

### `sources/virtualization-containers/qemu/include/system/memory_ldst_endian.h.inc`
- **Purpose:** Declares endian-specific `address_space_ld/st{w,l,q}` APIs for one macro-selected endianness/suffix.
- **Important symbols/config:** `ENDIANNESS`, `SUFFIX`, `ADDRESS_SPACE_LD/ST`.
- **Dependencies:** Macro context supplied by includer.
- **Integration role:** Centralizes declaration pattern for native/LE/BE access entry points.
- **Risks:** Template misuse can break ABI naming consistency.
- **Study notes:** Pair with call sites in `memory.h` and `memory_ldst_phys*.inc`.

### `sources/virtualization-containers/qemu/include/system/memory_ldst_phys.h.inc`
- **Purpose:** Inline convenience wrappers `ld/st*_phys` that call `address_space_ld/st*` with unspecified attrs and no result pointer.
- **Important symbols/config:** `ldub_phys`, `stb_phys`, inclusion of endian phys template.
- **Dependencies:** Generic ldst APIs and macros.
- **Integration role:** Legacy/simple physical access helpers.
- **Risks:** Drops explicit transaction-status handling; easy to ignore faults unintentionally.
- **Study notes:** Prefer full APIs when fault reporting or attrs matter.

### `sources/virtualization-containers/qemu/include/system/memory_ldst_phys_endian.h.inc`
- **Purpose:** Endian-specific inline `ld/st{w,l,q}_phys*` helpers.
- **Important symbols/config:** `LD_PHYS`, `ST_PHYS`, `ENDIANNESS`.
- **Dependencies:** Generated address_space endian APIs.
- **Integration role:** Completes phys accessor matrix (native/LE/BE + suffix).
- **Risks:** Same as above: convenience can hide error propagation.
- **Study notes:** Useful map when auditing old target code still using phys helpers.

### `sources/virtualization-containers/qemu/include/system/memory_mapping.h`
- **Purpose:** Data structures/APIs for guest physical-to-virtual mapping snapshots and filtering.
- **Important symbols/config:** `GuestPhysBlock`, `MemoryMapping`, list add/merge, `qemu_get_guest_memory_mapping`, simple mapping path.
- **Dependencies:** `hwaddr`, `vaddr`, `ram_addr`, `MemoryRegion`.
- **Integration role:** Used by introspection/debug/core dump style workflows needing mapping views.
- **Risks:** Snapshot semantics are point-in-time; stale assumptions if memory map changes concurrently.
- **Study notes:** Understand distinction between `GuestPhysBlockList` (phys blocks) and `MemoryMappingList` (virt/phys map).

### `sources/virtualization-containers/qemu/include/system/mshv.h`
- **Purpose:** Public non-target-specific MSHV accelerator declarations.
- **Important symbols/config:** `mshv_enabled()`, `mshv_allowed`, MSI route/irqfd APIs, `MSHV_MAX_MSI_ROUTES`.
- **Dependencies:** Hyper-V protocol headers, accel interfaces, `system/memory.h`.
- **Integration role:** Exposes accelerator feature gates and IRQ plumbing to generic code.
- **Risks:** Heavy compile-time gating (`CONFIG_MSHV*`); code must handle stubs when unavailable.
- **Study notes:** Start with enable macros, then trace irqchip/MSI function implementations.

### `sources/virtualization-containers/qemu/include/system/mshv_int.h`
- **Purpose:** Internal MSHV state and low-level VM/VCPU/memory/MSR interfaces.
- **Important symbols/config:** `MshvState`, per-CPU `AccelCPUState`, `MshvMemoryListener`, register sync APIs, `mshv_set_phys_mem`.
- **Dependencies:** QEMU accel core types, memory listener APIs, Hyper-V message/register types.
- **Integration role:** Backend implementation surface for MSHV runtime.
- **Risks:** Tight coupling to vCPU lifecycle and memory listener correctness; state drift if register sync sequencing is wrong.
- **Study notes:** Follow control flow by subsystem: vCPU run loop, memory mapping callbacks, MSI control.

### `sources/virtualization-containers/qemu/include/system/nitro-accel.h`
- **Purpose:** Minimal public interface for Nitro Enclaves accelerator.
- **Important symbols/config:** `nitro_allowed`, `nitro_enabled()`, `TYPE_NITRO_ACCEL`.
- **Dependencies:** `qemu/accel.h`, QOM instance checker.
- **Integration role:** Feature gate and type ID for accelerator selection.
- **Risks:** Very thin header; behavior lives elsewhere, so callers must not infer capabilities from enable bit alone.
- **Study notes:** Use as discovery point for implementation files defining `NitroAccelState`.

### `sources/virtualization-containers/qemu/include/system/numa.h`
- **Purpose:** NUMA topology, distance, HMAT data structures, and parse/config APIs.
- **Important symbols/config:** `MAX_NODES`, distance constants, `NodeInfo`, `NumaState`, HMAT enums/data arrays.
- **Dependencies:** QAPI machine NUMA types, bitmap/GArray support.
- **Integration role:** Machine initialization and policy logic for NUMA and HMAT exposure.
- **Risks:** Dense constraints (distances, node IDs, initiator semantics); invalid combos can break firmware/guest expectations.
- **Study notes:** Read option parsing functions then inspect `NumaState` lifecycle during machine setup.

### `sources/virtualization-containers/qemu/include/system/nvmm.h`
- **Purpose:** Public enablement gate for NetBSD NVMM accelerator in generic code.
- **Important symbols/config:** `nvmm_allowed`, `nvmm_enabled()`, `CONFIG_NVMM_IS_POSSIBLE`.
- **Dependencies:** Build-time target gating macros.
- **Integration role:** Lets common code query NVMM availability without including backend internals.
- **Risks:** Availability is compile-target dependent; must handle false/stub path.
- **Study notes:** Compare pattern with `tcg.h`, `whpx.h`, `xen.h`.

### `sources/virtualization-containers/qemu/include/system/os-posix.h`
- **Purpose:** POSIX OS abstraction declarations (daemonization, setup, stack alloc, mlock, stdio locks).
- **Important symbols/config:** `os_*` setup APIs, `qemu_alloc_stack/qemu_free_stack`, `qemu_flockfile`.
- **Dependencies:** POSIX socket/mmap headers, optional `sysmacros`.
- **Integration role:** Startup/runtime platform glue used across system emulator.
- **Risks:** Some functions alter global process state (chroot, runas, limits); call order matters.
- **Study notes:** Track where each `os_setup_*` stage is invoked in startup path.

### `sources/virtualization-containers/qemu/include/system/os-wasm.h`
- **Purpose:** Emscripten/WASM-adapted subset of POSIX OS interface.
- **Important symbols/config:** Same core setup APIs, daemonization stubs (`-1`/no-op).
- **Dependencies:** Similar includes, but reduced behavior set.
- **Integration role:** Keeps portable call sites compiling with constrained platform support.
- **Risks:** Stubbed semantics can surprise code assuming daemonization works.
- **Study notes:** Audit call sites for return-value checks when building WASM targets.

### `sources/virtualization-containers/qemu/include/system/os-win32.h`
- **Purpose:** Windows OS abstraction and compatibility wrappers (signals/jmp, sockets, file APIs, memory map helpers).
- **Important symbols/config:** setjmp/longjmp overrides, POSIX shim funcs, widespread `#define` wrappers for socket calls.
- **Dependencies:** Win32/Winsock APIs, optional AF_UNIX header.
- **Integration role:** Critical portability layer so generic code uses Unix-like APIs on Windows.
- **Risks:** Macro-redefined libc/socket symbols can create subtle behavior differences; arch-specific jmp handling is delicate.
- **Study notes:** Focus on wrapper contract (errno translation, fd vs SOCKET) and call sites expecting POSIX semantics.

### `sources/virtualization-containers/qemu/include/system/physmem.h`
- **Purpose:** Target-independent physical memory dirty tracking interfaces.
- **Important symbols/config:** dirty client masks, set/test/clear APIs, snapshot APIs, `ram_block_rebind`.
- **Dependencies:** `ramlist` and `MemoryRegion` dirty bitmap machinery.
- **Integration role:** Migration and display sync paths use this as lower-level dirty bitmap interface.
- **Risks:** Client-bit misuse (`DIRTY_MEMORY_*`) can cross-contaminate tracking domains.
- **Study notes:** Compare with higher-level `memory_region_*dirty*` APIs in `memory.h`.

### `sources/virtualization-containers/qemu/include/system/qtest.h`
- **Purpose:** qtest server/control interface for testing and in-proc command handling.
- **Important symbols/config:** `qtest_enabled()`, `qtest_sendf`, command callback setter, server init hooks.
- **Dependencies:** chardev frontend.
- **Integration role:** Enables external test harness interaction with running QEMU instance.
- **Risks:** Production code should gate behavior with `qtest_enabled()` to avoid test-only paths leaking.
- **Study notes:** Follow command parsing callback registration and send-handler override flow.

### `sources/virtualization-containers/qemu/include/system/ram_addr.h`
- **Purpose:** Defines `ram_addr_t` and dirty-client indices.
- **Important symbols/config:** `ram_addr_t` type differs with Xen backend config; `DIRTY_MEMORY_VGA/CODE/MIGRATION`.
- **Dependencies:** compile-time config macros.
- **Integration role:** Shared foundational type/constants for RAM and dirty logging subsystems.
- **Risks:** Type width differs by config; avoid assumptions about 32/64-bit host pointers.
- **Study notes:** Keep this in mind when auditing address arithmetic and format specifiers.

### `sources/virtualization-containers/qemu/include/system/ramblock.h`
- **Purpose:** RAM block object layout and RAM allocation/resizing/discard interfaces.
- **Important symbols/config:** `RAMBlock`, flags/bitmaps, `RamBlockAttributes`, `qemu_ram_alloc*`, discard helpers.
- **Dependencies:** RCU, ramlist, hostmem, memory-region ownership.
- **Integration role:** Backend storage layer under `MemoryRegion` RAM APIs and migration dirty tracking.
- **Risks:** Many mutable bitmaps and migration-specific fields; synchronization requirements are strict.
- **Study notes:** Map field usage by phase: runtime access, migration source, migration destination.

### `sources/virtualization-containers/qemu/include/system/ramlist.h`
- **Purpose:** Global RAM block registry and scalable dirty bitmap block structure.
- **Important symbols/config:** `RAMList ram_list`, `DirtyMemoryBlocks`, notifier interfaces, ramlist lock helpers.
- **Dependencies:** RCU queues, mutex/thread primitives.
- **Integration role:** Global coordination point for RAM block iteration and dirty bitmap growth.
- **Risks:** Requires lock/RCU discipline; dirty bitmap block boundaries must be handled explicitly.
- **Study notes:** Understand `DIRTY_MEMORY_BLOCK_SIZE` rationale and growth-under-RCU behavior.

### `sources/virtualization-containers/qemu/include/system/replay.h`
- **Purpose:** Record/replay system interface (clocks, checkpoints, async events, device event logging).
- **Important symbols/config:** `ReplayClockKind`, `ReplayCheckpoint`, `REPLAY_CLOCK*` macros, replay mutex APIs.
- **Dependencies:** replay core, QAPI run-state/misc/ui, AIO/audio/net/chardev related hooks.
- **Integration role:** Deterministic execution plumbing across core loop and device event sources.
- **Risks:** Correct event ordering and checkpoint discipline are essential; mixing with non-deterministic side effects is fragile.
- **Study notes:** Trace one event type end-to-end (e.g., BH or char write) in record vs play mode.

### `sources/virtualization-containers/qemu/include/system/reset.h`
- **Purpose:** System reset registration and execution interfaces.
- **Important symbols/config:** `qemu_register_resettable`, legacy `qemu_register_reset*`, `qemu_devices_reset`.
- **Dependencies:** Resettable interface, run-state shutdown cause enums.
- **Integration role:** Orchestrates multi-object reset sequencing (enter/hold/exit phases).
- **Risks:** Register/unregister forbidden during reset callbacks; ordering assumptions can cause latent bugs.
- **Study notes:** Prefer Resettable interface in new code; use legacy callback path only when needed.

### `sources/virtualization-containers/qemu/include/system/rng-random.h`
- **Purpose:** Type declaration for random RNG backend object.
- **Important symbols/config:** `TYPE_RNG_RANDOM`, `RngRandom`.
- **Dependencies:** QOM.
- **Integration role:** Concrete backend type in RNG subsystem.
- **Risks:** Header is declarative only; feature behavior depends on backend implementation.
- **Study notes:** Pair with `rng.h` class interface for request flow.

### `sources/virtualization-containers/qemu/include/system/rng.h`
- **Purpose:** RNG backend base class and entropy request queue API.
- **Important symbols/config:** `RngBackend`, `RngRequest`, class methods `request_entropy/opened`, request/finalize APIs.
- **Dependencies:** QOM, queue primitives.
- **Integration role:** Frontend devices request entropy through this abstract backend.
- **Risks:** Async request lifecycle must finalize requests exactly once to avoid leaks/use-after-free.
- **Study notes:** Follow queue handling and callback ownership contracts.

### `sources/virtualization-containers/qemu/include/system/rtc.h`
- **Purpose:** RTC time query/difference helpers used by RTC device models.
- **Important symbols/config:** `qemu_get_timedate`, `qemu_timedate_diff`.
- **Dependencies:** Runtime RTC mode config (`-rtc`) and system clock handling.
- **Integration role:** Normalizes guest-visible RTC behavior across devices.
- **Risks:** Misinterpreting `offset` direction/sign can skew guest time.
- **Study notes:** Check where machine options set RTC behavior consumed by these helpers.

### `sources/virtualization-containers/qemu/include/system/runstate-action.h`
- **Purpose:** Exposes global runstate policy actions.
- **Important symbols/config:** `reboot_action`, `shutdown_action`, `panic_action`.
- **Dependencies:** run-state QAPI command types.
- **Integration role:** Central policy knobs used by runstate/system-control logic.
- **Risks:** Globals imply process-wide behavior; callers should avoid hidden side effects.
- **Study notes:** Inspect `system/runstate-action.c` for default values and CLI/QMP mutation paths.

### `sources/virtualization-containers/qemu/include/system/runstate.h`
- **Purpose:** VM runstate state machine control and notification APIs.
- **Important symbols/config:** `runstate_*`, VM change handler registration, `vm_start/stop/resume`, reset/shutdown/powerdown request APIs.
- **Dependencies:** run-state QAPI types, notifier infrastructure.
- **Integration role:** Main coordination interface between core loop, devices, and management events.
- **Risks:** Callback priority and phase semantics can create ordering bugs; live-state vs stopped-state distinctions are critical.
- **Study notes:** Track `vm_state_notify()` phases and how force-stop/reset requests propagate.

### `sources/virtualization-containers/qemu/include/system/seccomp.h`
- **Purpose:** Sandbox option flags and parser entrypoint for seccomp mode.
- **Important symbols/config:** `QEMU_SECCOMP_SET_*` bitmasks, `parse_sandbox`.
- **Dependencies:** options parsing and error reporting layers.
- **Integration role:** Startup security hardening configuration.
- **Risks:** Wrong policy set can break runtime features or under-harden process.
- **Study notes:** Cross-reference allowed syscall sets in implementation.

### `sources/virtualization-containers/qemu/include/system/spdm-socket.h`
- **Purpose:** SPDM-over-socket client interface and transport constants.
- **Important symbols/config:** connect/send/receive/close APIs, socket command constants, `SpdmTransportType`, `StorageSpdmTransportHeader`.
- **Dependencies:** networking and QEMU property system (`qdev_prop_spdm_trans`).
- **Integration role:** Bridges QEMU components to external SPDM responder/emulator.
- **Risks:** Buffer length/transport type mismatches can break protocol framing.
- **Study notes:** Validate command flow (`send` + optional `receive`) and transport header encoding per protocol mode.

### `sources/virtualization-containers/qemu/include/system/stats.h`
- **Purpose:** Registration and helper APIs for QMP `query-stats` providers/schemas.
- **Important symbols/config:** callback typedefs, `add_stats_callbacks`, result/schema append helpers, filter helper.
- **Dependencies:** stats QAPI types/lists.
- **Integration role:** Extensible stats provider framework for management queries.
- **Risks:** Provider filtering semantics (empty list means no filter) must be handled correctly.
- **Study notes:** Review one provider implementation to see expected callback output structure.

### `sources/virtualization-containers/qemu/include/system/system.h`
- **Purpose:** Broad system-emulator globals and startup/runtime utility declarations.
- **Important symbols/config:** VM identity globals, boot-device ordering APIs, notifier registration, display/RTC/mlock options, `qemu_init/main_loop/cleanup`.
- **Dependencies:** timer/notify/UUID, options/chardev/device frameworks.
- **Integration role:** High-level orchestration API across machine setup and runtime control.
- **Risks:** Many global mutable variables; coupling and initialization order are key.
- **Study notes:** Use as index header; drill into implementation for any specific subsystem.

### `sources/virtualization-containers/qemu/include/system/tcg.h`
- **Purpose:** Public gate for TCG accelerator and MTTCG status query.
- **Important symbols/config:** `tcg_enabled()`, `qemu_tcg_mttcg_enabled()`.
- **Dependencies:** build-time `CONFIG_TCG`.
- **Integration role:** Allows generic code to branch on TCG availability/mode.
- **Risks:** Must handle non-TCG builds cleanly via stubs.
- **Study notes:** Pair with accelerator selection logic in startup path.

### `sources/virtualization-containers/qemu/include/system/tpm.h`
- **Purpose:** Public TPM frontend interface and TPM device type helpers.
- **Important symbols/config:** `TPMIf` interface, `TPMVersion`, type IDs (`tpm-tis`, `tpm-crb`, etc.), helpers `tpm_find`, `tpm_get_version`.
- **Dependencies:** QAPI TPM types, QOM interface system.
- **Integration role:** Defines frontend-side abstraction for TPM devices and common operations.
- **Risks:** `CONFIG_TPM` gating changes available APIs; callers must tolerate stub mode.
- **Study notes:** Follow interface methods (`request_completed`, `get_version`) to backend interactions.

### `sources/virtualization-containers/qemu/include/system/tpm_backend.h`
- **Purpose:** TPM backend class/instance API for connecting frontend TPM devices to backend implementations.
- **Important symbols/config:** `TPMBackend`, `TPMBackendClass`, `TPMBackendCmd`, startup/reset/cancel/query APIs.
- **Dependencies:** TPM frontend interface, QOM, option parsing, QAPI error.
- **Integration role:** Backend plugin architecture (passthrough, emulator, etc.) with unified command flow.
- **Risks:** Command async/sync handling and startup error state must be consistent to avoid guest-visible hangs/failures.
- **Study notes:** Map backend lifecycle: create -> init -> startup -> handle requests -> reset/cleanup.

### `sources/virtualization-containers/qemu/include/system/tpm_util.h`
- **Purpose:** TPM command-buffer utility helpers (header field access, tests, diagnostics).
- **Important symbols/config:** endian-aware getters/setters (`tpm_cmd_get_*`), selftest detector, fatal-error response writer.
- **Dependencies:** TPM types and byte-swap primitives.
- **Integration role:** Shared low-level framing helpers for TPM request/response manipulation.
- **Risks:** Raw buffer pointer arithmetic assumes valid lengths; callers must pre-validate buffers.
- **Study notes:** Useful for auditing TPM protocol parsing correctness.

### `sources/virtualization-containers/qemu/include/system/vhost-user-backend.h`
- **Purpose:** QOM object for vhost-user backend control around `vhost_dev`.
- **Important symbols/config:** `VhostUserBackend` fields (`chr`, `vhost_user`, `dev`, `started/completed`), init/start/stop APIs.
- **Dependencies:** memory API, virtio/vhost headers, chardev frontend, IO channel.
- **Integration role:** Encapsulates setup and lifecycle of userspace vhost backend connection for virtio devices.
- **Risks:** Lifecycle sequencing (init/start/stop) errors can leak resources or desync virtqueue state.
- **Study notes:** Trace interaction with `VirtIODevice` and vhost-user protocol negotiation.

### `sources/virtualization-containers/qemu/include/system/watchdog.h`
- **Purpose:** Global watchdog action query/trigger API.
- **Important symbols/config:** `get_watchdog_action`, `watchdog_perform_action`.
- **Dependencies:** run-state action enums.
- **Integration role:** Device watchdog expirations call into this policy surface.
- **Risks:** Global action choice affects VM termination/reset behavior.
- **Study notes:** Check how watchdog action is configured from CLI/QMP.

### `sources/virtualization-containers/qemu/include/system/whpx-accel-ops.h`
- **Purpose:** Accelerator CPU operation hooks for WHPX.
- **Important symbols/config:** vCPU init/exec/destroy/kick APIs, CPU sync hooks, `WHPXStateLevel` enum.
- **Dependencies:** `system/cpus.h`.
- **Integration role:** Common accel-ops layer uses this to integrate WHPX with CPU run loop.
- **Risks:** Incorrect state-level sync selection can cause stale registers or performance regressions.
- **Study notes:** Map each sync function to VM lifecycle stages (reset/init/loadvm).

### `sources/virtualization-containers/qemu/include/system/whpx-all.h`
- **Purpose:** Cross-module WHPX function declarations used by common and arch-specific code.
- **Important symbols/config:** run/register APIs, breakpoint translation/apply, accel init/class init, debug support query.
- **Dependencies:** `whpx-accel-ops.h`, WHPX internal breakpoint structs.
- **Integration role:** Aggregates WHPX entry points to reduce include coupling.
- **Risks:** Mixed ownership between common/arch modules can obscure call order expectations.
- **Study notes:** Build call graph from `whpx_vcpu_run` and breakpoint helpers.

### `sources/virtualization-containers/qemu/include/system/whpx-common.h`
- **Purpose:** Shared WHPX runtime CPU state and common helper declarations.
- **Important symbols/config:** `AccelCPUState` with exit context tail, memory init, reg get/set, vCPU start/stop hooks.
- **Dependencies:** WHV API types.
- **Integration role:** Glue between WHPX run loop and CPU/interrupt handling.
- **Risks:** Struct layout constraint (“exit_ctx last field”) is fragile.
- **Study notes:** Verify any future field additions preserve tail-struct assumptions.

### `sources/virtualization-containers/qemu/include/system/whpx-internal.h`
- **Purpose:** WHPX internal platform-facing definitions, breakpoint bookkeeping, global state, dynamic dispatch table.
- **Important symbols/config:** `whpx_state`, breakpoint structs/state enum, `WHPDispatch` function pointers, function-list macros.
- **Dependencies:** Windows Hypervisor Platform headers/APIs, APIC types.
- **Integration role:** Core backend internals for partition/vCPU management and optional capability dispatch.
- **Risks:** Runtime-loaded function availability/version skew; global state synchronization across CPUs.
- **Study notes:** Understand mandatory vs supplemental WHP APIs and fallback behavior if symbols are missing.

### `sources/virtualization-containers/qemu/include/system/whpx.h`
- **Purpose:** Public compile/runtime gating for WHPX availability and kernel irqchip mode bit.
- **Important symbols/config:** `whpx_allowed`, `whpx_irqchip_in_kernel`, `whpx_enabled()`.
- **Dependencies:** target/build config macros.
- **Integration role:** Non-WHPX code checks capability without pulling backend internals.
- **Risks:** Macro naming overlap (`whpx_irqchip_in_kernel`) requires careful reading to avoid confusion.
- **Study notes:** Compare with other accelerator gating headers for consistent usage patterns.

### `sources/virtualization-containers/qemu/include/system/xen-mapcache.h`
- **Purpose:** Xen mapcache API for mapping/invalidation/replacement of guest memory mappings.
- **Important symbols/config:** `xen_map_cache_init`, `xen_map_cache`, invalidate helpers, address translation callback typedef.
- **Dependencies:** Xen support header, memory region/RAM address types.
- **Integration role:** Xen-specific fast mapping cache layer for memory access paths.
- **Risks:** Cache coherence and invalidation correctness are critical; stale mappings are dangerous.
- **Study notes:** Study map/unmap/invalidate call sites around DMA/emulation paths.

### `sources/virtualization-containers/qemu/include/system/xen.h`
- **Purpose:** Public Xen support gating and core Xen memory hooks.
- **Important symbols/config:** `xen_enabled()`, `xen_hvm_modified_memory`, `xen_ram_alloc`, region classification helpers.
- **Dependencies:** hwaddr/ram_addr and build config gating.
- **Integration role:** Entry points for Xen backend cooperation in memory tracking/allocation.
- **Risks:** Non-Xen builds provide stub behavior; Xen-specific paths must be guarded.
- **Study notes:** Pair with Xen backend implementation to understand grant/memory-region distinctions.

