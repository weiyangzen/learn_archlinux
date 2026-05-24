# Research: sources/virtualization-containers/qemu/docs/system/devices/virtio/vhost-user-contrib.rst

Source group: `group-036180-2715e6307718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/docs/system/devices/virtio/index.rst`

**Purpose**
- Top-level entry for QEMU VirtIO device docs; frames VirtIO as the recommended paravirtualized model for most VMs.

**Important symbols/config**
- External spec reference: OASIS VirtIO 1.3 (`VirtIO specification` link).
- Mentions implementation modes: in-QEMU, kernel-assisted `vhost`, and external-process `vhost-user`.
- `toctree` links: `virtio-gpu.rst`, `virtio-pmem.rst`, `virtio-snd.rst`, `vhost-user.rst`, `vhost-user-contrib.rst`.

**Dependencies**
- Conceptual dependency on guest VirtIO drivers and QEMU device models.
- Documentation dependency on linked child pages.

**Integration role**
- Serves as the conceptual map tying device-specific docs to the shared VirtIO/vhost-user architecture.

**Risks**
- If read alone, can understate production differences between in-tree contrib daemons and newer external daemons.

**Study notes**
- Start here, then branch into `vhost-user.rst` for architecture and per-device files for operational details.

---

## `sources/virtualization-containers/qemu/docs/system/devices/virtio/vhost-user-contrib.rst`

**Purpose**
- Documents legacy/auxiliary vhost-user daemons shipped in QEMU `contrib`, with explicit caution to evaluate alternatives (notably rust-vmm `vhost-device`).

**Important symbols/config**
- Anchors: `vhost_user_block`, `vhost_user_gpu`, `vhost_user_input`, `vhost_user_scsi`, `vhost_user_bridge`.
- `vhost-user-input` requires guest kernel `CONFIG_VIRTIO_INPUT`.
- Example wiring pattern: `-chardev socket ...` + `-device vhost-user-...` + shared memory object (`memory-backend-file` with `share=on` and NUMA memdev binding).
- `vhost-user-bridge` example includes combined user networking + vhost-user netdev path.

**Dependencies**
- Runtime daemons from QEMU contrib.
- Socket-based frontend/backend connection.
- Shared guest memory export required for queue access.

**Integration role**
- Provides concrete daemon startup + QEMU CLI examples for testing and development flows.

**Risks**
- Docs repeatedly imply contrib daemons may lag production needs.
- Misconfigured shared memory or socket paths will break queue servicing.
- Input backend depends on host `evdev` device correctness/permissions.

**Study notes**
- Treat contrib daemons as reference/test tools unless validated for production SLOs.
- Compare with rust-vmm equivalents before deployment decisions.

---

## `sources/virtualization-containers/qemu/docs/system/devices/virtio/vhost-user.rst`

**Purpose**
- Core architecture guide for vhost-user: frontend stub device in QEMU + backend daemon process over socket + shared-memory negotiation.

**Important symbols/config**
- Device table enumerates many `vhost-user-*` frontends and suggested backend projects.
- `vhost-user-test-device`: development-only generic frontend requiring explicit `virtio-id`, `num_vqs`, `vq_size`, `config_size`.
- Shared memory objects: `memory-backend-file`, `memory-backend-memfd`, `memory-backend-shm`.
- Constraint: shared memory object currently must match `-m` system RAM size.
- Canonical CLI trio: `-chardev socket`, `-device vhost-user-foo,chardev=...`, shared memory object + `-numa node,memdev=...`.

**Dependencies**
- vhost-user protocol conformance by backend daemon.
- FD passing over socket for guest memory mapping.

**Integration role**
- Acts as the central contract between QEMU frontend devices and external backend implementations.

**Risks**
- Memory-size mismatch vs `-m` can cause setup failure.
- `vhost-user-test-device` misuse in production is explicitly discouraged.
- Device/backend compatibility must be validated beyond listed examples.

**Study notes**
- This file is the operational baseline for all vhost-user deployments; pair with device-specific docs next.

---

## `sources/virtualization-containers/qemu/docs/system/devices/virtio/virtio-gpu.rst`

**Purpose**
- Detailed setup guide for VirtIO GPU modes from 2D software rendering to accelerated 3D paths (virglrenderer, rutabaga, vhost-user variants).

**Important symbols/config**
- Guest kernel requirement: `CONFIG_DRM_VIRTIO_GPU`.
- Variant naming model:
  - `virtio-vga[-BACKEND]`
  - `virtio-gpu[-BACKEND][-INTERFACE]`
  - `vhost-user-vga`, `vhost-user-pci`
- Key feature toggles:
  - virgl: `-device virtio-gpu-gl`
  - host blobs: `hostmem=...`, `blob=true/on`
  - Venus Vulkan: `venus=true`
  - DRM native context: `drm_native_context=on`
  - rutabaga capsets: `gfxstream-vulkan=on`, `cross-domain=on`
  - optional `wayland-socket-path=...`, `wsi=surfaceless|headless`
- Contains host/guest requirements matrices by capability and version (kernel, virglrenderer, Mesa).

**Dependencies**
- Host graphics stack access, virglrenderer/rutabaga userspace libs, and kernel/Mesa version compatibility.
- Optional Wayland integration for cross-domain passthrough.

**Integration role**
- Defines how QEMU GPU frontend flags map to host renderer stacks and guest driver capabilities.

**Risks**
- Version skew across kernel/lib/mesa is a primary failure mode.
- Advanced capsets require host blob support; missing `hostmem/blob` breaks features.
- 3D path maturity is explicitly evolving; distro-default packages may be insufficient.

**Study notes**
- Start with 2D (`virtio-gpu`) for baseline, then incrementally enable acceleration features while checking matrix compatibility.

---

## `sources/virtualization-containers/qemu/docs/system/devices/virtio/virtio-pmem.rst`

**Purpose**
- Explains VirtIO persistent memory on non-NVDIMM storage and how it differs from NVDIMM emulation semantics.

**Important symbols/config**
- CLI pattern:
  - `-object memory-backend-file,id=...,share,mem-path=...,size=...`
  - `-device virtio-pmem-pci,memdev=...,id=...`
- Supports multiple devices via multiple object/device pairs.
- Hotplug flow via monitor: `object_add` then `device_add`.

**Dependencies**
- File-backed memory backend and guest support for virtio-pmem use.
- Persistence semantics rely on guest userspace behavior (`fsync/msync`).

**Integration role**
- Offers a paravirtual persistent-memory path intended to reduce guest page-cache duplication by leveraging host page cache.

**Risks**
- Persistence is not implicit like real NVDIMM; missed `fsync/msync` risks data loss on power failure.
- Limitations: no real NVDIMM backend, no hotunplug, no ACPI NVDIMM region/namespace features, no `ndctl`.
- `MAP_SYNC` not supported, signaling apps to use explicit sync primitives.

**Study notes**
- Useful when persistence-on-file and memory-footprint tradeoffs matter more than full NVDIMM feature parity.

---

## `sources/virtualization-containers/qemu/docs/system/devices/virtio/virtio-snd.rst`

**Purpose**
- Usage guide for VirtIO paravirtual sound (playback/capture through host audio backend).

**Important symbols/config**
- Guest kernel requirement: `CONFIG_SND_VIRTIO`.
- Device properties:
  - `jacks` and `chmaps` marked unimplemented.
  - `streams` supported with fixed behavior/order; limited configurability.
- Stream defaults: stereo, front-left/front-right.
- CLI patterns:
  - Shortcut: `-audio driver=<...>,model=virtio`
  - Explicit: `-device virtio-sound-pci,audiodev=<id>` + `-audiodev <backend>,id=<id>`

**Dependencies**
- Host audio backend availability (`-audio driver=help`).
- Guest virtio-snd driver support.

**Integration role**
- Bridges guest PCM streams to whichever host backend is selected, fitting standard QEMU `audiodev` plumbing.

**Risks**
- Feature gaps (unimplemented jacks/chmaps, constrained stream config).
- Backend-specific behavior/latency/compatibility depends on host audio stack.

**Study notes**
- Prefer explicit `-device` + `-audiodev` for reproducible configs; use `-audio ... model=virtio` for quick setup.

