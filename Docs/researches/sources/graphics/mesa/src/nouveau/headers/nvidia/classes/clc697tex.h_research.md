# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc697tex.h

Source group: `group-021681-563e55c0bc6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc697tex.h`
- **Purpose:** Auto-generated register/bitfield map for NVIDIA texture headers and sampler state (`NVC697_*`), covering blocklinear, pitch, 1D buffer, and color-keyed variants.
- **Important symbols/config:**
  - Format/component enums repeated across header families (`*_COMPONENTS_SIZES_*`) including uncompressed, depth/stencil, BCn/ASTC/ETC/EAC.
  - Per-channel type and swizzle routing (`*_R_DATA_TYPE`, `*_X/Y/Z/W_SOURCE`).
  - Memory/layout/address fields (`*_ADDRESS_BITS*`, GOB/block/tile geometry, width/height/depth minus one).
  - Sampling-quality knobs in header (`LOD`, anisotropy spread/bias, min/max mip view, multisample mode).
  - Sampler words `NVC697_TEXSAMP0..7` define wrap/filter/compare/border color behavior.
- **Dependencies:** Uses `MW(high:low)` bitfield macro style defined outside this file; intended for inclusion by command encoding code.
- **Integration role:** Source of truth for packing texture/sampler descriptors consumed by Nouveau/Mesa command submission for this GPU class.
- **Risks:**
  - Wrong header variant (`BL` vs `PITCH` vs `1D` vs color-key forms) can silently misinterpret fields.
  - Address/pitch alignment and split-bit fields are easy to mispack.
  - Reserved bits and duplicated enums make manual edits error-prone (file is auto-generated; should not be hand-edited).
- **Study notes:** Trace users that emit texture headers/sampler state and verify they share one canonical format-translation path to avoid mismatch across descriptor types.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc6b0.h`
- **Purpose:** Class definition for `NVC6B0_VIDEO_DECODER` (NVDEC command interface), with method offsets, field encodings, and decoder error/status codes.
- **Important symbols/config:**
  - Engine/method controls: `SET_APPLICATION_ID`, `EXECUTE`, semaphore/predication/watchdog methods.
  - Decode control + buffer wiring: `SET_CONTROL_PARAMS`, picture/slice/history/histogram/status offsets, luma/chroma reference surfaces (`OFFSET0..16`).
  - Codec-specific setup regions for H264/VP8/HEVC/VP9 parser and probability/tile/filter buffers.
  - Extensive OS and codec-specific error code constants (alignment, buffer size, bitstream, timeout, invalid context IDs).
- **Dependencies:** Includes `nvtypes.h`; C/C++ compatible wrapper (`extern "C"`).
- **Integration role:** Low-level contract between Nouveau video decode path and NVDEC firmware/hardware method stream.
- **Risks:**
  - Mismatch between `SET_APPLICATION_ID`/`CODEC_TYPE` and provided setup buffers.
  - Buffer size/alignment constraints (many explicit `*_NOT_MULT256`, `*_BUF_TOO_SMALL` errors).
  - Semaphore/predication misuse can stall or desynchronize decode queues.
- **Study notes:** Map each method block to actual pushbuffer emission in Nouveau video code and correlate returned status/error codes with userspace error handling.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc6b5.h`
- **Purpose:** Class definition for `AMPERE_DMA_COPY_A` (`NVC6B5`), used for copy-engine transfers, including linear/blocklinear copies and optional component remap.
- **Important symbols/config:**
  - Launch control: `LAUNCH_DMA` flags for transfer mode, layout (pitch/blocklinear), interrupt/semaphore behavior, reduction op, flush type, virtual vs physical addressing.
  - Memory target control: `SET_SRC_PHYS_MODE` / `SET_DST_PHYS_MODE` (local FB, coherent/noncoherent sysmem, peermem, peer ID, FLA).
  - Transfer geometry: offsets, pitches, line length/count, block size (GOB dimensions), src/dst extents/layers/origins.
  - Remap pipeline: constants + per-component routing (`SET_REMAP_CONST_*`, `SET_REMAP_COMPONENTS`).
- **Dependencies:** Includes `nvtypes.h`; C/C++ linkage guard.
- **Integration role:** Hardware copy path for Nouveau on Ampere-class GPUs, likely backing blits/memcpy/format swizzles outside shader execution.
- **Risks:**
  - Inconsistent launch bit combinations (e.g., physical mode with virtual type, remap flags without remap setup).
  - Incorrect blocklinear geometry/origin fields causing corruption.
  - Peer/system memory targeting mistakes can cause access faults or coherence issues.
- **Study notes:** Verify call sites set a minimal valid method sequence before `LAUNCH_DMA` and centralize layout/peer-memory policy.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc6c0.h`
- **Purpose:** Auto-generated method/bitfield header for `AMPERE_COMPUTE_A` (`NVC6C0`) compute class command stream.
- **Important symbols/config:**
  - Core queue/control: object binding, notify, idle/wfi controls, render-enable gating, PM triggers.
  - DMA/I2M utilities: inline data/QMD loading, output layout/geometry, `LAUNCH_DMA` completion and semaphore reduction options.
  - Scheduling/virtualization: QMD version checks, QMD virtualization base/control, PCAS signaling, SCG/SKED controls, CWD slot/ref counters.
  - Memory windows: shader local/shared memory base/window methods.
  - Cache control: shader/sampler/texture cache invalidate variants (with and without WFI).
  - Diagnostics/perf: trap handler setup, shader perf counters/snapshot methods, assorted reserved SW/FALCON methods.
- **Dependencies:** Includes `nvtypes.h`; relies on generated bitfield macro conventions and indexed method macros (`(i)` forms).
- **Integration role:** Primary register contract for Nouveau compute submission on Ampere (kernel launch/QMD flow, cache coherency, scheduling, perf instrumentation).
- **Risks:**
  - Ordering hazards around cache invalidation, WFI/no-WFI usage, and launch/signal sequences.
  - Version/virtualization mismatches (`SET_*_VERSION`, QMD virtualization flags) can break firmware expectations.
  - Indexed method misuse (wrong `i` bounds) can write unintended registers.
- **Study notes:** Pair this header with the compute pushbuffer builder to document required method ordering for a valid launch, especially around QMD setup, cache invalidation, and signaling.

