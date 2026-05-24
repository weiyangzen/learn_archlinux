# Research: sources/virtualization-containers/libvirt/src/hypervisor/virhostdev.c

Source group: `group-029608-1cd9d43ab091`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/virhostdev.c`

**Purpose**
- Implements the host-device lifecycle manager for libvirt domains: prepare/claim devices for guest use, track active ownership, and reattach/restore host state on teardown/failure.
- Covers PCI, USB, SCSI, SCSI vhost, mediated devices (mdev), and NVMe (as PCI-backed storage).

**Important symbols / configuration**
- `VIR_DEV_VFIO` (`/dev/vfio/vfio`) and `virHostdevHostSupportsPassthroughVFIO()` gate VFIO passthrough support.
- `HOSTDEV_STATE_DIR` and `stateDir` store temporary hostdev network state (privileged: `${RUNSTATEDIR}/libvirt/hostdevmgr`; unprivileged: user runtime dir with stricter umask handling).
- Global singleton manager: `static virHostdevManager *manager`; initialized via `VIR_ONCE_GLOBAL_INIT`.
- Core bookkeeping lists in `virHostdevManager`: `active*` and `inactivePCIHostdevs` for ownership/state transitions.
- Flag-driven behavior in prepare paths: strict ACS checks, cold boot handling, and per-subsystem enable bits.

**Key flow and integration role**
- **PCI prepare (`virHostdevPreparePCIDevicesImpl`)**: validates assignability/IOMMU-group safety, saves VF net config, detaches, waits for udev, resets, applies VF net config, moves inactive→active lists, stamps `usedBy`, records original PCI state bits for reattach.
- **PCI reattach (`virHostdevReAttachPCIDevicesImpl`)**: filters by matching driver/domain ownership, active→inactive move, restores VF net config, resets, then reattaches managed devices.
- **Domain-level orchestration**: `virHostdevPrepareDomainDevices`, `virHostdevReAttachDomainDevices`, `virHostdevUpdateActiveDomainDevices` dispatch by subsystem flags.
- **Node-device APIs**: explicit PCI detach/reattach/reset helpers used by nodedev operations.
- **NVMe integration**: maps NVMe storage chain (`virStorageSource`) to NVMe device list, tracks NVMe ownership, and reuses PCI detach/reattach machinery for underlying controllers.

**Dependencies**
- Internal device abstractions and list managers: `virpci`, `virusb`, `virscsi`, `virscsivhost`, `virmdev`, `virnvme`.
- Domain/network config APIs from `domain_conf` and `virnetdev` for SR-IOV VF MAC/VLAN/virtport handling.
- Sysfs/device utilities (`virfile`, `virutil`, udev wait) and libvirt object model/locking (`virObjectLock`, `virObjectRef`).

**Risks / sharp edges**
- Complex multi-step rollback paths across many lists are correctness-critical; partial-failure handling is non-trivial.
- Several rollback loops appear suspicious in this snippet (index variable mismatch: using `i` inside loops over `j`), e.g. in USB/SCSI/SCSI-vhost/NVMe rollback blocks; this can cause incorrect cleanup.
- Lock ordering consistency is essential (`active` then `inactive` patterns); any divergence elsewhere could deadlock.
- Persistence gap is acknowledged by FIXME for unmanaged PCI across daemon restarts; recovery is heuristic (detect stub-bound state).
- SR-IOV hostdev networking has specialized assumptions (VF-only for `<interface type='hostdev'>`), plus vendor-specific fallback file lookup logic (Mellanox dual-port case).

**Study notes**
- Read this file as a state-machine over device lists (`active`/`inactive`) plus host binding state.
- Focus first on PCI path (`prepare`/`reattach`) since other subsystems mirror the same “build temp list → mark active → rollback on failure” pattern.
- Track ownership metadata (`vir*DeviceSetUsedBy`) as the concurrency/conflict guardrail.

---

## FILE: `sources/virtualization-containers/libvirt/src/hypervisor/virhostdev.h`

**Purpose**
- Public interface for hostdev lifecycle management; defines flags, manager structure, and subsystem-specific prepare/reattach/update APIs used by hypervisor drivers.

**Important symbols / configuration**
- `virHostdevFlag`:
  - behavior flags: `VIR_HOSTDEV_STRICT_ACS_CHECK`, `VIR_HOSTDEV_COLD_BOOT`
  - subsystem toggles: `VIR_HOSTDEV_SP_PCI`, `VIR_HOSTDEV_SP_USB`, `VIR_HOSTDEV_SP_SCSI`
- `struct _virHostdevManager`:
  - shared state directory `stateDir`
  - active lists for PCI/USB/SCSI/SCSI-vhost/mdev/NVMe
  - separate `inactivePCIHostdevs` for PCI detach/reattach staging
- API surface includes:
  - subsystem prepare/reattach/update functions
  - domain-level aggregate helpers
  - nodedev PCI detach/reattach/reset
  - NVMe-specific prepare/reattach/update
  - VFIO requirement/capability checks

**Dependencies**
- Depends on core libvirt headers and subsystem modules: `virpci.h`, `virusb.h`, `virscsi.h`, `virscsivhost.h`, `virmdev.h`, `virnvme.h`, and `conf/domain_conf.h`.
- Uses libvirt object lifetime conventions (`virObject`, autoptr cleanup macro).

**Integration role**
- Acts as the contract between hypervisor driver logic (e.g., qemu/lxc flows) and host-device backend operations in `virhostdev.c`.
- Centralizes method signatures for domain start/stop/reconnect paths where active device tracking must be reconstructed or unwound.

**Risks / study notes**
- API is broad and stateful; callers must pass consistent `drv_name`/`dom_name` for ownership filtering to work correctly during reattach/cleanup.
- Flag combinations materially change behavior; test matrix should include strict ACS + cold boot + subsystem permutations.
- Header shows mediated-device “reattach” naming mismatch (implementation note says it mainly unmarks active list), which can mislead callers/readers.

