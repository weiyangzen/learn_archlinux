# Research: sources/graphics/mesa/src/amd/vpelib/inc/vpe_hw_types.h

Source group: `group-020747-5a433fb746a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vpelib/inc/vpe_hw_types.h`

**Purpose**
- Defines low-level hardware-facing data types for VPE jobs: addresses, geometry, format enums, swizzle modes, scaling taps, and 3DLUT alignment.
- Explicitly enforces HW/logic separation (`do *not* add any types which are *not* used for HW programming`).

**Important symbols / configuration**
- `union large_integer` and `PHYSICAL_ADDRESS_LOC`: 64-bit address/value carrier split into hi/lo parts.
- `struct vpe_plane_address` + `enum vpe_plane_addr_type`: address layouts for graphics, semiplanar video, and 3-planar surfaces.
- Geometry primitives: `vpe_size`, `vpe_rect`, `vpe_plane_size`.
- Compression metadata: `vpe_plane_dcc_param` for DCC control and meta pitch/block settings.
- Core format/surface enums: `vpe_surface_pixel_format`, `vpe_swizzle_mode_values`.
- Orientation/memory traversal enums: `vpe_rotation_angle`, `vpe_mirror`, `vpe_scan_direction`.
- Scaling and LUT controls: `vpe_scaling_taps`, `vpe_3dlut_mem_align`.

**Dependencies**
- Standard headers only (`stdint.h`, `stddef.h`, `stdbool.h`).
- Provides foundational types consumed by higher API headers (`vpe_types.h`).

**Integration role**
- Acts as ABI-critical schema for command/input descriptors that must map to hardware programming expectations.
- Serves as canonical enum space for format and swizzle validation elsewhere.

**Risks**
- Union/bit-layout assumptions can be fragile across ABI/compiler differences if packing/alignment changes.
- Typo/semantic drift in large enums (formats/swizzles) can break mapping logic.
- Wrong `type` selection in `vpe_plane_address` can silently misinterpret union members.

**Study notes**
- Track enum ranges (`*_BEGIN`, `*_END`, `*_INVALID`) since many checks likely rely on contiguous numeric domains.
- Pay attention to DCC fields and planar/semi-planar address expectations; these are common support-check failure points.

---

## `sources/graphics/mesa/src/amd/vpelib/inc/vpe_types.h`

**Purpose**
- Main public type system for VPE library API: status codes, capabilities, callbacks, debug knobs, stream/build descriptors, LUT/tonemap/HDR/keying/histogram structures.

**Important symbols / configuration**
- Status and feature negotiation: `enum vpe_status`, `struct vpe_caps`, `struct vpe_check_support_funcs`.
- Capability granularity:
  - Plane/pixel support: `vpe_plane_caps`, `vpe_pixel_format_support`.
  - Color pipeline: `dpp_color_caps`, `mpc_color_caps`, `vpe_lut_caps`.
  - DCC capability query types: `vpe_dcc_surface_param`, `vpe_surface_dcc_cap`.
- Runtime integration hooks: `vpe_callback_funcs` (`log`, `sys_event`, `zalloc`, `free`).
- Debug control surface: `vpe_debug_options`, including flag-mask + value pattern.
- Job description core:
  - Surface/scaling/color: `vpe_surface_info`, `vpe_scaling_info`, `vpe_color_space`.
  - Per-stream workload: `vpe_stream`.
  - Whole build request: `vpe_build_param`.
  - Buffer contracts: `vpe_bufs_req`, `vpe_buf`, `vpe_build_bufs`.
- Version/IP binding objects: `struct vpe`, `struct vpe_engine`.
- Key constants: `MAX_NB_POLYPHASE_COEFFS`, `VPE_FROD_MAX_STAGE`.

**Dependencies**
- Includes C std headers and `vpe_hw_types.h`.
- Supplies types used directly by API entry points in `vpelib.h`.

**Integration role**
- This is the contract boundary between client code (driver/runtime) and VPE command generation.
- `vpe_check_support_funcs` function pointers expose chip/format-conditional behavior behind stable structs.
- `vpe_stream` and `vpe_build_param` encode almost all functional paths (scaling, blending, LUT, keying, histogram, FROD, predication, collaboration mode).

**Risks**
- Large bitfield-heavy structs are easy to misuse (flag says “honor value” vs actual value field).
- Many mutually constrained features (e.g., geometric scaling constraints, background-replacement stream ordering, keying exclusivity) are documented but not type-enforced.
- Multiple legacy/new LUT capability fields coexist; callers can misread precedence.
- Numerous typos/inconsistent comments suggest doc drift risk; rely on implementation behavior, not comments alone.

**Study notes**
- Build a mental model around call sequence: fill `vpe_build_param` -> `vpe_check_support` -> allocate `vpe_build_bufs` -> build commands.
- For debugging failures, map returned `vpe_status` to specific descriptor regions (format/cs/scale/dcc/keying/hist/frod).
- Review BKGR/alpha-combine stream offset rules carefully; ordering is critical and explicitly encoded.

---

## `sources/graphics/mesa/src/amd/vpelib/inc/vpe_version.h`

**Purpose**
- Central macro definitions for VPE API versioning and VPE HW version encoding/decoding.

**Important symbols / configuration**
- API version constants: `VPELIB_API_VERSION_MAJOR`, `VPELIB_API_VERSION_MINOR`.
- API version extraction masks/shifts: `VPELIB_GET_API_MAJOR`, `VPELIB_GET_API_MINOR`.
- HW version packing/unpacking: `VPE_VERSION`, `VPE_VERSION_MAJ`, `VPE_VERSION_MIN`, `VPE_VERSION_REV`.
- Compatibility helpers for specific silicon revisions: `VPE_VERSION_6_1_0`, `VPE_VERSION_6_1_1`.

**Dependencies**
- No external includes required beyond C/C++ guards.

**Integration role**
- Used by init/engine creation and compatibility gating code to branch on API/HW revision behavior.

**Risks**
- Macro-only version logic is error-prone if callers mix API version format with HW version format.
- Special-case macros for 6.1.x revisions imply potential patch-level behavior forks that can accumulate technical debt.

**Study notes**
- Distinguish two version domains: API (`major/minor`, 16-bit fields) vs HW (`major/minor/rev`, 8-bit minor/rev packing).
- Audit call sites for consistent use of the correct extractor macros.

---

## `sources/graphics/mesa/src/amd/vpelib/inc/vpelib.h`

**Purpose**
- Public API surface of VPE library: lifecycle, support query, command building, utility command emitters, and engine object management.

**Important symbols / configuration**
- Lifecycle: `vpe_create`, `vpe_destroy`.
- Feasibility + memory sizing: `vpe_check_support`.
- Command builders: `vpe_build_commands`, `vpe_build_noops`, `vpe_build_timestamp`, `vpe_build_resolve_query`.
- Scaling helper: `vpe_get_optimal_num_of_taps`.
- Engine-level lifecycle: `vpe_create_engine`, `vpe_destroy_engine`.

**Dependencies**
- Includes `vpe_types.h` and `vpe_version.h`; all public API parameters are defined there.

**Integration role**
- Entry point layer for clients: initialize with callbacks/debug/version info, validate a job, allocate required buffers, then emit GPU command streams.
- Separates full `vpe` instance lifecycle from reusable `vpe_engine` construction path.

**Risks**
- API requires strict precondition ordering (`vpe_check_support` before `vpe_build_commands`); misuse can produce undefined/unsupported output.
- Buffer sizing contract is bidirectional (size=0 probe vs actual build), which is powerful but easy to implement incorrectly on caller side.
- Mix of instance-based and raw buffer utility builders increases chance of inconsistent command stream assembly if caller sequencing is wrong.

**Study notes**
- Focus on end-to-end caller flow and ownership semantics (`vpe_destroy`/`vpe_destroy_engine` expect pointer-to-pointer).
- Validate how `vpe_build_bufs` “next write address / filled size” semantics are consumed by upstream command submission code.

