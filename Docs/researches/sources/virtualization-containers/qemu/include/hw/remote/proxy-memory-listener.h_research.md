# Research: sources/virtualization-containers/qemu/include/hw/remote/proxy-memory-listener.h

Source group: `group-036411-428b4cd5a571`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/include/hw/remote/iohub.h`
- **Purpose**: Declares the remote I/O hub surface for PCI INTx/IRQFD handling between QEMU and a remote device process.
- **Important symbols/config**
  - `REMOTE_IOHUB_NB_PIRQS = PCI_DEVFN_MAX`: per-PIRQ array sizing keyed to PCI devfn space.
  - `RemoteIOHubState`: embeds `PCIDevice` plus per-PIRQ `irqfds`, `resamplefds`, `irq_level`, `ResampleToken`, and per-line mutexes.
  - APIs: `remote_iohub_map_irq`, `remote_iohub_set_irq`, `process_set_irqfd_msg`, `remote_iohub_init`.
- **Dependencies**: PCI core (`pci_device.h`), eventfds (`event_notifier.h`), mutex/thread primitives, MPQEMU message type (`mpqemu-link.h`).
- **Integration role**: Sits on interrupt path for remote/proxy PCI devices; maps INTx to host PIRQ lines and wires irqfd/resample signaling.
- **Risks**
  - Per-line locking granularity can still race with async resample/level transitions if call ordering is wrong.
  - Fixed-size arrays tied to `PCI_DEVFN_MAX` require careful devfn->index correctness.
- **Study notes**: Read corresponding `.c` for IRQ map policy, edge/level behavior, and `MPQEMU_CMD_SET_IRQFD` message handling details.

### FILE: `sources/virtualization-containers/qemu/include/hw/remote/iommu.h`
- **Purpose**: Defines a remote IOMMU object managing per-device address spaces for remote PCI use.
- **Important symbols/config**
  - `RemoteIommuElem { MemoryRegion *mr; AddressSpace as; }`: per-devfn translation context container.
  - `RemoteIommu`: QOM object with `GHashTable *elem_by_devfn` and `QemuMutex lock`.
  - `TYPE_REMOTE_IOMMU` / `OBJECT_DECLARE_SIMPLE_TYPE`.
  - APIs: `remote_iommu_setup`, `remote_iommu_unplug_dev`.
  - `INT2VOIDP` macro fallback for integer-key hash usage.
- **Dependencies**: PCI bus/device types, QOM object system, GLib hash table, memory API types.
- **Integration role**: Hooks into PCI bus lifecycle to create/remove per-device IOMMU-backed `AddressSpace` entries.
- **Risks**
  - Hash key conversion (`INT2VOIDP`) can be portability-sensitive if assumptions on key width drift.
  - Device unplug cleanup must be complete to avoid stale mappings/address spaces.
- **Study notes**: Verify key type discipline and lock coverage in implementation, especially around hotplug/unplug and MR lifetime.

### FILE: `sources/virtualization-containers/qemu/include/hw/remote/machine.h`
- **Purpose**: Declares remote machine state and coroutine entry for remote message processing.
- **Important symbols/config**
  - `RemoteMachineState`: `MachineState` + `RemotePCIHost *host`, embedded `RemoteIOHubState`, feature flags `vfio_user`, `auto_shutdown`.
  - `RemoteCommDev`: `(PCIDevice*, QIOChannel*)` pair used for coroutine communication.
  - `TYPE_REMOTE_MACHINE` QOM type and `mpqemu_remote_msg_loop_co` coroutine prototype.
- **Dependencies**: QOM, board/machine core, remote PCI host layer, I/O channel API, remote iohub.
- **Integration role**: Top-level machine glue joining host bridge, IO hub, and remote communication loop.
- **Risks**
  - Embedded `RemoteIOHubState` lifecycle must align with machine reset/shutdown.
  - `auto_shutdown` semantics could terminate VM on remote-channel faults if not guarded.
- **Study notes**: Inspect machine init/finalize paths and coroutine startup/teardown to confirm failure handling and migration interactions.

### FILE: `sources/virtualization-containers/qemu/include/hw/remote/memory.h`
- **Purpose**: Exposes system-memory reconfiguration entrypoint driven by MPQEMU messages.
- **Important symbols/config**
  - `remote_sysmem_reconfig(MPQemuMsg *msg, Error **errp)`.
- **Dependencies**: `hwaddr`, MPQEMU protocol struct.
- **Integration role**: Applies remote-provided memory layout updates (likely from sync message flow) into QEMU side.
- **Risks**
  - High-impact path: malformed message or FD mapping mistakes can corrupt guest memory topology.
  - Error propagation via `Error **errp` must be consistently honored by callers.
- **Study notes**: Validate accepted command/data variants and bounds checks on region count/size in implementation.

### FILE: `sources/virtualization-containers/qemu/include/hw/remote/mpqemu-link.h`
- **Purpose**: Defines the private MPQEMU transport protocol and messaging API between QEMU and remote device process.
- **Important symbols/config**
  - `REMOTE_MAX_FDS=8`: hard cap for SCM_RIGHTS-like FD passing.
  - `MPQEMU_MSG_HDR_SIZE`: computed header length up to union payload field.
  - `MPQemuCmd` enum: sync memory, cfg read/write, BAR read/write, IRQFD setup, reset, reply.
  - Payload structs: `SyncSysmemMsg`, `PciConfDataMsg`, `BarAccessMsg`.
  - `MPQemuMsg`: command, size, tagged payload union, FD array/count.
  - APIs: send/recv, send-and-await-reply, validation.
- **Dependencies**: QOM/thread/channel/socket infrastructure, `hwaddr`, proxy device type.
- **Integration role**: Core ABI between proxy device logic and remote backend process.
- **Risks**
  - Protocol versioning/compatibility is implicit; enum/struct drift can break interop.
  - Blocking reply path (`send_and_await_reply`) is concurrency-sensitive; mutex discipline is critical.
  - `size` + union payload requires strict validation to prevent overread/underread.
- **Study notes**: Confirm wire framing, endian assumptions, and fd ownership/close semantics in implementation.

### FILE: `sources/virtualization-containers/qemu/include/hw/remote/proxy-memory-listener.h`
- **Purpose**: Declares memory listener wrapper that tracks mapped sections and communicates updates over a channel.
- **Important symbols/config**
  - `ProxyMemoryListener`: embeds `MemoryListener`, tracks `n_mr_sections` + dynamic `mr_sections`, and bound `QIOChannel *ioc`.
  - APIs: `proxy_memory_listener_configure`, `proxy_memory_listener_deconfigure`.
- **Dependencies**: system memory listener framework, I/O channel abstraction.
- **Integration role**: Observes memory map changes and likely feeds remote sync (`MPQEMU_CMD_SYNC_SYSMEM`) workflow.
- **Risks**
  - Section array lifecycle (resize/free) can leak or dangle if callbacks race deconfigure.
  - Listener registration ordering matters during migration/reset/hotplug.
- **Study notes**: Review callback set and locking expectations in `.c`, especially around concurrent memory topology changes.

### FILE: `sources/virtualization-containers/qemu/include/hw/remote/proxy.h`
- **Purpose**: Defines PCI proxy device state that forwards PCI/MMIO operations to a remote process.
- **Important symbols/config**
  - `TYPE_PCI_PROXY_DEV` QOM type.
  - `ProxyMemoryRegion`: wraps `MemoryRegion` with metadata (`memory`, `present`, `type`) and back-pointer to proxy dev.
  - `PCIProxyDev` fields:
    - transport: `char *fd`, `QIOChannel *ioc`, `io_mutex`;
    - migration gate: `Error *migration_blocker`;
    - memory sync: `ProxyMemoryListener proxy_listener`;
    - interrupt path: `virq`, `EventNotifier intr/resample`;
    - BAR surfaces: `region[PCI_NUM_REGIONS]`.
- **Dependencies**: PCI device core, I/O channel, memory listener, event notifier.
- **Integration role**: Main device model bridging guest PCI interactions to remote backend via MPQEMU protocol.
- **Risks**
  - Blocking remote RPC + shared channel means lock contention and vCPU latency risk.
  - Interrupt notifier/resource teardown must be exact to avoid stale eventfds.
  - Migration blocker indicates incomplete migration support; operational limitation.
- **Study notes**: Inspect config-space/MMIO handlers and reset path for timeout/error behavior and BAR-present state transitions.

### FILE: `sources/virtualization-containers/qemu/include/hw/remote/vfio-user-obj.h`
- **Purpose**: Minimal declaration for VFIO-user integration hook.
- **Important symbols/config**
  - `vfu_object_set_bus_irq(PCIBus *pci_bus)`.
- **Dependencies**: `PCIBus` type (implicitly required via include chain in consumers).
- **Integration role**: Likely configures bus-level IRQ behavior when vfio-user object path is used instead of legacy MPQEMU flow.
- **Risks**
  - Header is sparse; include-order dependence may hide missing direct includes.
  - Behavior ambiguity without implementation/context can cause misconfiguration if called at wrong lifecycle phase.
- **Study notes**: Locate implementation to determine when it is invoked relative to machine/host init and how it coexists with `RemoteIOHub`.

