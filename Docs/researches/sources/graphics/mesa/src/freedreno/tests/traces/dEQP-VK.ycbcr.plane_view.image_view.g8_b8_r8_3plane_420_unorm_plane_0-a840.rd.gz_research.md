# Research: sources/graphics/mesa/src/freedreno/tests/traces/dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0-a840.rd.gz

Source group: `group-020950-f87981a01649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/tests/traces/compute-a540.rd.gz`
- **Purpose:** Adreno A540 compute trace used to validate Freedreno decode/replay of GLES 3.1 compute workloads.
- **Important symbols/config:** `gpu_id: 540`; EGL init on Android EGL 1.4; `256x256` pbuffer; compute shader with `local_size_x=5, local_size_y=6, local_size_z=7`; SSBO `buffer_Out` at binding `1`; `glDispatchCompute(1,2,3)`; program binary dump length `3336`; cmdstream contains `CP_EXEC_CS` and CS SSBO state blocks.
- **Dependencies:** EGL/GLES stack in capture, Freedreno packet decoder (`cffdump`), Adreno register database for a5xx decode.
- **Integration role:** Explicitly wired into `src/freedreno/decode/meson.build` `cffdump_tests` as `['compute-a540', ['--once']]`; compared against `tests/reference/compute-a540.log`.
- **Risks:** High compression and binary format make manual inspection fragile; output is hardware-generation-specific (a540), so decode regressions can be generation-dependent.
- **Study notes:** Best paired with the reference log to inspect CS pipeline state transitions (`HLSQ_CS_CNTL`, `CP_SET_DRAW_STATE`, `CP_EXEC_CS`) rather than raw bytes.

### `sources/graphics/mesa/src/freedreno/tests/traces/dEQP-GLES2.functional.texture.specification.basic_teximage2d.rgba16f_2d.rd.gz`
- **Purpose:** dEQP GLES2 texture-format trace targeting `basic_teximage2d.rgba16f_2d` behavior on Freedreno.
- **Important symbols/config:** `gpu_id: 201`; visible fence progression `deqp-gles2/185: fence=1250..1268`; decoded state includes `RB_COLOR_INFO` format `COLORX_16_16_16_16_FLOAT` (matches RGBA16F intent), plus classic a2xx/a20x setup packets.
- **Dependencies:** dEQP GLES2 capture path, Freedreno decode tables for older GPU generation (`a2xx` family semantics in log).
- **Integration role:** Registered in `meson.build` as `['dEQP-GLES2.functional.texture.specification.basic_teximage2d.rgba16f_2d', ['--once']]`; golden output at matching `tests/reference/*.log`; test name also appears in CI fail history (`freedreno-a200-fails.txt`).
- **Risks:** Old-generation packet formats are brittle; one trace does not cover all RGBA16F upload paths (mips, alignment variants, subimage paths).
- **Study notes:** Use as a focused regression sentinel for texture format/state decode, not as full functional proof of GLES2 texture correctness.

### `sources/graphics/mesa/src/freedreno/tests/traces/dEQP-VK.draw.indirect_draw.indexed.indirect_draw_count.triangle_list.rd.gz`
- **Purpose:** Vulkan dEQP trace for indexed indirect-count draw path (`VK_KHR_draw_indirect_count`-style behavior).
- **Important symbols/config:** `gpu_id: 640`; fences `247337` and `247338`; cmdstream shows `CP_DRAW_INDIRECT_MULTI` with `INDIRECT_OP_INDIRECT_COUNT_INDEXED`, `DRAW_COUNT = 3`, and explicit indirect/indirect-count GPU addresses; extensive a6xx state programming around draw launch.
- **Dependencies:** Turnip/Freedreno Vulkan command stream capture, a6xx packet decode support, indirect-draw decode logic.
- **Integration role:** In `meson.build` test list as `['dEQP-VK.draw.indirect_draw.indexed.indirect_draw_count.triangle_list', ['--frame', '0', '--once']]`; compared to reference log.
- **Risks:** Address-bearing packets and count-buffer semantics are easy to misdecode; regressions may appear as subtle count/index interpretation errors rather than obvious parse failures.
- **Study notes:** Key artifact for validating decode around `CP_DRAW_INDIRECT_MULTI` fields, especially opcode variant and count-buffer wiring.

### `sources/graphics/mesa/src/freedreno/tests/traces/dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0-a840.rd.gz`
- **Purpose:** Vulkan YCbCr plane-view trace focused on plane-0 image view case (`g8_b8_r8_3plane_420_unorm`) on an a840-class capture.
- **Important symbols/config:** Binary header includes `tu-dump` marker; decode reference includes draw-scoped output (`--draw 5`) with `CP_DRAW_INDX_OFFSET` and `draw[5]` annotations; heavy `CP_CONTEXT_REG_BUNCH` programming with MRT/tiling/cache events (`CCU_*`, `CACHE_*`), reflecting complex render-state setup around sampled/output resources.
- **Dependencies:** Turnip dump path (`tu-dump`), Freedreno/Turnip decode coverage for newer GPU generation and multi-plane image usage.
- **Integration role:** Wired in `meson.build` as `['dEQP-VK.ycbcr.plane_view.image_view.g8_b8_r8_3plane_420_unorm_plane_0-a840', ['--draw', '5']]`; this trace intentionally validates a specific draw slice, not whole-frame output.
- **Risks:** Multi-plane/YCbCr behavior is format- and plane-index-sensitive; `--draw 5` scoping can hide earlier setup dependencies if reused outside its intended harness.
- **Study notes:** Treat as a targeted decode regression test for plane-view-heavy Vulkan state, especially around per-draw state bundles and cache/event sequencing.

