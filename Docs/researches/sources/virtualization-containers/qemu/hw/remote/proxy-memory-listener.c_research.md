# Research: sources/virtualization-containers/qemu/hw/remote/proxy-memory-listener.c

Source group: `group-036311-7852084094c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/remote/Kconfig`
- **Purpose:** Build-time gating for remote/multi-process support.
- **Key config symbols:**
  - `MULTIPROCESS`: enabled only with `PCI && PCI_EXPRESS && KVM`; auto-selects `REMOTE_PCIHOST`.
  - `VFIO_USER_SERVER`: depends on `MULTIPROCESS`.
- **Dependencies/integration:** Drives which `hw/remote/*` objects compile and whether vfio-user server mode is available.
- **Risks:** Hard dependency on KVM/PCIe means no software fallback path for this feature set.
- **Study notes:** Start here to understand why some objects are stubbed/omitted in certain builds.

## FILE: `sources/virtualization-containers/qemu/hw/remote/iohub.c`
- **Purpose:** INTx/irqfd bridge for non-vfio-user remote mode.
- **Important symbols:**
  - `remote_iohub_init()`: initializes per-PIRQ locks and notifier FDs.
  - `remote_iohub_map_irq()`: maps device IRQ to `devfn`.
  - `remote_iohub_set_irq()`: refcounted level-trigger behavior; sets irqfd on first assert.
  - `process_set_irqfd_msg()`: receives irqfd/resamplefd from proxy and installs resample handler.
- **Dependencies:** PCI core (`devfn`, config space), event notifiers, fd handlers, `RemoteMachineState`.
- **Integration role:** Used by `machine.c` when `vfio-user` is **off**; feeds guest interrupt injection via proxy-provided fds.
- **Risks:** `remote_iohub_map_irq()` ignores `intx` pin (coarse mapping). Correctness relies on `devfn`/PIRQ sizing assumptions across structures.
- **Study notes:** Compare with vfio-user IRQ path (`vfu_object_set_bus_irq`) to understand dual interrupt models.

## FILE: `sources/virtualization-containers/qemu/hw/remote/iommu.c`
- **Purpose:** Per-PCI-bus DMA address-space isolation layer for remote/vfio-user devices.
- **Important symbols:**
  - `remote_iommu_find_add_as()`: lazy-creates `RemoteIommuElem` and per-device `AddressSpace`.
  - `remote_iommu_unplug_dev()`: destroys per-device AS and unrefs backing MR.
  - `remote_iommu_setup()`: attaches `PCIIOMMUOps` to bus and parents object in QOM tree.
- **Dependencies:** QOM object lifecycle, `GHashTable` keyed by `devfn`, PCI IOMMU hooks, memory/address-space APIs.
- **Integration role:** Activated by `machine.c` when `vfio-user` is enabled; consumed by vfio-user DMA callbacks.
- **Risks:** Hash entries are retained even after unplug (MR dropped but element persists), so churn can accumulate stale map nodes.
- **Study notes:** Design intentionally avoids `memory_region_init_iommu()`; vfio-user regions are mounted directly into container MRs.

## FILE: `sources/virtualization-containers/qemu/hw/remote/machine.c`
- **Purpose:** Defines `x-remote` machine used by remote device processes.
- **Important symbols/config:**
  - `remote_machine_init()`: builds remote PCI host environment (`system_memory`, `system_io`, giant `pci` MR).
  - Property `vfio-user`: switches between vfio-user stack vs legacy iohub path.
  - Property `auto-shutdown`: controls lifecycle behavior for vfio-user object teardown.
  - Hotplug callback `remote_machine_dev_unplug_cb()`: unrealize + IOMMU cleanup for PCI devices.
- **Dependencies:** remote PCI host, iohub/iommu, VFIO-user object glue, PCI IRQ APIs, QOM properties.
- **Integration role:** Central orchestrator for all `hw/remote` components.
- **Risks:** Uses global `msi_nonbroken = true` in vfio-user mode; this global-side-effect may affect assumptions elsewhere.
- **Study notes:** This file is the top-level branch point for “proxy transport mode” vs “vfio-user server mode”.

## FILE: `sources/virtualization-containers/qemu/hw/remote/memory.c`
- **Purpose:** Reconfigures remote process `system_memory` from host-provided shared RAM fds.
- **Important symbols:**
  - `remote_sysmem_reset()`: removes RAM subregions and unparents objects.
  - `remote_sysmem_reconfig()`: rebuilds RAM subregions from `MPQEMU_CMD_SYNC_SYSMEM` payload (`gpa`, `size`, `offset`, `fd`).
- **Dependencies:** `MemoryRegion` APIs, `memory_region_init_ram_from_fd`, MPQemu message schema.
- **Integration role:** Receiver side of proxy memory listener synchronization.
- **Risks:** Full reset/rebuild on update; failures trigger rollback reset, potentially disruptive if updates are frequent.
- **Study notes:** Follow with `proxy-memory-listener.c` for sender-side region merge/packing logic.

## FILE: `sources/virtualization-containers/qemu/hw/remote/meson.build`
- **Purpose:** Build composition for remote subsystem.
- **Important config wiring:**
  - `CONFIG_MULTIPROCESS`: includes core remote files (`machine`, `proxy`, `iohub`, `iommu`, messaging, etc.).
  - `CONFIG_VFIO_USER_SERVER`: links `libvfio_user` and picks real vs stub `vfio-user-obj`.
- **Dependencies:** Meson source sets (`remote_ss`, `specific_ss`, `system_ss`).
- **Integration role:** Encodes feature matrix between multiprocess-only and vfio-user-enabled builds.
- **Risks:** Mis-set config leads to silent capability changes (e.g., stubbed irq setup).
- **Study notes:** Useful for mapping runtime features back to compile-time flags.

## FILE: `sources/virtualization-containers/qemu/hw/remote/message.c`
- **Purpose:** Remote-side coroutine message dispatcher for proxy commands.
- **Important symbols:**
  - `mpqemu_remote_msg_loop_co()`: main recv/validate/dispatch loop.
  - Command handlers: config read/write, BAR read/write, sysmem sync, irqfd setup, device reset.
  - Shutdown policy: host error on protocol/IO failure, guest shutdown on clean EOF.
- **Dependencies:** MPQemu transport layer, PCI config helpers, `address_space_rw`, remote memory/iohub modules.
- **Integration role:** Executes host-proxy operations against actual remote PCI device model.
- **Risks:**
  - Config bounds check uses `addr + sizeof(val)` instead of `addr + len`; can reject valid small accesses near boundary.
  - BAR write reply payload is effectively unused/unset on success.
- **Study notes:** Command enum/validation coupling is split with `mpqemu-link.c`; analyze both together.

## FILE: `sources/virtualization-containers/qemu/hw/remote/mpqemu-link.c`
- **Purpose:** Framed MPQemu message transport over `QIOChannel` (with fd passing).
- **Important symbols:**
  - `mpqemu_msg_send()/recv()`: core IO, BQL drop/reacquire logic, coroutine/IOThread safety assertions.
  - `mpqemu_msg_send_and_await_reply()`: serialized request/response over `pdev->io_mutex`.
  - `mpqemu_msg_valid()`: command-specific size/fd checks.
- **Dependencies:** QIO channel vectored read/write, BQL/runtime thread context checks, tracepoints.
- **Integration role:** Shared transport used by both proxy side and remote side loops.
- **Risks:**
  - `msg->num_fds >= REMOTE_MAX_FDS` check implies max accepted is `REMOTE_MAX_FDS-1`, while other code treats `REMOTE_MAX_FDS` as allowed upper bound.
  - Blocking semantics are context-sensitive; misuse outside coroutine in IOThread is asserted.
- **Study notes:** Critical correctness boundary for protocol hardening and fd lifetime cleanup.

## FILE: `sources/virtualization-containers/qemu/hw/remote/proxy-memory-listener.c`
- **Purpose:** Host/proxy-side memory listener that snapshots RAM mappings and sends them to remote process.
- **Important symbols:**
  - `proxy_memory_listener_region_addnop()`: collects RAM sections (excluding ROM), attempts merge.
  - `try_merge()/proxy_mrs_can_merge()`: coalesce contiguous GPA+host ranges sharing same fd.
  - `proxy_memory_listener_commit()`: emits `MPQEMU_CMD_SYNC_SYSMEM` with fds + offsets.
- **Dependencies:** Memory listener framework, RAMBlock/page size utilities, hostaddr→fd resolution.
- **Integration role:** Producer counterpart to `remote_sysmem_reconfig()`.
- **Risks:**
  - If `get_fd_from_hostaddr()<0`, `try_merge()` returns true and silently skips section addition.
  - TODO notes duplicate logic with `vhost-user.c` (maintenance divergence risk).
- **Study notes:** Behavior hinges on fd-backed RAM; anonymous/non-fd memory may be omitted.

## FILE: `sources/virtualization-containers/qemu/hw/remote/proxy.c`
- **Purpose:** PCI proxy device in main QEMU that forwards config/BAR/reset/IRQ operations to remote process.
- **Important symbols/config:**
  - `pci_proxy_dev_realize()`: validates socket fd, sets channel blocking, installs migration blocker, memory listener, irqfd setup, BAR probe.
  - `config_op_send()` / `send_bar_access_msg()`: RPC wrappers over MPQemu.
  - `probe_pci_info()`: fetches remote PCI IDs/class and sizes/registers BAR windows locally.
  - IRQ plumbing: `setup_irqfd()` + `proxy_intx_update()`.
- **Dependencies:** monitor fd passing, QIO channel, migration blocker, KVM irqfd API, memory listener, PCI core.
- **Integration role:** Host-side facade exposing remote hardware model as local PCI device.
- **Risks:**
  - `base_class = pc->class_id >> 4` likely miscomputes PCI base class classification.
  - Migration explicitly blocked for this device type.
  - Heavy reliance on synchronous RPC can stall callers on transport issues.
- **Study notes:** This file is the “host control plane”; pair with `message.c` for full request/handler mapping.

## FILE: `sources/virtualization-containers/qemu/hw/remote/remote-obj.c`
- **Purpose:** User-creatable `x-remote-object` that connects a remote process socket to a local PCI device and starts message coroutine.
- **Important symbols/config:**
  - Properties: `fd` (socket fd), `devid` (target device id).
  - `remote_object_machine_done()`: resolves device post-machine-init, creates nonblocking channel, starts `mpqemu_remote_msg_loop_co`.
  - Class counters enforce `max_devs = 1`.
- **Dependencies:** QOM notifiers/device listeners, monitor fd passing, coroutine infrastructure.
- **Integration role:** Bootstraps remote comms endpoint in remote machine process.
- **Risks:** Single-device limit is a hard functional constraint; intended isolation workaround until per-device address spaces are fully separated.
- **Study notes:** Lifecycle is notifier-driven because device/socket dependencies are unavailable in `instance_init`.

## FILE: `sources/virtualization-containers/qemu/hw/remote/trace-events`
- **Purpose:** Declares tracepoints for remote messaging and vfio-user operations.
- **Important events:**
  - Transport failures: `mpqemu_send_io_error`, `mpqemu_recv_io_error`.
  - vfio-user lifecycle/access: property set, cfg read/write, DMA map/unmap, BAR registration/RW, interrupt trigger.
- **Dependencies:** QEMU trace backend generation.
- **Integration role:** Observability hooks for debugging protocol and vfio-user path behavior.
- **Risks:** Sparse coverage for non-error steady-state MPQemu traffic; troubleshooting may still need extra logging.
- **Study notes:** Enable these first when diagnosing attach failures or DMA/BAR access issues.

## FILE: `sources/virtualization-containers/qemu/hw/remote/trace.h`
- **Purpose:** Local include shim to generated trace header.
- **Important symbol:** `#include "trace/trace-hw_remote.h"`.
- **Dependencies:** Build-generated trace headers from `trace-events`.
- **Integration role:** Common include for C files emitting `trace_*` calls.
- **Risks:** None beyond standard generated-header dependency.
- **Study notes:** Minimal file; functionality defined by `trace-events`.

## FILE: `sources/virtualization-containers/qemu/hw/remote/vfio-user-obj-stub.c`
- **Purpose:** No-op fallback when `CONFIG_VFIO_USER_SERVER` is disabled.
- **Important symbol:** empty `vfu_object_set_bus_irq()`.
- **Dependencies:** Build-time conditional selection from Meson.
- **Integration role:** Lets remote machine compile without libvfio-user while satisfying symbol references.
- **Risks:** Silent behavior change if vfio-user expected but not compiled in.
- **Study notes:** Check build config before debugging missing vfio-user IRQ behavior.

## FILE: `sources/virtualization-containers/qemu/hw/remote/vfio-user-obj.c`
- **Purpose:** `x-vfio-user-server` object exposing a QEMU PCI device over libvfio-user socket.
- **Important symbols/config:**
  - Properties: `socket` (UNIX only), `device` (PCI device id).
  - `vfu_object_init_ctx()`: main setup pipeline (ctx create, device lookup, PCI init, cfg/BAR/DMA/IRQ/reset callbacks, realize, poll fd handler).
  - `dma_register()/dma_unregister()`: maps/unmaps guest IOVA windows into device DMA AS.
  - `vfu_object_cfg_access()` and BAR handlers: bridge vfio-user accesses to QEMU PCI config/MR operations.
  - IRQ path: INTx mapping (`vfu_object_set_bus_irq`), MSI/MSI-X callback overrides.
- **Dependencies:** `libvfio-user`, QOM lifecycle/notifiers, PCI/MSI/MSI-X core, memory/address-space APIs, runstate events.
- **Integration role:** Alternative to proxy protocol; serves remote device directly to external vfio-user clients.
- **Risks:**
  - `vfu_object_register_bars()` mutates shared `flags` across loop iterations; a readonly/ROM BAR can unintentionally make later BARs readonly.
  - `vfu_msix_irq_state()` / `vfu_msi_irq_state()` loop bounds use `vector < count` (likely should account for `start`), risking partial mask updates.
  - Error policy macro may `abort()` when auto-shutdown is enabled, noted in-source as questionable.
- **Study notes:** Most complex file in group; tracepoints and machine properties (`vfio-user`, `auto-shutdown`) are key to understanding runtime behavior.

