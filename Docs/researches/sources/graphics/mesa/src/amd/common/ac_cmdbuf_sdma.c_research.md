# Research: sources/graphics/mesa/src/amd/common/ac_cmdbuf_sdma.c

Source group: `group-020695-0a2b7be52950`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/.clang-format`
- **Purpose:** Local formatting policy reference for `src/amd/common`; currently not auto-enforced (`DisableFormat` commented out).
- **Important config:** Inherits parent style, `ColumnLimit: 100`, aligned operands/comments, template spacing preference.
- **Dependencies/role:** Affects contributor/editor tooling and potential `clang-format` runs.
- **Risks:** If enabled later, large formatting churn in low-level register code can hide semantic diffs.
- **Study notes:** Treat as style intent, not active policy, unless repo hooks explicitly enable it.

## `sources/graphics/mesa/src/amd/common/ac_binary.c`
- **Purpose:** Parses AMD shader binary config blobs and computes safe binary size alignment for instruction prefetch behavior.
- **Important symbols/config:** `ac_parse_shader_binary_config`, `ac_align_shader_binary_for_prefetch`, `SPILLED_SGPRS/VGPRS`, many `R_*`/`G_*` register field decoders.
- **Dependencies:** `ac_binary.h`, `ac_gpu_info.h`, `sid.h`, `util/u_math.h`.
- **Integration role:** Converts compiler-emitted config records into `ac_shader_config` used by shader upload/dispatch setup.
- **Risks:** Assumes `nbytes` is valid 8-byte records; unknown regs only warn once; generation-dependent scratch and VGPR granularity logic is easy to regress.
- **Study notes:** Track how wave size and `wave64_vgpr_alloc_granularity` influence VGPR counts; denormal policy is intentionally forced post-parse.

## `sources/graphics/mesa/src/amd/common/ac_binary.h`
- **Purpose:** Public interface and data model for shader binary config parsing/alignment.
- **Important symbols:** `struct ac_shader_config`, parser/alignment function declarations.
- **Dependencies:** Forward-declared `radeon_info`, `ac_compiler_info`.
- **Integration role:** Shared contract between compiler output handling and command submission setup.
- **Risks:** Struct fields are hardware-facing; changing semantics/order can silently break downstream assumptions.
- **Study notes:** `num_shared_vgprs`, `scratch_bytes_per_wave`, and `rsrc*` mirror hardware register interpretation.

## `sources/graphics/mesa/src/amd/common/ac_cmdbuf.c`
- **Purpose:** Builds compute/graphics preamble PM4 state and initializes tracked-register defaults.
- **Important symbols/config:** `ac_init_compute_preamble_state`, `ac_init_graphics_preamble_state`, `ac_init_tracked_regs`, generation-specific init helpers (`gfx6/gfx10/gfx12/cdna_*`).
- **Dependencies:** `ac_cmdbuf.h`, `ac_pm4.h`, `ac_shader_util.h`, `sid.h`, `radeon_info`.
- **Integration role:** Central baseline register programming before draws/dispatches; avoids undefined HW state and minimizes per-draw overhead.
- **Risks:** Heavy ASIC branching and hardcoded tuning constants; wrong defaults can cause hangs, corruption, or major perf loss.
- **Study notes:** Separate “CLEAR_STATE-trust” vs “explicitly set” paths are critical; cache policy and binning controls are key perf levers.

## `sources/graphics/mesa/src/amd/common/ac_cmdbuf.h`
- **Purpose:** Core command-buffer helper macros/types for register packet emission, tracked-state optimization, and GFX11/12 packet forms.
- **Important symbols:** `ac_cmdbuf_begin/end/emit`, `ac_cmdbuf_set_*_reg*`, tracked enum `ac_tracked_reg`, `struct ac_tracked_regs`, GFX11 packed and GFX12 pairs helpers.
- **Dependencies:** `ac_cmdbuf_base.h`, `ac_pm4.h`, `sid.h`, `util/bitset.h`.
- **Integration role:** Foundational low-level API used across CP/SDMA and driver backends to serialize PM4 safely and compactly.
- **Risks:** Macro-heavy code is fragile; one typo can become silent state bugs. Notably `ac_cmdbuf_opt_set_ctx_reg3` references `__tracked_regs` (suspicious identifier mismatch).
- **Study notes:** Understand register class boundaries (`CONFIG/UCONFIG/CONTEXT/SH`) and generation packet differences before modifying macros.

## `sources/graphics/mesa/src/amd/common/ac_cmdbuf_base.h`
- **Purpose:** Minimal shared command buffer struct definition.
- **Important symbols:** `struct ac_cmdbuf` (`cdw`, `max_dw`, `reserved_dw`, `buf`, `context_roll`).
- **Dependencies:** standard integer/bool headers only.
- **Integration role:** Common storage contract used by emission macros and packet builders.
- **Risks:** Any layout change impacts all macro-based writers.
- **Study notes:** `context_roll` is state-tracking metadata, not command data.

## `sources/graphics/mesa/src/amd/common/ac_cmdbuf_cp.c`
- **Purpose:** Emits CP (command processor) packet sequences for synchronization, memory ops, predication, ring setup, scratch, and control events.
- **Important symbols:** `ac_emit_cp_*` family (indirect buffer, acquire/release mem, PWS sync, copy/atomic/write/wait, ring programming).
- **Dependencies:** `ac_cmdbuf.h`, `ac_cmdbuf_cp.h`, `ac_gpu_info.h`, `ac_shader_util.h`, `amd_family.h`, `sid.h`.
- **Integration role:** Backend-agnostic packet constructors used by graphics/compute queue submission paths.
- **Risks:** ASIC-specific workarounds (e.g., GFX7/GFX9/GFX12 quirks) are correctness-critical; wrong event/stage/gcr combinations can deadlock or mis-sync.
- **Study notes:** PWS acquire/release semantics are subtle; track event type groups (TS/PS_DONE/CS_DONE) and per-generation encoding differences carefully.

## `sources/graphics/mesa/src/amd/common/ac_cmdbuf_cp.h`
- **Purpose:** Public declarations for CP packet emission utilities and flag enums.
- **Important symbols:** `enum ac_cp_indirect_buffer_flags`, `enum ac_cp_copy_data_flags`, all `ac_emit_cp_*` prototypes.
- **Dependencies:** `amd_family.h`, `util/macros.h`, forward declarations.
- **Integration role:** Interface boundary for users that need CP command stream construction without pulling implementation details.
- **Risks:** Prototype/enum drift from `.c` can break ABI within Mesa components.
- **Study notes:** Distinguish “head-only” helpers (e.g., write_data_head) from full emitters.

## `sources/graphics/mesa/src/amd/common/ac_cmdbuf_sdma.c`
- **Purpose:** Emits SDMA command packets for fences, polling, timestamping, fills, and linear/tiled copy paths including metadata-aware DCC/HTILE handling.
- **Important symbols:** `ac_emit_sdma_*`, helper metadata builders (`ac_sdma5_get_metadata_config`, `ac_sdma7_get_metadata_config`), tiled info/header helpers.
- **Dependencies:** `ac_cmdbuf.h`, `ac_cmdbuf_sdma.h`, `ac_formats.h`, `ac_surface.h`, `sid.h`, `util/u_math.h`.
- **Integration role:** DMA engine path for async copies/clears and layout transitions outside graphics pipelines.
- **Risks:** Packet limits, pitch alignment, and compression mode constraints vary by SDMA version; incorrect metadata config can corrupt surfaces.
- **Study notes:** Follow version gates (`SDMA_2_0`…`7_0`) first; then verify DCC directionality rules (`detile`, compressed src/dst combinations).

## `sources/graphics/mesa/src/amd/common/ac_cmdbuf_sdma.h`
- **Purpose:** SDMA-facing API and transfer surface descriptor struct.
- **Important symbols:** `struct ac_sdma_surf` (linear+tiled unioned fields), `ac_emit_sdma_*` prototypes.
- **Dependencies:** `util/format/u_formats.h`, `enum sdma_version`, `radeon_info`.
- **Integration role:** Shared state contract for callers preparing SDMA copies across surface layouts.
- **Risks:** `ac_sdma_surf` packs many mode-specific fields; invalid combinations are easy to pass if not validated by caller.
- **Study notes:** `is_compressed`, `meta_va`, `first_level/num_levels`, and `surf_type` are key for tiled metadata-capable packets.

## `sources/graphics/mesa/src/amd/common/ac_debug.c`
- **Purpose:** Debug tooling: register-name lookup, VM fault detection from `dmesg`, UMR wave dump capture/parsing, fault status printing, descriptor dumps.
- **Important symbols:** `ac_find_register`, `ac_vm_fault_occurred`, `ac_get_wave_info`, `ac_print_gpuvm_fault_status`, `ac_dump_texture_descriptor`.
- **Dependencies:** `ac_debug.h`, `sid.h`, `sid_tables.h`, `util/u_string.h`, libc process I/O (`popen`, `open_memstream`).
- **Integration role:** Diagnostics path used for GPU fault triage and command stream/wavefront analysis.
- **Risks:** Parsing shell output (`dmesg`, `umr`) is brittle across tool/kernel format changes; Linux-only behavior under `#ifndef _WIN32`.
- **Study notes:** Wave parsing relies on “Main Registers” framing and register-name matching; keep in sync with UMR output conventions.

## `sources/graphics/mesa/src/amd/common/ac_debug.h`
- **Purpose:** Debug API contracts, shared structs for wave/IB parsing, and trace-point helpers.
- **Important symbols:** trace macros (`AC_ENCODE_TRACE_POINT`…), `AC_MAX_WAVES_PER_CHIP`, `struct ac_wave_info`, `struct ac_ib_parser`, callback typedefs.
- **Dependencies:** `amd_family.h`, `ac_gpu_info.h`, std headers.
- **Integration role:** Public header consumed by IB parsers, debugging tools, and fault analysis utilities.
- **Risks:** Parser struct is stateful and externally populated; incorrect field setup leads to misleading diagnostics.
- **Study notes:** `ac_ib_parser` separates user-provided and internal fields; maintain this contract for tooling compatibility.

## `sources/graphics/mesa/src/amd/common/ac_descriptors.c`
- **Purpose:** Constructs and mutates GPU resource descriptors (sampler, texture, fmask, buffer, DS/CB surfaces, HiZ) across GFX6–GFX12.
- **Important symbols/config:** `ac_build_*_descriptor`, `ac_set_mutable_*`, `ac_init_*_surface`, format/tiling/compression translation logic, clear/compression behavior fields.
- **Dependencies:** `ac_descriptors.h`, `ac_gpu_info.h`, `ac_formats.h`, `ac_surface.h`, `gfx10_format_table.h`, `amdgfxregs.h`, util format/math helpers.
- **Integration role:** Core bridge from Mesa image/buffer/surface metadata to hardware descriptor bitfields and render target/depth state packets.
- **Risks:** Extremely generation- and format-sensitive; mistakes in DCC/HTILE/FM‌ASK/metadata programming can cause corruption, hangs, or subtle rendering bugs.
- **Study notes:** Separate immutable descriptor templates from mutable VA/metadata fields; pay attention to special cases (custom pitch, tc-compatible paths, upgraded depth, nbc views).

## `sources/graphics/mesa/src/amd/common/ac_descriptors.h`
- **Purpose:** Descriptor-related constants, clear-code definitions, HTILE encodings, and all state structs/prototypes used by `ac_descriptors.c`.
- **Important symbols:** DCC/CMASK/FM‌ASK enums/macros, `ac_htile_dword` union helpers, `ac_*_state` and `ac_*_surface` structs, descriptor builder APIs.
- **Dependencies:** `ac_gpu_info.h`, `ac_surface.h`.
- **Integration role:** Main type/ABI contract between higher-level drivers and descriptor emission logic.
- **Risks:** Bitfield-heavy structs/macros encode hardware contracts; changes require strict cross-generation validation.
- **Study notes:** Clear value macros document compression semantics well; use them as canonical reference when auditing fast-clear/decompress transitions.

## `sources/graphics/mesa/src/amd/common/ac_drm_fourcc.h`
- **Purpose:** Provides DRM format modifier definitions, especially AMD tiling/DCC fields; includes Windows fallback definitions when kernel DRM headers are unavailable.
- **Important symbols:** `fourcc_mod_code`, `AMD_FMT_MOD_*` shifts/masks, `AMD_FMT_MOD_SET/GET`, tile-version/tile-mode constants.
- **Dependencies:** On non-Windows includes `drm-uapi/drm_fourcc.h`; Windows defines compatible subset locally.
- **Integration role:** Shared modifier encoding/decoding for buffer sharing/interoperability (e.g., dma-buf metadata paths).
- **Risks:** Divergence between local Win32 fallback and upstream DRM definitions can break cross-platform modifier interoperability.
- **Study notes:** Keep an eye on new tile versions and DCC fields; this header is protocol-facing, not just internal bookkeeping.

