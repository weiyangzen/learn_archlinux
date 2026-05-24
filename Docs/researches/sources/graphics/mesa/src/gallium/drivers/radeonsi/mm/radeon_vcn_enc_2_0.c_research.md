# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn_enc_2_0.c

Source group: `group-021132-db2ab123c8da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn_enc.h`
- **Purpose:** Core public/internal interface for radeonsi VCN encode path: command-stream write macros, encoder state structs, per-codec picture state, and function declarations for VCN generations 1.2–5.0.
- **Important symbols/config:** `RADEON_ENC_BEGIN/CS/END` build IB packets and track `total_task_size`; `struct radeon_encoder` is the central vtable+state object; `struct radeon_enc_pic` aggregates H.264/HEVC/AV1 params and firmware command payload structs; `DPB_LEGACY` vs `DPB_TIER_2` controls DPB layout path.
- **Dependencies:** `ac_vcn(_enc).h` firmware ABI structs/constants, Gallium video types (`pipe/p_video_codec.h`), radeon bitstream helpers, winsys buffer/surface types.
- **Integration role:** Contract point between codec setup logic (`si_video*`) and versioned command emitters (`radeon_vcn_enc_*.c`); shared utilities for SPS/PPS/VPS/OBU/header generation and AV1 tile math.
- **Risks:** Heavy macro-based packet writing is error-prone (ordering/size accounting); many unions and codec-specific fields can be misused if profile routing is wrong; address swapping and buffer relocation handling are subtle.
- **Study notes:** Track lifecycle via function pointers in `struct radeon_encoder` (`begin/encode/destroy` + per-command emit hooks); map each hook to version files to understand ABI drift.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn_enc_1_2.c`
- **Purpose:** Baseline VCN 1.2 encoder command emitter and control flow for H.264/HEVC.
- **Important symbols/config:** `RENCODE_FW_INTERFACE_MINOR_VERSION 9`; `begin/encode/destroy` orchestrate command sequence; detailed H.264/HEVC slice header template construction (`instruction[]`, `num_bits[]`); chooses `rc_per_pic` vs `rc_per_pic_ex`.
- **Dependencies:** Shared encoder state/macros from header, radeon bitstream writer, Gallium profile reduction (`u_reduce_video_profile`), `si_screen` capability versioning.
- **Integration role:** First concrete vtable fill (`radeon_enc_1_2_init`) used as base for later versions; emits session/task/init/RC/context/bitstream/feedback packets and codec headers.
- **Risks:** Firmware-template header encoding is delicate (bit-count sync, instruction ordering, padding size); duplicate `slice_control` calls in `encode()` require understanding intent; warns about obsolete RC path on old firmware.
- **Study notes:** Read `encode()` top-to-bottom as the canonical packet order, then compare later versions as incremental overrides.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn_enc_2_0.c`
- **Purpose:** Incremental VCN 2.0 overrides over 1.2 for newer ABI fields and color-format controls.
- **Important symbols/config:** `RENCODE_FW_INTERFACE_MINOR_VERSION 20`; adds `vbaq_strength` in quality params; adds input/output format packets; HEVC loop filter adds `disable_sao`; context packet gains RGB pre-encode offsets.
- **Dependencies:** Builds on `radeon_enc_1_2_init`; profile checks for HEVC-specific overrides.
- **Integration role:** Minimal delta layer that updates vtable function pointers and interface version.
- **Risks:** Small ABI changes can silently break if wrong version selected; ref swizzle mode depends on bit depth and must match surface layout.
- **Study notes:** Treat as “patch set” over 1.2: list overridden hooks to quickly see behavioral changes.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn_enc_3_0.c`
- **Purpose:** VCN 3.0 updates for session/spec-misc/context and richer codec parameter emission.
- **Important symbols/config:** `RENCODE_FW_INTERFACE_MINOR_VERSION 30`; `session_info` changes last dword semantics; H.264 spec misc adds B-picture and weighted bipred fields; HEVC spec misc adds transform skip; RC per-pic-ex adds `qvbr_quality_level`; session init adds `slice_output_enabled`.
- **Dependencies:** Starts from 2.0 init and overrides selectively; depends on profile routing.
- **Integration role:** Extends H.264 encode params payload depth and adjusts context layout (colloc buffer field and extra reserved dwords).
- **Risks:** ABI field ordering changed vs prior gens; mismatched payload shape can desync firmware parsing.
- **Study notes:** Diff against 2.0 to identify exact packet structure shifts; especially `enc_params_h264`, `ctx`, and `session_init`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn_enc_4_0.c`
- **Purpose:** VCN 4.0 generation with SQ wrapper submission and first major AV1 encode path.
- **Important symbols/config:** `RENCODE_FW_INTERFACE_MINOR_VERSION 15`; wraps `begin/encode/destroy` in `rvcn_sq_header/tail`; AV1-specific spec misc, OBU header/frame header generation, tile-group OBU flow, CDF default table logic, AV1-aware context payload.
- **Dependencies:** `radeon_vcn.h` for SQ helpers; shared AV1 bitstream helpers from header; profile routing via `u_reduce_video_profile`.
- **Integration role:** Converts existing flow to MQ+SQ dispatch and injects AV1 encode hooks (`tile_config/obu_instructions/cdf_default_table/av1 encode params`).
- **Risks:** AV1 header generation intermixes literal bits and firmware “instruction opcodes”; mismatch can produce invalid bitstreams; AV1 context offsets must align with DPB/meta layout.
- **Study notes:** Follow AV1 path via `radeon_enc_header_av1` and `radeon_enc_obu_instruction`; check where instruction opcodes replace literal coding.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/radeon_vcn_enc_5_0.c`
- **Purpose:** VCN 5.0/GFX12-era encode updates, including tier-2 DPB handling and expanded AV1 tiling/headers.
- **Important symbols/config:** `RENCODE_FW_INTERFACE_MINOR_VERSION 10`; new `ctx` packet formats (`legacy` vs `tier2`); metadata command; unified RC-per-pic with QVBR field; codec-specific encode params for H.264/HEVC/AV1; AV1 tile validation/defaulting (`radeon_enc_av1_tile_default`, `radeon_enc_tile_config_av1`), skip-mode decision logic.
- **Dependencies:** Builds on 4.0 init; relies on auxiliary DPB buffer creation helper and AV1 math helpers declared in header.
- **Integration role:** Current top-level encoder specialization that chooses context path by `dpb_type` and finalizes codec-specific hooks.
- **Risks:** Tier2 context path is complex (multiple buffer relocs per ref, pre-encode mirror path); AV1 tile auto-correction may override app settings; skip-mode logic depends on correct order-hint bookkeeping.
- **Study notes:** Focus on three hotspots: `ctx_tier2`, AV1 tile config pipeline, and profile-based init overrides in `radeon_enc_5_0_init`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_mm.h`
- **Purpose:** Small multimedia module interface for screen/context init/fini entry points.
- **Important symbols/config:** `si_init_mm_screen/context`, `si_fini_mm_screen/context`.
- **Dependencies:** forward decls for `si_screen`/`si_context`; no codec specifics.
- **Integration role:** Abstraction boundary so main radeonsi init can wire MM functionality without pulling full implementation details.
- **Risks:** Minimal; risk is mostly stale API if impl and callers drift.
- **Study notes:** Use as call-graph anchor to find where MM hooks are installed.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_mm_context.c`
- **Purpose:** Context-level MM hook installation.
- **Important symbols/config:** `si_init_mm_context` sets `create_video_codec`, `create_video_buffer`, and optionally `create_video_buffer_with_modifiers` if screen supports modifier creation.
- **Dependencies:** `si_video_codec_create`, `si_video_buffer_create(_with_modifiers)`.
- **Integration role:** Enables per-context Gallium video entry points only when screen exposes `get_video_param`.
- **Risks:** If capability probing is wrong, hooks may be absent or partially installed.
- **Study notes:** Straightforward; real behavior lives in `si_video.c`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_mm_screen.c`
- **Purpose:** Screen-level capability exposure for decode/encode/processing and video format support.
- **Important symbols/config:** `radeonsi_multimedia_debug_options` (`AMD_DEBUG` flags), `si_video_get_param`, `si_vid_is_format_supported`, and init gate over `video_caps.queue[]`.
- **Dependencies:** `ac_video_*_caps` structures in `sscreen->info`, Gallium `PIPE_VIDEO_CAP_*` enums, format capability unions.
- **Integration role:** Main capability translation layer from AMD hardware caps to Gallium queries; enables MM API callbacks on supported hardware queues.
- **Risks:** Large switch-based mapping is easy to desync from evolving caps/ABI; several profile-specific gates (HEVC Main10, AV1 profile2, feature bits) can regress compatibility if mismatched.
- **Study notes:** Best read by entrypoint path (`PROCESSING` / `ENCODE` / `BITSTREAM`) and then by capability families (dimensions, features, references, tile/ROI/RC).

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_video.c`
- **Purpose:** Shared video utility layer: profile→codec mapping, stream handles, buffer resizing/creation, and codec object factory routing.
- **Important symbols/config:** `si_pipe_video_profile_to_codec`, `si_vid_resize_buffer`, modifier-filtered video buffer creation, `si_video_codec_create`, `si_vcn_need_context`.
- **Dependencies:** winsys mapping/copy ops, DRM modifiers, `vl_video_buffer`, VCE/UVD/VCN encoder constructors, decoder factory.
- **Integration role:** Central dispatch deciding encode backend (VCN vs older VCE/UVD) and decode/processing creation; applies tiling/protected-resource policy.
- **Risks:** Buffer resize path mixes CPU map-copy and GPU copy paths; modifier filtering must match hardware support/debug flags; multi-instance VCN context logic is subtle and AV1-specific scheduling caveat is important.
- **Study notes:** For architecture understanding, start at `si_video_codec_create`; for memory behavior, inspect `si_video_buffer_create*` and `si_vid_resize_buffer`.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_video.h`
- **Purpose:** Public header for `si_video.c` APIs and common video helpers.
- **Important symbols/config:** `RVID_ERR` logging macro, function declarations for codec mapping, stream handle, buffer resize/create, codec creation.
- **Dependencies:** `si_pipe.h`, Gallium video codec header.
- **Integration role:** Shared include surface for MM context/screen and other video modules.
- **Risks:** Low; primarily declaration drift risk.
- **Study notes:** Use to quickly identify reusable helpers before diving into implementations.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_video_dec.c`
- **Purpose:** Full Gallium decoder implementation for radeonsi across AVC/HEVC/MJPEG/VP9/AV1/MPEG2/VC1, including command buffer build/flush and DPB/session management.
- **Important symbols/config:** Core flow `begin_frame`→`decode_bitstream`→`end_frame`; `si_dec_init_decoder`/`si_dec_destroy_decoder`; tier selection (`AC_VIDEO_DEC_TIER0/1/2/3`); per-codec translators (`si_dec_h264`, `si_dec_h265`, etc.); optional multi-instance JPEG wrapper.
- **Dependencies:** `ac_video_dec` backend object and command builders, winsys CS/buffer APIs, Gallium picture descriptors, `vl_video_buffer` resources.
- **Integration role:** Converts Gallium codec descriptors into `ac_video_dec_decode_cmd` payloads and submits IP-specific IBs; handles secure playback mode toggling and per-tier DPB resource strategy.
- **Risks:** Very high complexity and many codec-specific field copies; reference list bookkeeping and fallback ref IDs are fragile; resource resize/reallocation and mapping lifetimes must stay consistent; secure/non-secure submission transitions add failure modes.
- **Study notes:** Understand framework first (`decode_cmd_init`, `decode_cmd_build`, `si_dec_flush`), then inspect one codec path deeply (H.264 or AV1) and compare others for pattern deviations.

## FILE: `sources/graphics/mesa/src/gallium/drivers/radeonsi/mm/si_video_dec.h`
- **Purpose:** Decoder state definitions and factory declaration.
- **Important symbols/config:** `struct si_video_dec` owns CS, decoder backend, buffers (session/DPB/bitstream/embedded), DPB reference tables; `SI_VIDEO_DEC_NUM_BUFS` ring size; `struct si_video_dec_inst` for multi-instance wrapper.
- **Dependencies:** Gallium codec, winsys, `ac_video_dec`.
- **Integration role:** Shared state contract for `si_video_dec.c`.
- **Risks:** State struct has many lifetime-coupled pointers; incorrect init/teardown order can leak or crash.
- **Study notes:** Keep this header open while reading `si_video_dec.c` to track ownership and per-field lifecycle.

