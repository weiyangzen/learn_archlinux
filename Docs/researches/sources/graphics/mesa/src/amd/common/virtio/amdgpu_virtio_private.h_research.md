# Research: sources/graphics/mesa/src/amd/common/virtio/amdgpu_virtio_private.h

Source group: `group-020711-66eb7f9cb9eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/common/virtio/amdgpu_virtio.c`
- **Purpose**: Core virtio-backed AMDGPU command path. Implements query/info calls, BO metadata/query, context lifecycle, CS submit/fence/reset handling, VMID reserve, pstate, and VA allocation forwarding.
- **Important symbols/configuration**:
  - `vdrm_send_req_wrapper(...)`: central sync/async behavior (host `rsp->ret` only on sync).
  - `amdvgpu_cs_submit_raw2(...)`: key translation layer from AMDGPU CS chunks to virtio execbuf; converts syncobj chunk formats; computes guest-side seqno via `ring_next_seqno`.
  - `dev->sync_cmd` bitmask and `AMDGPU_CCMD_CS_SUBMIT` path: can force synchronous submit+`sync_wait`.
  - Context policy: `allow_multiple_amdgpu_ctx` can collapse many logical creates into one shared host context with refcounting.
- **Dependencies**:
  - Internal protocol/types from `amdgpu_virtio_private.h` / `amdgpu_virtio_proto.h`.
  - `vdrm_*` transport and exec APIs.
  - Mesa utilities (`_mesa_hash_table`, atomics, mutexes, logging, `MIN2`), `libsync` fence wait.
- **Integration role**: Main implementation behind public API declared in `amdgpu_virtio.h`; sits between Gallium/AMD users and virtio-gpu host transport.
- **Risks / caveats**:
  - Multiple stack VLAs (`uint8_t buf[req_len]`, descriptor arrays) depend on runtime sizes; large metadata/chunk payloads could stress stack.
  - `amdvgpu_cs_submit_raw2` ignores unknown chunks with log+continue; behavior may diverge from callers expecting strict failure.
  - Syncobj timeline wait flag is intentionally cleared (`WAIT_FOR_SUBMIT` workaround), documented as not fully correct race-wise.
  - `bo_list_handle` parameter is unused in submit function (possible interface drift).
- **Study notes**:
  - Follow CS path first: chunk parse → descriptor/payload pack → `vdrm_execbuf` → seqno accounting.
  - Compare fence semantics between sync and async submit modes.
  - Verify ring mapping assumptions (`virtio_ring_mapping[ip] != 0`, `ring_next_seqno[virtio_ring_idx-1]`).

### `sources/graphics/mesa/src/amd/common/virtio/amdgpu_virtio.h`
- **Purpose**: Public interface for the virtio AMDGPU shim layer.
- **Important symbols/configuration**:
  - Opaque handles: `amdvgpu_device_handle`, `amdvgpu_bo_handle`.
  - API groups: device init/deinit, BO alloc/import/export/map/metadata/query, VA ops, CS context+submit+fence/reset, VMID/pstate/software-info queries.
  - `struct amdvgpu_bo_import_result` carries handle + size.
- **Dependencies**:
  - Relies on libdrm AMDGPU enums/structs in function signatures (`amdgpu_bo_alloc_request`, `drm_amdgpu_cs_chunk`, etc.).
- **Integration role**: ABI boundary used by higher AMD winsys/radv/radeonsi paths to call virtio implementation.
- **Risks / caveats**:
  - Header exposes many raw DRM/UAPI types, so ABI coupling to DRM headers is tight.
  - Naming consistency depends on matching libdrm behavior; subtle mismatch can break drop-in expectations.
- **Study notes**:
  - Use as function index; map each prototype to corresponding `.c` implementation for behavior details.

### `sources/graphics/mesa/src/amd/common/virtio/amdgpu_virtio_bo.c`
- **Purpose**: BO lifecycle and CPU mapping for virtio-backed resources (host blobs).
- **Important symbols/configuration**:
  - `struct amdvgpu_host_blob`: tracks GEM/virtio IDs, alloc parameters, map state (`map_count`, `cpu_addr`, mutex).
  - `alloc_host_blob(...)`: two-step create (`vdrm_bo_create` then `vdrm_handle_to_res_id`) and handle→BO table registration.
  - `amdvgpu_bo_alloc`, `amdvgpu_bo_import/export`, `amdvgpu_bo_free`, `amdvgpu_bo_cpu_map/unmap`.
  - Blob flags derived from alloc flags (`NO_CPU_ACCESS`, `VIRTIO_SHARED`).
- **Dependencies**:
  - `vdrm_bo_*` helpers, hash table mapping in device object, `os_mman` mapping, atomics/mutexes.
- **Integration role**: Owns guest BO object identity and sharing/import mechanics required by CS submission and VA map ops.
- **Risks / caveats**:
  - `amdvgpu_bo_import` uses `lseek(fd, SEEK_END)` for size; depends on dmabuf fd behavior and then attempts restore with `lseek(..., SEEK_CUR)` (non-restoring).
  - `amdvgpu_bo_cpu_map` returns `*cpu == NULL` as status (0 success convention is inverted-looking but functional).
  - Refcount + table removal is mutex-protected, but freeing order must stay aligned with pending vdrm operations (`vdrm_flush` done before destroy).
- **Study notes**:
  - Track handle domains carefully: GEM handle vs resource ID vs dmabuf fd.
  - Confirm map/unmap semantics under repeated callers and concurrent map/unmap.

### `sources/graphics/mesa/src/amd/common/virtio/amdgpu_virtio_device.c`
- **Purpose**: Device-level singleton/refcount management and initialization of virtio AMDGPU runtime state.
- **Important symbols/configuration**:
  - Global device cache guarded by `dev_mutex`: reuses device by primary node name (`fd_compare`).
  - `amdvgpu_device_reference(...)`: shared refcount helper + full teardown path (BO/context cleanup, VA manager deinit, vdrm close, fd close).
  - Initialization builds `virtio_ring_mapping` by querying `AMDGPU_INFO_HW_IP_INFO`, computes `num_virtio_rings`, configures VA manager flags based on GFX IP.
  - Debug env controls: `MULTIPLE_AMDGPU_CTX`, `VIRTIO_SYNC_CMD`.
- **Dependencies**:
  - `vdrm_device_connect/close`, query path (`amdvgpu_query_info`), VA manager APIs, Mesa hash/mutex utilities, DRM device-name helpers.
- **Integration role**: Entry/exit point for creating the runtime object consumed by all other virtio AMDGPU modules.
- **Risks / caveats**:
  - Teardown loops mutate structures while iterating (BO/context cleanup); correctness depends on hash iteration macros tolerating removal via called helpers.
  - `assert`-based assumptions on query success/ring bounds can hard-abort debug builds.
  - Device identity via DRM primary name string compare may have corner cases with unusual node naming.
- **Study notes**:
  - Understand lifecycle first: initialize → shared reuse → reference drop teardown.
  - Ring mapping logic is critical for CS submit correctness downstream.

### `sources/graphics/mesa/src/amd/common/virtio/amdgpu_virtio_private.h`
- **Purpose**: Internal shared definitions for device/context/BO objects and request wrapper behavior.
- **Important symbols/configuration**:
  - `struct amdvgpu_device`: vdrm device, BO table, ring mapping, VA manager, context table, debug/runtime flags.
  - `struct amdvgpu_context`: `host_context_id` + per-ring monotonic `ring_next_seqno`.
  - `struct amdvgpu_bo`: object wrapper and host blob link.
  - `update_references(...)`: generic refcount transition helper.
  - `vdrm_send_req_wrapper(...)`: applies `sync_cmd` override and returns host error only when sync.
- **Dependencies**:
  - Mesa hash/mutex/atomics, virtio vdrm headers, protocol header, AMD family constants.
- **Integration role**: Central contract between implementation units (`*_device.c`, `*_bo.c`, `amdgpu_virtio.c`).
- **Risks / caveats**:
  - Comments indicate strict ordering/context assumptions across virtio rings and contexts; violations could break sequencing guarantees.
  - Typo-level issues in comments (`monotically`, `contextx`) are harmless but hint this is actively evolving code.
- **Study notes**:
  - Keep this header open while reading C files; most cross-file invariants are documented here.

### `sources/graphics/mesa/src/amd/common/virtio/amdgpu_virtio_proto.h`
- **Purpose**: Wire protocol definition for guest↔host AMDGPU custom commands over vdrm context commands.
- **Important symbols/configuration**:
  - `enum amdgpu_ccmd`: command IDs (`QUERY_INFO`, `GEM_NEW`, `BO_VA_OP`, `CS_SUBMIT`, etc.).
  - `AMDGPU_CCMD(...)` macro for request header creation.
  - Request/response structs for each command, plus `amdgpu_ccmd_rsp { base, ret }`.
  - `AMDGPU_STATIC_ASSERT_SIZE` and `#pragma GCC diagnostic error "-Wpadded"` enforce stable packed-ish ABI (8-byte multiple, bounded alignment).
  - `struct amdvgpu_shmem`: shared-memory async error counter + heap info blocks.
- **Dependencies**:
  - AMDGPU DRM UAPI types and vdrm base structs/macros (`DEFINE_CAST`).
- **Integration role**: ABI source of truth consumed by guest implementation and host-side decoder; correctness here is foundational.
- **Risks / caveats**:
  - Any field/order/alignment change is protocol-breaking; static asserts reduce but do not eliminate cross-compiler/arch hazards.
  - `CS_SUBMIT` payload is variable and descriptor-driven; parser/serializer must stay exactly in sync.
- **Study notes**:
  - Treat as protocol spec: verify each sender function populates exactly these fields.
  - Pay special attention to 32/64-bit compatibility padding comments in BO query response layout.

