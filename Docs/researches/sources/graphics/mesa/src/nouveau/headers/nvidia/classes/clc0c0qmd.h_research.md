# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc0c0qmd.h

Source group: `group-021677-4fe7480a5efb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc0c0qmd.h`
- **Purpose:** Auto-generated bitfield map for NVIDIA Queue Meta Data (QMD) layouts used to describe compute work submission records.
- **Important symbols/config:** Three versioned layouts: `NVC0C0_QMDV01_07_*`, `NVC0C0_QMDV02_00_*`, `NVC0C0_QMDV02_01_*`; key groups include queue pointers/counters (`OUTER_*`, `INNER_*`), dispatch geometry (`CTA_*`, thread dimensions), program/CB binding (`PROGRAM_OFFSET`, `CONSTANT_BUFFER_*`), release semaphores (`RELEASE0_*`, `RELEASE1_*`), cache invalidation flags, local/register/shared memory sizing, and `QMD_VERSION`/`QMD_MAJOR_VERSION`.
- **Dependencies:** Relies on `MW(high:low)` multi-word bitfield convention and external field-extraction helpers (comment references `DRF_VAL_MW()` usage).
- **Integration role:** Canonical ABI contract between software command construction and hardware/FE scheduler parsing of QMD records; consumed by compute submission paths that pack QMD memory images.
- **Risks:** Version-specific bit positions differ; using wrong version macro set can silently corrupt dispatch state. Indexed fields (`CONSTANT_BUFFER_* (i)`) and many reserved/hardware-only fields increase footgun risk.
- **Study notes:** Compare v01_07 vs v02_00 vs v02_01 before any tooling changes; build per-version field maps for “stable” vs “moved/removed” fields (notably dependent-QMD, resume fields, constant-buffer encoding differences).

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc197tex.h`
- **Purpose:** Auto-generated texture header/sampler bitfield definitions for class `NVC197`, covering multiple header layouts.
- **Important symbols/config:** Large repeated families for `TEXHEAD_BL*`, `TEXHEAD_BLCK*`, `TEXHEAD_1D*`, `TEXHEAD_PITCH*`, `TEXHEAD_PITCHCK*`, plus sampler words `TEXSAMP0..7`; includes format enums (uncompressed, BCn, ETC/EAC, ASTC, depth/stencil), channel data types, swizzles, tiling/GOB geometry, address split fields, LOD/aniso controls, mip view limits, MSAA mode, color-key options, and border color encoding.
- **Dependencies:** Uses `MW(...)` multi-word syntax plus standard single-word `x:y` fields; intended for shared low-level register/descriptor packing helpers.
- **Integration role:** Defines hardware texture descriptor and sampler state encoding used by command generation when filling texture-header and sampler pools.
- **Risks:** Near-duplicate enum blocks across layout variants can cause copy/paste mismatches; wrong header variant (`HEADER_VERSION`) or address/pitch alignment fields can produce invalid fetches; reserved bits and special CK-only fields are easy to misuse.
- **Study notes:** Treat each header family as a distinct struct layout despite similar names; maintain a crosswalk of common semantic fields (format/type/swizzle/size) and layout-specific fields (pitch bits, color key op/value, 1D width split).

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc1b5.h`
- **Purpose:** Pascal DMA copy class (`PASCAL_DMA_COPY_B`, `0xC1B5`) method/field definitions for programming copy-engine operations.
- **Important symbols/config:** Core launch control in `NVC1B5_LAUNCH_DMA` (transfer type, interrupt/semaphore behavior, src/dst layout and addressing mode, remap, L2 bypass, reduction ops, VPR mode); address/pitch/line params (`OFFSET_*`, `PITCH_*`, `LINE_*`); blocklinear geometry (`SET_{SRC,DST}_BLOCK_SIZE`, dimensions/layers/origins); semaphore/render-enable programming; remap constants/components.
- **Dependencies:** Includes `nvtypes.h`; expected to be used with pushbuffer/method emission code that packs these bitfields.
- **Integration role:** Command ABI for memory copy/blit-style engine operations, including pitch↔blocklinear paths and optional component remap.
- **Risks:** Inconsistent combinations (e.g., layout vs pitch/block-size programming, physical mode vs virtual offsets, semaphore reduction config) can break copies or synchronization; many options are mutually constraining but not enforced by macros.
- **Study notes:** Useful to model as “state setup phase” then single `LAUNCH_DMA`; create validation checks around layout/stride/block-size coherence before launch.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/clc1c0.h`
- **Purpose:** Auto-generated Pascal compute class (`PASCAL_COMPUTE_B`, `0xC1C0`) method interface defining control, dispatch, cache, memory-window, sync, and perf-counter commands.
- **Important symbols/config:** Object/notify/idle methods; render-enable/global render-enable controls; QMD/class negotiation (`SET/CHECK_*_VERSION`), inline-QMD loading (`SET_INLINE_QMD_ADDRESS_*`, `LOAD_INLINE_QMD_DATA(i)`), PCAS signaling, CWD/SCG controls, shader local/shared memory windows, program/texture/sampler pool bindings, extensive cache invalidation methods, report semaphore with reduction, bindless slot select, trap handler, and shader perf counter register arrays.
- **Dependencies:** Includes `nvtypes.h`; semantically linked to QMD layouts (from `clc0c0qmd.h`) and texture header encodings (e.g., selected via texture header pool bindings).
- **Integration role:** Primary method map for compute pushbuffer construction on this engine class, spanning context setup through dispatch and synchronization.
- **Risks:** Version mismatch between compute/QMD expectations and packed QMD data; incorrect cache invalidation timing (WFI vs NO_WFI forms); bad pool bounds (`MAXIMUM_INDEX`) or semaphore reduction settings can cause hard-to-debug runtime faults.
- **Study notes:** Organize usage by lifecycle: context/setup, resource binding, QMD dispatch, post-dispatch sync/cache maintenance; ignore `RESERVED`/`SPARE`/`FALCON` unless a known firmware path requires them.

