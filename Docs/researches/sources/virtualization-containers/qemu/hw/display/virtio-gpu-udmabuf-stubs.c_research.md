# Research: sources/virtualization-containers/qemu/hw/display/virtio-gpu-udmabuf-stubs.c

Source group: `group-036238-70debe64fe12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/hw/display/vhost-user-gpu.c`
- **Purpose:** Implements the `vhost-user-gpu` backend-facing virtio GPU device: message protocol parsing over chardev/socketpair, scanout/cursor updates, DMABUF import, EDID/display-info replies, and virtio config/status hooks.
- **Important symbols/config:** `VhostUserGpuRequest` enum; packed wire structs (`VhostUserGpuMsg`, `...DMABUFScanout2`, etc.); protocol flags `VHOST_USER_GPU_PROTOCOL_F_EDID` / `...DMABUF2`; flow-control via `backend_blocked` + `vhost_user_gpu_unblock()`.
- **Dependencies:** QEMU chardev frontend (`qemu_chr_fe_*`), console GL/DMABUF APIs, virtio GPU base helpers (`virtio_gpu_base_fill_display_info`, `...generate_edid`), vhost-user backend APIs.
- **Integration role:** Bridges external vhost-user GPU process and QEMU display/virtio layers; wires class methods (`realize/reset/set_status/get_config/set_config/get_vhost`).
- **Risks:** manual message parsing and payload-size trust boundary; fd lifecycle complexity; blocking/unblocking correctness for GL updates; duplicate `VIRTIO_GPU_F_RESOURCE_UUID` feature check in realize (likely copy/paste redundancy).
- **Study notes:** Trace message path: `vhost_user_gpu_chr_read` → cursor/display handlers → console APIs; compare with `virtio_gpu_base` event/config behavior.

## FILE: `sources/virtualization-containers/qemu/hw/display/vhost-user-vga.c`
- **Purpose:** Thin PCI VGA wrapper that embeds `VhostUserGPU` into `VirtIOVGABase`.
- **Important symbols/config:** `TYPE_VHOST_USER_VGA`; `virtio_instance_init_common(... TYPE_VHOST_USER_GPU)`; chardev property alias.
- **Dependencies:** `virtio-vga` base scaffolding + `VhostUserGPU` type.
- **Integration role:** Exposes vhost-user GPU through VGA-compatible virtio PCI form factor.
- **Risks:** Minimal logic; mostly composition/registration.
- **Study notes:** Pair with `virtio-vga.c` to understand VGA passthrough behavior.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-dmabuf.c`
- **Purpose:** Global UUID→shared-object registry for virtio shared resources (DMABUF fd or `vhost_dev*`).
- **Important symbols/config:** `resource_uuids` `GHashTable`; `VirtioSharedObject` with `SharedObjectType`; APIs `virtio_add_dmabuf`, `virtio_lookup_dmabuf`, `virtio_add_vhost_device`, `virtio_remove_resource`.
- **Dependencies:** GLib mutex/hash table; QEMU UUID helpers.
- **Integration role:** Enables cross-component lookup of exported resources by UUID.
- **Risks:** `virtio_remove_resource` assumes table initialized; no explicit fd close on removal (ownership external by design, but easy misuse).
- **Study notes:** Confirm ownership contracts in headers/callers before changing cleanup semantics.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-base.c`
- **Purpose:** Shared base implementation for virtio GPU family (display state, feature exposure, console ops, base realize/unrealize/reset).
- **Important symbols/config:** `virtio_gpu_base_device_realize`; output validation (`max_outputs`, output name length), migration blocker for virgl, `virtio_gpu_ops` callbacks, `enabled_output_bitmask`.
- **Dependencies:** virtio core queue APIs, EDID generator, migration blocker APIs, console creation.
- **Integration role:** Core substrate inherited by simple virtio-gpu, virgl, rutabaga, and vhost-user variants.
- **Risks:** queue sizing/feature coupling (virgl uses larger ctrl queue); migration blocker correctness; bitmask assumptions (`1 << i`) tied to max scanouts.
- **Study notes:** This file defines lifecycle expectations for all derived GPU device types.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-gl.c`
- **Purpose:** GL/virgl-enabled virtio GPU device class glue: realize/unrealize/reset and ctrl queue handling for virgl path.
- **Important symbols/config:** `TYPE_VIRTIO_GPU_GL`; `virtio_gpu_gl_handle_ctrl`; `virtio_gpu_gl_device_realize`; properties `stats`, `venus`, `drm_native_context`.
- **Dependencies:** `virglrenderer`, OpenGL-enabled display backend, optional hostmem mapping.
- **Integration role:** Specializes base virtio GPU to virgl renderer backend and GL scanout.
- **Risks:** single-instance guard (`at most one TYPE_VIRTIO_GPU_GL`); hostmem mmap lifecycle intentionally leaked due non-hotpluggable assumption.
- **Study notes:** Follow into `virtio-gpu-virgl.c` for command-level behavior.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-pci-gl.c`
- **Purpose:** PCI transport wrapper for `TYPE_VIRTIO_GPU_GL`.
- **Important symbols/config:** `TYPE_VIRTIO_GPU_GL_PCI`; embeds `VirtIOGPUGL` and assigns `vgpu`.
- **Dependencies:** virtio PCI base (`TYPE_VIRTIO_GPU_PCI_BASE`).
- **Integration role:** Makes virgl GPU available as PCI virtio device.
- **Risks:** Minimal; mostly type wiring.
- **Study notes:** Compare with non-GL and rutabaga PCI wrappers for pattern reuse.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-pci-rutabaga.c`
- **Purpose:** PCI wrapper for `TYPE_VIRTIO_GPU_RUTABAGA`.
- **Important symbols/config:** `TYPE_VIRTIO_GPU_RUTABAGA_PCI`; conventional PCI interface declaration.
- **Dependencies:** virtio PCI base + rutabaga GPU device type.
- **Integration role:** Exposes rutabaga backend through PCI transport.
- **Risks:** Minimal wrapper logic.
- **Study notes:** Type registration via `DEFINE_TYPES`.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-pci.c`
- **Purpose:** Base PCI integration for virtio-gpu family plus standard `virtio-gpu-pci` type.
- **Important symbols/config:** `virtio_gpu_pci_base_realize`; optional hostmem BAR4 + shared-memory capability (`VIRTIO_GPU_SHM_ID_HOST_VISIBLE`); `virtio_gpu_pci_base_properties`.
- **Dependencies:** PCI BAR/cap APIs, virtio PCI framework, `VirtIOGPUBase`.
- **Integration role:** Common PCI realization path used by plain/gl/rutabaga PCI devices.
- **Risks:** BAR index/layout coupling (msix/modern_mem when hostmem enabled); per-scanout back-links must remain valid.
- **Study notes:** Important when debugging guest-visible BAR layout and hostmem mapping.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-rutabaga.c`
- **Purpose:** Rutabaga-backed virtio GPU command processor and device realize path.
- **Important symbols/config:** large opcode dispatch in `virtio_gpu_rutabaga_process_cmd`; `CHECK` macro for uniform erroring; blob map/unmap with `MAX_SLOTS`; capset/wayland channel setup; properties (`gfxstream-vulkan`, `cross-domain`, etc.).
- **Dependencies:** `rutabaga_gfx_ffi`, virtio GPU core helpers, pixman, QEMU memory regions/AIO BH.
- **Integration role:** Alternative 3D backend to virgl, including blob resources and context/fence handling.
- **Risks:** explicit noted risk: mapped pointer might outlive/unmap timing in blob path; fence callbacks from non-QEMU threads require BH hop; many command paths require strict bounds/slot management.
- **Study notes:** Distinguish headless vs surfaceless WSI behavior; inspect fence flow (`rutabaga_fence_cb` → `aio_bh_schedule_oneshot`).

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-udmabuf-stubs.c`
- **Purpose:** Stubbed fallback when udmabuf support is unavailable.
- **Important symbols/config:** `virtio_gpu_have_udmabuf=false`; init/fini/update no-op.
- **Dependencies:** none beyond core header.
- **Integration role:** Keeps build/link behavior consistent across configs.
- **Risks:** Feature silently unavailable unless caller checks; behavior relies on capability gating elsewhere.
- **Study notes:** Compare with full `virtio-gpu-udmabuf.c` for real semantics.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-udmabuf.c`
- **Purpose:** Implements udmabuf-backed blob sharing and GL DMABUF scanout updates for simple virtio-gpu path.
- **Important symbols/config:** `virtio_gpu_create_udmabuf`, `virtio_gpu_init_udmabuf`, `virtio_gpu_update_dmabuf`; memfd-backed RAMBlock inspection (`F_GET_SEALS`) to validate backend suitability.
- **Dependencies:** Linux `udmabuf` ioctl API, RAM block lookup, QEMU DMABUF/console GL interfaces.
- **Integration role:** Enables blob resources to be exposed as dmabuf and scanned out efficiently.
- **Risks:** fd ownership/lifetime transitions are subtle; mmap/remap failure paths; platform-specific (`linux/udmabuf.h`).
- **Study notes:** Track `res->dmabuf_fd` transitions carefully across init/update/fini and scanout replacement.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu-virgl.c`
- **Purpose:** Virglrenderer command backend for virtio-gpu (resource/context ops, transfers, blob map/unmap, fence plumbing, renderer init/reset).
- **Important symbols/config:** custom `VIRGL_CHECK_VERSION`; `virtio_gpu_virgl_resource`; async hostmem unmap state machine (`MAPPED/UNMAP_STARTED/UNMAP_COMPLETED`); async fence BH path for callback-thread safety.
- **Dependencies:** `virglrenderer`, EGL helpers, QEMU timers/BH/memory-region APIs.
- **Integration role:** Core 3D acceleration backend for `virtio-gpu-gl`.
- **Risks:** high complexity around deferred unmap + command suspension; version-conditional behavior impacts features (VENUS/DRM/async fences/MAP_FIXED); fence ordering/inflight accounting correctness is critical.
- **Study notes:** Focus on `virtio_gpu_virgl_update_render_state` lifecycle and blob map/unmap suspension semantics.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-gpu.c`
- **Purpose:** Main virtio-gpu device implementation for 2D path plus common queue/resource/migration logic reused by derived backends.
- **Important symbols/config:** command dispatcher `virtio_gpu_simple_process_cmd`; resource lifecycle (`create/unref/attach/detach`); scanout setup for 2D and blob; queue processing (`cmdq`, `fenceq`); migration save/load including legacy compatibility and blob subsection.
- **Dependencies:** virtio core, DMA mapping APIs, pixman, console APIs, udmabuf hooks, migration framework.
- **Integration role:** Baseline GPU device class; virgl/rutabaga override selected methods but rely on shared structures and flow.
- **Risks:** many guest-controlled parameters (bounds/offset/entries) require strict validation; migration path is bespoke (“historical reasons”), so compatibility bugs are high impact; reset synchronization across threads/BH needs care.
- **Study notes:** Start from `virtio_gpu_process_cmdq` and `virtio_gpu_do_set_scanout`; then inspect migration callbacks for state model.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-vga-gl.c`
- **Purpose:** VGA wrapper variant embedding `VirtIOGPUGL`.
- **Important symbols/config:** `TYPE_VIRTIO_VGA_GL`; instance init binds embedded GPU to `VirtIOVGABase`.
- **Dependencies:** `virtio-vga` base and GL GPU type.
- **Integration role:** Provides VGA-compatible virgl device when VGA support is present.
- **Risks:** registration gated by `have_vga`; otherwise trivial.
- **Study notes:** Wrapper-only; behavior inherited from `virtio-vga.c` + GL backend.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-vga-rutabaga.c`
- **Purpose:** VGA wrapper variant embedding `VirtIOGPURutabaga`.
- **Important symbols/config:** `TYPE_VIRTIO_VGA_RUTABAGA`; same embedding/init pattern.
- **Dependencies:** `virtio-vga` base and rutabaga GPU type.
- **Integration role:** VGA-compatible rutabaga device.
- **Risks:** minimal wrapper logic.
- **Study notes:** Mirrors GL wrapper structure.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-vga.c`
- **Purpose:** Core virtio-vga bridge: combines legacy VGA device behavior with virtio-gpu PCI backend and routes display ops depending on `g->enable`.
- **Important symbols/config:** `virtio_vga_base_ops` forwarding `invalidate/gfx_update/text_update/ui_info/gl_block`; `virtio_vga_base_realize` BAR layout logic and stdvga MMIO coexistence; reset hold phase combining virtio + VGA reset.
- **Dependencies:** VGA common code, virtio PCI framework, virtio-gpu base, PCI MMIO region utilities.
- **Integration role:** Compatibility path for guests expecting VGA while supporting virtio-gpu acceleration.
- **Risks:** complex BAR offset math and `page-per-vq` condition; dual-mode rendering path (legacy VGA vs virtio-gpu) can regress if enable state handling drifts.
- **Study notes:** Critical file for understanding stdvga register coexistence with modern virtio capabilities.

## FILE: `sources/virtualization-containers/qemu/hw/display/virtio-vga.h`
- **Purpose:** Type definitions for `VirtIOVGABase` wrapper.
- **Important symbols/config:** `TYPE_VIRTIO_VGA_BASE`; struct fields: `VirtIOPCIProxy parent_obj`, `VirtIOGPUBase *vgpu`, `VGACommonState vga`, `MemoryRegion vga_mrs[3]`.
- **Dependencies:** virtio-gpu PCI headers + VGA internals.
- **Integration role:** Shared object layout consumed by all virtio-vga variants.
- **Risks:** Header contract stability matters for all wrappers.
- **Study notes:** Small but central for object composition.

## FILE: `sources/virtualization-containers/qemu/hw/display/vmware_vga.c`
- **Purpose:** Emulates VMware SVGA PCI device (`vmware-svga`), including register model, command FIFO interpreter, accelerated rect/cursor operations, and migration state.
- **Important symbols/config:** SVGA register/command enums; FIFO state machine (`SVGA_FIFO_*`, `vmsvga_fifo_run`); redraw batching (`redraw_fifo`); capability bits; VMState blocks (`vmstate_vmware_vga*`).
- **Dependencies:** VGA core (`vga_int.h`), PCI device framework, QEMU console/surface APIs.
- **Integration role:** Separate non-virtio display device option for VMware-compatible guests.
- **Risks:** large guest-facing parser (`vmsvga_fifo_run`) with many command variants; relies on careful bounds checks (`vmsvga_verify_rect`, FIFO length/alignment checks) to avoid corruption/desync.
- **Study notes:** Good target for protocol-hardening review and fuzzing due command decoder complexity.

