# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_texture_array_dpb_manager.cpp

Source group: `group-021023-59317b8e9738`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_screen.cpp`
- **Purpose:** Central capability-discovery and policy layer for D3D12 Gallium video. It maps D3D12 `CheckFeatureSupport` results into Gallium `pipe_video_cap` values for decode, encode, and postprocess entrypoints, and installs screen hooks.
- **Important symbols/configuration:** `d3d12_has_video_decode_support`, `d3d12_has_video_encode_support`, `d3d12_has_video_process_support`, `d3d12_screen_get_video_param_*`, `d3d12_video_buffer_is_format_supported`; codec/profile conversion helpers from `d3d12_video_types.h`; compile-time codec gates (`VIDEO_CODEC_*`, `D3D12_VIDEO_ANY_DECODER_ENABLED`); many `union pipe_enc_cap_*` bitfield outputs.
- **Dependencies:** `d3d12_screen` device object and COM `QueryInterface` to `ID3D12VideoDevice/3/4`; DXGI/D3D12 video enums and structs; Gallium `pipe_screen` callbacks; format conversion helpers in `d3d12_format.h`; utility profile reduction in `u_video.h`.
- **Integration role:** This file is the capability contract consumed by VA/other frontends through Gallium. `d3d12_screen_video_init` wires `get_video_param` and `is_video_format_supported`, so almost all higher-level behavior is gated by logic here.
- **Risks:** Potential correctness bugs are visible: HEVC path uses `pH264Support->MaxDPBCapacity` when computing HEVC DPB limit; PSNR channel assignment writes `supports_u_channel` twice (likely misses V); two-pass max downscale tracking uses `max(min, cur)` instead of `max(prev_max, cur)`. Also heavy reliance on fallback queries/version casting and log2 alignment assumptions can misreport on unusual drivers.
- **Study notes:** Best way to reason about it is by flow: profile selection → max level → resolution/alignment → subregion/slice/tile support → encoder support flags → per-feature subqueries (dirty/move/QP maps/two-pass/GPU stats). Treat it as a large capability matrix transformer.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_screen.h`
- **Purpose:** Minimal declaration header for screen-level video initialization.
- **Important symbols/configuration:** `d3d12_screen_video_init(struct pipe_screen *pscreen)`.
- **Dependencies:** `u_inlines.h`, `d3d12_common.h`, and Gallium `pipe_screen` type visibility.
- **Integration role:** Public entrypoint used during driver screen setup to register video callbacks.
- **Risks:** Very low; interface is tiny, so behavior risk is in implementation file.
- **Study notes:** Good anchor point to locate where video support is attached to core screen initialization.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_texture_array_dpb_manager.cpp`
- **Purpose:** Implements a DPB storage manager backed by one D3D12 texture array, with subresource-level slot tracking for reconstructed/reference pictures.
- **Important symbols/configuration:** `d3d12_texture_array_dpb_manager`; pool creation via `create_reconstructed_picture_allocations`; CRUD-like DPB operations (`insert/assign/get/remove_reference_frame`); lifecycle helpers (`clear_decode_picture_buffer`, `get_new_tracked_picture_allocation`).
- **Dependencies:** D3D12 device/resource creation APIs, WRL `ComPtr`, base interface from `d3d12_video_dpb_storage_manager_interface`, video structs in `d3d12_video_types.h`.
- **Integration role:** Provides one DPB backend strategy (texture-array model) for encoder/decoder reference management where runtime requires or benefits from texture arrays.
- **Risks:** Pool is fixed-size (no extension path), not thread-safe, and `insert_reference_frame` can create sparse/placeholder entries before insertion when position jumps. Untracking is best-effort and tolerates external/non-pooled resources, which is flexible but can hide ownership mistakes.
- **Study notes:** Compare with the “array-of-textures” manager to understand tradeoffs: fewer objects and simpler residency vs lower flexibility for dynamic growth.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_texture_array_dpb_manager.h`
- **Purpose:** Declares the texture-array DPB manager class and its interface implementation.
- **Important symbols/configuration:** DPB API surface (`get_new_tracked_picture_allocation`, `get_current_reference_frames`, `clear_decode_picture_buffer`); constructor parameters encode the session contract (format/resolution/resource flags/node mask); internal structs `d3d12_video_dpb` and `d3d12_reusable_resource`.
- **Dependencies:** `d3d12_video_dpb_storage_manager.h`, `d3d12_video_types.h`, D3D12/WRL types.
- **Integration role:** Defines reusable DPB storage abstraction used by video encode/decode paths needing reconstructed-picture management.
- **Risks:** API allows direct assignment/insertion semantics that require caller discipline (valid positions, correct tracked resource lifecycle).
- **Study notes:** Key invariant is synchronized vector sizes (`pResources/pSubresources/pHeaps`) plus pool tracking state (`isFree`).

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_video_types.h`
- **Purpose:** Shared video types, constants, conversion function declarations, and feature toggles for D3D12 video code.
- **Important symbols/configuration:** Decoder-enabled macro `D3D12_VIDEO_ANY_DECODER_ENABLED`; debug env toggles (`D3D12_VIDEO_ENC_CBR_FORCE_VBV_EQUAL_BITRATE`, `D3D12_VIDEO_FORCE_TILE_MODE`, `D3D12_VIDEO_AV1_INSERT_SHOW_EXISTING_FRAME_HEADER`); profile/level conversion declarations; temporal-layer limits with static asserts.
- **Dependencies:** Gallium video structs (`pipe_video_codec.h`), D3D12 video headers, debug/fence helpers, WRL `ComPtr`.
- **Integration role:** Common contract across encode/decode/proc modules so all components share profile mapping and capability encoding semantics.
- **Risks:** Header-level `const bool` debug option initialization occurs per translation unit (internal linkage), which is valid but duplicates initialization work and can obscure where runtime knobs are read.
- **Study notes:** This header is the semantic bridge between Gallium codec abstractions and D3D12 codec/profile/level representations.

## FILE: `sources/graphics/mesa/src/gallium/drivers/d3d12/meson.build`
- **Purpose:** Build graph for the Gallium D3D12 driver library and codec-conditional source inclusion.
- **Important symbols/configuration:** Strict MSVC warning-as-error set (`/we...` list); feature options `gallium-d3d12-graphics` and `with_gallium_d3d12_video`; `_codecs.contains(...)` controls per-codec source files; platform-specific screen source selection (`dxgi`, `dxcore`, Xbox branch).
- **Dependencies:** Meson options/variables from parent build (`with_gallium_d3d12_video`, `_codecs`, `dep_dxheaders`, `idep_mesautil`, optional NIR/DXIL deps).
- **Integration role:** Determines which video modules (including `d3d12_video_screen.cpp` and DPB managers) are compiled into `libd3d12`, directly shaping runtime feature availability.
- **Risks:** Capability code and compile-time codec flags must stay aligned; mismatch can produce dead paths or misleading runtime probing behavior.
- **Study notes:** For research/debugging, always correlate runtime capability results with this file’s codec/build-option gating first.

