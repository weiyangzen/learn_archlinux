# Research: sources/virtualization-containers/qemu/docs/interop/vnc-ledstate-pseudo-encoding.rst

Source group: `group-036171-7eeb9384c0b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/interop/vfio-user.rst`

- **Purpose**: Defines vfio-user, a socket-based protocol to split VFIO device emulation into a client (usually VMM/QEMU side) and server (external device process), reusing VFIO ioctl concepts/messages.
- **Important symbols/config**: `VFIO_USER_VERSION`, `VFIO_USER_DMA_MAP/UNMAP`, `VFIO_USER_DEVICE_GET_*`, `VFIO_USER_REGION_READ/WRITE`, `VFIO_USER_DEVICE_SET_IRQS`, `VFIO_USER_DEVICE_FEATURE`, migration commands (`VFIO_USER_MIG_DATA_READ/WRITE`), header flags (`Type`, `No_reply`, `Error`), capability JSON (`max_msg_fds`, `max_data_xfer_size`, `max_dma_maps`, `pgsizes`, `twin_socket`, `write_multiple`).
- **Dependencies**: Strong schema coupling to Linux VFIO structs/constants (`<linux/vfio.h>`); relies on FD passing (`SCM_RIGHTS`) over `AF_UNIX` for best performance; references KVM ioeventfd/ioregionfd behavior.
- **Integration role**: Interop contract between QEMU vfio-user frontend and backend servers; enables DMA mapping, IRQ wiring, region access/mmap, and migration-state control outside kernel VFIO modules.
- **Risks/edge cases**:  
  - Trust boundary: mapped guest memory FD grants potentially non-revocable write access by server.  
  - Deadlock/concurrency hazards with pipelined commands and dual-direction messaging; implementations must avoid blocking on opposite channel.  
  - Capability negotiation consistency (especially `twin_socket.fd_index`) is strict; inconsistent replies require abort.  
  - Large/partial `argsz` reply behavior and bounded transfer size (`max_data_xfer_size`) must be handled correctly.
- **Study notes**: Treat this as a formal wire spec; map each command to existing VFIO ioctl mental model; pay extra attention to migration FSM transitions and unsupported arcs (`STOP_COPY -> PRE_COPY` forbidden).

---

## `sources/virtualization-containers/qemu/docs/interop/vhost-user-gpu.rst`

- **Purpose**: Defines a specialized vhost-user GPU side-channel for scanout/cursor/display updates from backend to frontend (e.g., QEMU).
- **Important symbols/config**: Request IDs `1..12`, payload structs (`VhostUserGpuCursorPos`, `...CursorUpdate`, `...Scanout`, `...Update`, `...DMABUFScanout`, `...DMABUFScanout2`, EDID request), protocol feature bits `VHOST_USER_GPU_PROTOCOL_F_EDID` and `..._DMABUF2`.
- **Dependencies**: UNIX stream socket + ancillary FD passing for DMABUF; uses virtio GPU response structs for EDID/display info; pixel formats tied to pixman conventions.
- **Integration role**: Complements base vhost-user (`VHOST_USER_GPU_SET_SOCKET`) by carrying rendering/cursor/display-control data over dedicated socket.
- **Risks/edge cases**:  
  - DMABUF path requires strict FD lifecycle/format alignment (size/stride/fourcc/modifier).  
  - `DMABUF_UPDATE` has no pixel payload; requires prior successful shared scanout setup.  
  - Feature-gated messages (`GET_EDID`, `DMABUF_SCANOUT2`) must be negotiated first.
- **Study notes**: Read alongside base `vhost-user.rst` message 33 and virtio-gpu spec; identify where backend is authoritative (requests initiated backend→frontend).

---

## `sources/virtualization-containers/qemu/docs/interop/vhost-user.json`

- **Purpose**: QAPI-style schema for discovering vhost-user backends and describing backend capability metadata for management tooling.
- **Important symbols/config**: `VHostUserBackendType` enum, feature enums for block/input/gpu, capability structs/unions (`VHostUserBackendCapabilities*`), and core `VhostUserBackend` record (`description`, `type`, `binary`, optional `tags`).
- **Dependencies**: Consumed by management stack (QEMU/libvirt/ecosystem tools) and filesystem search/priority conventions across `/usr/share/qemu/vhost-user`, `/etc/qemu/vhost-user`, `$XDG_CONFIG_HOME/qemu/vhost-user`.
- **Integration role**: Standardizes backend selection/override precedence and capability introspection output (`--print-capabilities` behavior documented in companion rst).
- **Risks/edge cases**:  
  - Union currently maps only some backend types (`input`, `gpu`) for capability payloads; tooling must tolerate type-specific absence.  
  - File shadowing/empty-file disable semantics can silently change selected backend.
- **Study notes**: Treat as contract for packaging and orchestration, not transport protocol; validate JSON producers against enum naming exactly.

---

## `sources/virtualization-containers/qemu/docs/interop/vhost-user.rst`

- **Purpose**: Main vhost-user protocol spec: control-plane/socket messaging for virtqueue sharing between frontend (typically QEMU) and backend processes.
- **Important symbols/config**: Header flags (`version`, `reply`, `need_reply`), key feature bit `VHOST_USER_F_PROTOCOL_FEATURES`, protocol feature namespace (`VHOST_USER_PROTOCOL_F_*`), large request/reply catalog (front-end IDs 1–43, back-end IDs 1–8), backend conventions section.
- **Dependencies**: Unix sockets + `SCM_RIGHTS`; virtio/vhost semantics; optional eventfd/pipe fallback; Linux concepts for IOTLB, userfaultfd postcopy, inflight tracking, shared objects (dmabuf UUID exchange).
- **Integration role**: Canonical interop document for vhost-user devices (net, blk, gpu, crypto, etc.), including negotiation, memory table management, vring lifecycle, migration hooks, and optional backend-initiated control channel.
- **Risks/edge cases**:  
  - Feature negotiation ordering/legality is strict; some messages illegal unless prerequisite bits are set.  
  - Ring state subtleties (started/stopped vs enabled/disabled) can cause behavioral bugs.  
  - In-band notifications can deadlock/block if used without required companion features.  
  - Migration/postcopy/inflight recovery are complex and stateful; crash-recovery correctness is non-trivial.
- **Study notes**: Build a dependency graph of messages by phase: handshake → memory/vrings → runtime notifications → migration/recovery; cross-check deprecations and renamed message aliases.

---

## `sources/virtualization-containers/qemu/docs/interop/vhost-vdpa.rst`

- **Purpose**: Placeholder-level intro for QEMU vhost-vDPA support (virtio datapath + vendor control path).
- **Important symbols/config**: No wire format or message definitions yet; includes one kernel commit reference and TODO text.
- **Dependencies**: Conceptually depends on vDPA kernel/userspace support; details not specified in this file.
- **Integration role**: Currently informational stub, not an actionable protocol spec.
- **Risks/edge cases**: High documentation gap risk; implementers cannot rely on this file for behavior/contracts.
- **Study notes**: Must consult kernel docs/commit history and other QEMU docs/code for actual behavior.

---

## `sources/virtualization-containers/qemu/docs/interop/virtio-balloon-stats.rst`

- **Purpose**: Documents QEMU-exposed virtio-balloon guest memory stats polling via QOM properties.
- **Important symbols/config**: `guest-stats-polling-interval` (`>0` enable/change, `0` disable), `guest-stats` dictionary with `stats` keys and `last-update`; unsupported/unavailable stats return `-1`.
- **Dependencies**: Guest virtio-balloon driver support and responsiveness; QMP/QOM interface (`qom-set`, `qom-get`).
- **Integration role**: Operational interface for management/monitoring tools to observe guest memory pressure metrics.
- **Risks/edge cases**:  
  - Timer re-arm depends on guest response; non-responding guest effectively stalls polling.  
  - `last-update=0` ambiguity (unsupported, not loaded, or no response yet).  
  - Example disable command uses `stats-polling-interval` (without `guest-`), which may reflect historical naming or typo risk.
- **Study notes**: Interpret stats as best-effort telemetry; consumers should handle stale values and partial stat availability robustly.

---

## `sources/virtualization-containers/qemu/docs/interop/vnc-ledstate-pseudo-encoding.rst`

- **Purpose**: Describes VNC/RFB pseudo-encoding extension for synchronizing lock-key LED state (Caps/Num/Scroll) between guest and VNC client host.
- **Important symbols/config**: Pseudo-encoding number `-261`; 3-bit LED payload ordering is Caps, Num, Scroll.
- **Dependencies**: RFB/VNC protocol extension support on both client and server sides.
- **Integration role**: Small UX correctness extension to reduce lock-key state mismatch in remote console sessions.
- **Risks/edge cases**: Bit-order interpretation mismatch can invert LED semantics; extension is optional and may not be universally implemented.
- **Study notes**: Keep as compatibility add-on, not core display transport; verify client advertises the pseudo-encoding before relying on behavior.

