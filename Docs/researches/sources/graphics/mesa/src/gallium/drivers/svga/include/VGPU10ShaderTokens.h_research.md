# Research: sources/graphics/mesa/src/gallium/drivers/svga/include/VGPU10ShaderTokens.h

Source group: `group-021148-99443205339a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/svga/include/README`
- **Purpose:** Declares this include directory as mostly auto-generated protocol/header material.
- **Important symbols/config:** Process rule: only `vmw_surf_defs.h` and `vm_basic_types.h` are hand-written; others are generated.
- **Dependencies:** Build/update tooling outside this snippet generates most headers.
- **Integration role:** Governance file that tells contributors where manual edits are allowed.
- **Risks:** Manual edits to generated files will be overwritten on next sync/update.
- **Study notes:** Treat generated headers as interface specs; put fixes in source descriptors/generators, not generated outputs.

### `.../VGPU10ShaderTokens.h`
- **Purpose:** Defines VGPU10/11 shader bytecode token format (program header, opcodes, operands, extended tokens).
- **Important symbols/config:** `VGPU10_OPCODE_TYPE`, `VGPU10OpcodeToken0/1`, `VGPU10OperandToken0/1`, resource/interpolation/tessellation enums, hard limits (`VGPU10_MAX_*`, `VGPU11_MAX_*`).
- **Dependencies:** `vm_basic_types.h` for fixed-width integer aliases.
- **Integration role:** Core ABI between Mesa SVGA shader translation/emission and VMware virtual GPU command consumer.
- **Risks:** Bitfield layout/packing assumptions; numeric enum stability is critical; extending opcodes without synchronized host support breaks compatibility.
- **Study notes:** Read as a wire-format schema, not just C enums; verify instruction/operand token decoding paths against these exact bit definitions.

### `.../svga3d_cmd.h`
- **Purpose:** Defines SVGA3D FIFO command IDs and payload structs for legacy, GB object, and DX-era command streams.
- **Important symbols/config:** `SVGAFifo3dCmdId`, `SVGA3dCmdHeader`, large family of `SVGA3dCmd*` packed structs, OTable entry structs, command ID ranges (`_BASE`, `_DX_MIN/_DX_MAX`).
- **Dependencies:** `svga3d_limits.h`, `svga3d_types.h`, `svga_reg.h`.
- **Integration role:** Primary command ABI used by guest driver to submit 3D work to virtual hardware.
- **Risks:** `#pragma pack(push,1)` and exact struct sizing are mandatory; `DEAD`/`RESERVED` IDs preserve numbering and must not be reused casually; variable-length command tails require strict size accounting.
- **Study notes:** Trace lifecycle by object type (surface/context/shader/query) and by pipeline generation (legacy vs GB vs DX).

### `.../svga3d_devcaps.h`
- **Purpose:** Enumerates device capability indices and capability result representation.
- **Important symbols/config:** `SVGA3D_DEVCAP_*` index constants (including DX format support indices), `SVGA3dDevCapResult`, HW version macros/enums.
- **Dependencies:** `svga3d_types.h`.
- **Integration role:** Capability negotiation contract used to gate features/formats at runtime.
- **Risks:** Sparse/dead indices must remain stable; mismatched index interpretation causes false feature enablement.
- **Study notes:** Group caps by domain (shader level, limits, format flags, multisample, SM4/SM5/GL43) when auditing feature probing.

### `.../svga3d_dx.h`
- **Purpose:** DX10/11-focused SVGA3D command/state definitions (resource views, pipeline state objects, draw/dispatch, COTables).
- **Important symbols/config:** DX limits (`SVGA3D_DX_MAX_*`), ID typedefs (`SVGA3d*Id`), command structs (`SVGA3dCmdDX*`), COTable entry structs (`SVGACOTableDX*`), context MOB layouts (`SVGADXContextMobFormat`).
- **Dependencies:** `svga3d_limits.h`, `svga3d_types.h`, `svga_reg.h`.
- **Integration role:** Encodes modern pipeline object model and state binding for virtual DX backend.
- **Risks:** Many commands are variable-length with trailing arrays; versioned variants (`_v2`) must match capability level; packed context layouts are brittle ABI surfaces.
- **Study notes:** Follow by pipeline stage: IA -> shaders/resources -> raster/output -> UAV/compute -> query/synchronization.

### `.../svga3d_limits.h`
- **Purpose:** Central numeric limits for SVGA3D resources/shaders/arrays/samples.
- **Important symbols/config:** `SVGA3D_HB_MAX_*`, `SVGA3D_DX11_1_MAX_UAVIEWS`, `SVGA3D_MAX_SHADER_MEMORY_BYTES`, `SVGA3D_MAX_SURFACE_ARRAYSIZE`, `SVGA3D_MAX_SAMPLES`.
- **Dependencies:** Macro utilities from base types (`MBYTES_2_BYTES`).
- **Integration role:** Shared constants used by validation, allocation sizing, and protocol bounds.
- **Risks:** Divergence from host-side limits causes either rejection or overflow/overcommit behavior.
- **Study notes:** Compare with runtime devcaps; compile-time limits are upper framework constraints, not always guaranteed availability.

### `.../svga3d_reg.h`
- **Purpose:** Aggregator header for SVGA3D subsystem definitions.
- **Important symbols/config:** Includes `svga3d_cmd.h`, `svga3d_devcaps.h`, `svga3d_dx.h`, `svga3d_limits.h`, `svga3d_types.h`.
- **Dependencies:** `svga_reg.h` plus all SVGA3D subheaders.
- **Integration role:** Single include point for 3D virtual hardware protocol consumers.
- **Risks:** Heavy include fan-in; can hide dependency boundaries.
- **Study notes:** Use for convenience in implementation files; use granular headers for isolated library/API boundaries.

### `.../svga3d_shaderdefs.h`
- **Purpose:** Legacy SVGA3D (pre-DX10 style) shader bytecode format and instruction token definitions.
- **Important symbols/config:** shader versions (`SVGA3D_VS_*`, `SVGA3D_PS_*`), opcode enum `SVGA3dShaderOpCodeType`, register/token structs (`SVGA3dShaderInstToken`, `...DestToken`, `...SrcToken`), limits (`SVGA3D_*REG_MAX`).
- **Dependencies:** `svga3d_types.h`.
- **Integration role:** Supports legacy shader parsing/emission paths.
- **Risks:** Bitfields and opcode numeric stability are ABI-critical; mixing with VGPU10 token model can cause semantic confusion.
- **Study notes:** Distinguish clearly from `VGPU10ShaderTokens.h` (different IR/token regime).

### `.../svga3d_surfacedefs.h`
- **Purpose:** Per-format surface metadata table (block geometry, bytes, channel layout, descriptors).
- **Important symbols/config:** `SVGA3dBlockDesc` flags/composites, `SVGA3dSurfaceDesc`, global table `g_SVGA3dSurfaceDescs[SVGA3D_FORMAT_MAX]`.
- **Dependencies:** `stdint.h`, `svga3d_types.h`.
- **Integration role:** Canonical format layout database used by size/pitch/offset helpers and format validation.
- **Risks:** Table index must stay aligned with `SVGA3dSurfaceFormat` enum order; wrong entries corrupt memory calculations.
- **Study notes:** Check planar/compressed formats carefully (`NV12`, `YV12`, `BC*`) due to nontrivial block/pitch semantics.

### `.../svga3d_types.h`
- **Purpose:** Foundational SVGA3D enums, flags, structs, and ID/type system for resources, states, formats, queries, and object tables.
- **Important symbols/config:** `SVGA3dSurfaceFormat`, `SVGA3D_SURFACE_*` flag bitmasks/disallowed masks, render/texture/state enums, object table enums (`SVGAOTableType`, `SVGACOTableType`), query result structs.
- **Dependencies:** `vm_basic_types.h`.
- **Integration role:** Base vocabulary shared by all SVGA3D command and capability headers.
- **Risks:** Extremely broad ABI surface; accidental renumbering or flag mutation has cross-module impact; bitmask policy constants encode hidden validation rules.
- **Study notes:** Treat as protocol schema reference; track “DX only”, “staging”, and “disallowed mask” groups for correctness checks.

### `.../svga_escape.h`
- **Purpose:** Vendor-specific escape namespace and fullscreen-hint payload for SVGA escape command channel.
- **Important symbols/config:** `SVGA_ESCAPE_NSID_VMWARE`, `SVGA_ESCAPE_VMWARE_HINT_FULLSCREEN`, `SVGAEscapeHintFullscreen`.
- **Dependencies:** Fixed-width types via shared includes chain.
- **Integration role:** Side-channel control messages not covered by standard FIFO ops.
- **Risks:** Escape payload parsing is loosely typed and version-sensitive; wrong namespace/command can be ignored or misinterpreted.
- **Study notes:** Keep escape usage tightly scoped; verify host support before relying on behavior.

### `.../svga_overlay.h`
- **Purpose:** Video overlay definitions and escape command payloads for setting/flushing overlay registers.
- **Important symbols/config:** FOURCC constants, `SVGAOverlayFormat`, escape command IDs (`...VIDEO_SET_REGS`, `...VIDEO_FLUSH`), `SVGAFifoEscapeCmdVideo*` structs.
- **Dependencies:** `svga_reg.h`.
- **Integration role:** Bridges overlay/video control into SVGA escape/FIFO transport.
- **Risks:** Register arrays are variable-length in some structs (`items[1]` idiom); format mismatch or reg misuse breaks overlay output.
- **Study notes:** Map overlay register IDs to `SVGA_VIDEO_*` definitions in `svga_reg.h` during debugging.

### `.../svga_reg.h`
- **Purpose:** Core VMware SVGA II virtual device register map, FIFO command protocol, capability bits, memory/cursor/screen objects.
- **Important symbols/config:** register indices (`SVGA_REG_*`), FIFO registers (`SVGA_FIFO_*`), caps (`SVGA_CAP_*`, `SVGA_CAP2_*`), FIFO command IDs (`SVGAFifoCmdId`), guest memory structs, command buffer header (`SVGACBHeader`).
- **Dependencies:** `vm_basic_types.h`.
- **Integration role:** Lowest-level guest/virtual-device ABI underpinning both 2D and 3D command paths.
- **Risks:** Any packing/size mismatch is fatal at runtime; capability gating must be correct before issuing advanced commands; many limits are hard contractual bounds.
- **Study notes:** Start protocol tracing from `SVGA_REG_CAPABILITIES` and FIFO base regs, then map command IDs to payload structs.

### `.../vm_basic_types.h`
- **Purpose:** Hand-written foundational type aliases/macros used by generated SVGA headers.
- **Important symbols/config:** typedefs (`uint32`, `int32`, `PA`, `PPN*`), limits (`MAX_UINT*`), conversion macros (`MBYTES_2_BYTES`), `INLINE`.
- **Dependencies:** `<stdbool.h>`, `<stdint.h>`.
- **Integration role:** Normalizes primitive types expected by protocol headers across compilers.
- **Risks:** Any alias change ripples through all protocol structs/bitfields; macro semantics must stay stable.
- **Study notes:** This is one of the explicitly non-generated “glue” files from README.

### `.../vmw_surf_defs.h`
- **Purpose:** Hand-written utility helpers for surface format lookup and size/offset math based on `svga3d_surfacedefs`.
- **Important symbols/config:** `vmw_surf_get_desc`, `vmw_surf_get_mip_size`, `vmw_surf_get_image_buffer_size`, `vmw_surf_get_serialized_size(_extended)`, `vmw_surf_get_image_offset`, `vmw_surf_get_pixel_offset`, overflow helpers `clamped_umul32`/`clamped_uadd32`.
- **Dependencies:** `util/macros.h`, `svga3d_surfacedefs.h`, `svga3d_types.h`.
- **Integration role:** Safe-ish sizing/offset calculations used by resource allocation, upload layout, and serialization paths.
- **Risks:** Some accumulators are 32-bit in loops (`mipChainBytes`, `offset`) and can still wrap despite local clamping in other helpers; correctness depends on descriptor table integrity.
- **Study notes:** Prefer these helpers over ad-hoc math; verify planar format branches and multisample multiplication paths in callers.

