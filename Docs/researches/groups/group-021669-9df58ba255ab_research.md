### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl0039.h`
- **Purpose:** Defines legacy `NV03_MEMORY_TO_MEMORY_FORMAT` (class `0x39`) for 2D blit/copy between DMA buffers.
- **Key symbols/config:** `Nv03MemoryToMemoryFormat` method layout; offsets like `NV039_OFFSET_IN/OUT`, `PITCH_*`, `LINE_*`, `FORMAT`, `BUFFER_NOTIFY`; notifier status/error codes; optional `NV_LDDM` resource-binding methods.
- **Dependencies:** `nvtypes.h`; references to context classes (`NV01_CONTEXT_DMA`) via handles.
- **Integration role:** Low-level HW interface constants used by nouveau command submission paths for old NV3-era copy engines.
- **Risks:** Strict register offset ABI; wrong pitch/line/format causes faults; `NV_LDDM` branch changes struct layout; bitfield notation (`31:0`) is descriptive, not C syntax.
- **Study notes:** Compare with newer `cl5039.h` to see NV50-era evolution of same class concept.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl0042.h`
- **Purpose:** Defines `NV04_CONTEXT_SURFACES_2D` (class `0x42`) for binding source/destination 2D surface state.
- **Key symbols/config:** `SetContextDmaImageSource/Destin`, `SET_COLOR_FORMAT`, `SET_PITCH` packed src/dst fields, source/destination offsets.
- **Dependencies:** `nvtypes.h`; DMA context handles (`NV01_CONTEXT_DMA`).
- **Integration role:** Shared setup object consumed by multiple 2D engines (blits, CPU image upload, text/rect ops).
- **Risks:** Source/destination pitch packing mistakes; format mismatch with producer/consumer classes.
- **Study notes:** Acts like a state container, not a draw/copy launcher by itself.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl004a.h`
- **Purpose:** Defines `NV04_GDI_RECTANGLE_TEXT` (class `0x4A`) for rectangles, clipping, monochrome expansion, and glyph/text rendering.
- **Key symbols/config:** Large `Nv04GdiRectangleText` method map; operation modes (`SRCCOPY`, `ROP`, blend variants); color/mono formats; `FONT_F/G`; multiple aliased draw arrays (`UnclippedRectangle`, `ClippedRectangle`, `CharacterColor*`).
- **Dependencies:** `nvtypes.h`; many context objects (`PATTERN`, `ROP`, `BETA`, `SURFACES_2D`, DMA fonts/notifies).
- **Integration role:** Legacy 2D text/primitive acceleration interface.
- **Risks:** Very dense register space with aliased arrays; coordinate packing/sign handling errors; font pitch enum misuse.
- **Study notes:** Good example of pre-shader fixed-function 2D pipeline complexity.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl0065.h`
- **Purpose:** Defines `NV05_IMAGE_FROM_CPU` (class `0x65`) for uploading pixel data from CPU pushbuffer stream to destination surface.
- **Key symbols/config:** `SetColorConversion`, `SetOperation`, `SetColorFormat`, `Point`, `SizeIn/Out`, bulk `Color[1792]` payload.
- **Dependencies:** `nvtypes.h`; context classes for color key, clip, pattern, ROP, beta, and `SURFACES_2D`.
- **Integration role:** CPU-driven image upload path in legacy 2D acceleration.
- **Risks:** Payload length/format mismatch; clipping/context interaction bugs; conversion mode quality differences.
- **Study notes:** Non-scaled counterpart to stretched upload class `cl0066.h`.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl0066.h`
- **Purpose:** Defines `NV05_STRETCHED_IMAGE_FROM_CPU` (class `0x66`) for CPU-fed uploads with scaling.
- **Key symbols/config:** Adds scaling controls `DxDs`, `DyDt`, `Point12d4`, clip controls, plus `Color[1792]`.
- **Dependencies:** `nvtypes.h`; same style 2D contexts as `0x65`; MSVC compatibility `TAGHACK` section.
- **Integration role:** Legacy scaled blit path when source texels come inline from CPU.
- **Risks:** Fixed-point scaling field misuse (`S12d20`, `S12d4`); compiler/platform differences around struct tag hack.
- **Study notes:** Contrast with `cl0077.h` where source comes from memory DMA, not inline CPU color array.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl006b.h`
- **Purpose:** Minimal definition for `NV03_CHANNEL_DMA` (class `0x6B`).
- **Key symbols/config:** Class ID, one protection-fault status code, placeholder reserved struct.
- **Dependencies:** `nvtypes.h`.
- **Integration role:** Legacy channel object identifier; little method surface exposed here.
- **Risks:** Sparse header can mislead about capabilities; behavior defined elsewhere (kernel/channel setup logic).
- **Study notes:** Mostly a class tag rather than a programming interface.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl006c.h`
- **Purpose:** Defines `NV04_CHANNEL_DMA` (class `0x6C`) and its control MMIO/PFIFO flow-control view.
- **Key symbols/config:** `Nv04ControlDma` with `Put/Get`, `StallNotifier`, `StallChannel`; DMA method header format (`ADDRESS`, `SUBCHANNEL`, `COUNT`, opcodes, jump format).
- **Dependencies:** `nvtypes.h`.
- **Integration role:** Foundational command submission packet format for older DMA push channels.
- **Risks:** Mis-encoded method words break command parsing; `Put/Get` race/ordering bugs.
- **Study notes:** Baseline grammar for later channel classes (`6E/206E/...`) with incremental features.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl006e.h`
- **Purpose:** Defines `NV10_CHANNEL_DMA` (class `0x6E`) with enhanced control structure.
- **Key symbols/config:** `Put/Get/Reference/SetReference`; `NV06E_NUMBER_OF_SUBCHANNELS=8`; DMA descriptor/jump/data macros.
- **Dependencies:** `nvtypes.h`.
- **Integration role:** NV10-era DMA push channel contract for method streams.
- **Risks:** Reference synchronization misuse; packet field encoding errors.
- **Study notes:** Evolution of `6C` with explicit reference tracking for sync.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl0077.h`
- **Purpose:** Defines `NV04_SCALED_IMAGE_FROM_MEMORY` (class `0x77`) for scaled blits from source DMA memory.
- **Key symbols/config:** Source/dest clip/output rectangles, `DELTA_DU_DX` and `DELTA_DV_DY`, input format/origin/interpolator, input offset/point.
- **Dependencies:** `nvtypes.h`; DMA image context + pattern/ROP/beta/surface contexts.
- **Integration role:** Hardware-assisted scaling/composite path for memory-backed images.
- **Risks:** Incorrect interpolator/origin selection affects sampling; fixed-point coordinate mistakes.
- **Study notes:** Bridges legacy 2D blit semantics with simple texture-like sampling controls.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl007b.h`
- **Purpose:** Defines `NV10_TEXTURE_FROM_CPU` (class `0x7B`) for CPU-uploaded texture-like data into surface context.
- **Key symbols/config:** `SetColorFormat`, `Point`, `Size`, clip bounds, `Color[896]` as paired words.
- **Dependencies:** `nvtypes.h`; notify + surface context.
- **Integration role:** Upload primitive used by older paths needing CPU-provided texel data.
- **Risks:** Header comment typo (`Notify` says `NV089`); payload packing and clip region mismatch.
- **Study notes:** Similar role to `0x65/0x66` but framed as texture upload.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl206e.h`
- **Purpose:** Defines `NV20_CHANNEL_DMA` (class `0x206E`) with richer channel control and semaphore ops.
- **Key symbols/config:** `Put/Get/Reference`, `SetContextDmaSemaphore`, `SetSemaphoreOffset/Acquire/Release`; extended DMA control flow (`JUMP_LONG`, `CALL`, `RETURN`, `SUBROUTINE_STATE_RESET`).
- **Dependencies:** `nvtypes.h`.
- **Integration role:** Core command parser contract for NV20 generation, including subroutine-capable pushbuffer flow.
- **Risks:** Control-flow opcode misuse can desynchronize parser; semaphore misuse can deadlock.
- **Study notes:** First header here showing explicit call/return in DMA stream encoding.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl366e.h`
- **Purpose:** Defines `NV36_CHANNEL_DMA` (class `0x366E`), largely NV20-style channel grammar.
- **Key symbols/config:** Same semaphore/control-flow families as `206E`; adds subdevice mask DMA tertiary opcode.
- **Dependencies:** `nvtypes.h`.
- **Integration role:** NV36 channel submission ABI.
- **Risks:** Subdevice mask programming errors on multi-engine/multi-device routing.
- **Study notes:** Incremental generation bump, mostly format continuity.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl406e.h`
- **Purpose:** Defines `NV40_CHANNEL_DMA` (class `0x406E`) channel control interface.
- **Key symbols/config:** Notifier slots (`RC`, `SW`), `TopLevelGet`, semaphore methods, opcode/jump/call/return encodings, subdevice mask.
- **Dependencies:** `nvtypes.h`.
- **Integration role:** NV40 command channel state/control description used by low-level FIFO handling.
- **Risks:** Incorrect notifier indexing assumptions; top-level get/high-watermark handling bugs.
- **Study notes:** Very close to `366E`, with explicit notifier index definitions.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl446e.h`
- **Purpose:** Defines `NV44_CHANNEL_DMA` (class `0x446E`) with yield support in control area.
- **Key symbols/config:** Similar to `406E` plus `Yield` register and macro `NV446E_YIELD`.
- **Dependencies:** `nvtypes.h`.
- **Integration role:** NV44-era push channel control, including cooperative engine yield.
- **Risks:** Yield misuse can affect scheduling/fairness; otherwise same packet-format risks as prior channel classes.
- **Study notes:** Minor extension of NV4x channel template.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl502d.h`
- **Purpose:** Defines `NV50_TWOD` (class `0x502D`), a broad NV50 2D engine interface.
- **Key symbols/config:** Massive method set for src/dst surfaces (format/layout/blocklinear, dimensions, offsets), clipping, ROP/beta/pattern, solid primitive rendering, CPU/memory pixel transfer, endian control, scaling/filtering.
- **Dependencies:** `nvtypes.h`; multiple context DMA handles (notify/src/dst/semaphore).
- **Integration role:** Central NV50-generation fixed-function 2D acceleration programming model.
- **Risks:** Huge state surface; subtle layout/format/block-size mismatches; endian/remap/sample mode misconfiguration; strict method ordering likely required by caller.
- **Study notes:** Key header for understanding nouveau NV50-era 2D path; compare with older `004a/0065/0077` for consolidation.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl5039.h`
- **Purpose:** Defines generated `NV50_MEMORY_TO_MEMORY_FORMAT` (class `0x5039`) copy engine interface.
- **Key symbols/config:** Src/dst memory layout/block-size/geometry/origin; offsets/pitches/line dimensions; notifier controls; format fields intentionally restricted to `_ONE`.
- **Dependencies:** `nvtypes.h`; DMA notify/in/out contexts.
- **Integration role:** NV50 memcopy/blit class used for linear/blocklinear copies.
- **Risks:** Header explicitly documents HW bug 294038 (formats >1 can break notifier completion); unsafe values may cause timeouts.
- **Study notes:** Important historical erratum embedded in macros/comments.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl506f.h`
- **Purpose:** Defines `NV50_CHANNEL_GPFIFO` (class `0x506F`) and GPFIFO control/data formats.
- **Key symbols/config:** Control regs (`Put/Get`, hi bits, `TopLevelGet`, `GPGet/GPPut`, `Yield`); GPFIFO entry bit layout; modernized DMA primary/secondary/tertiary op decode plus legacy/double-header forms.
- **Dependencies:** `nvtypes.h`.
- **Integration role:** Fundamental submission channel format for NV50+ command streams.
- **Risks:** Entry length/GET encoding errors can corrupt queue traversal; mixing legacy/new op formats incorrectly.
- **Study notes:** Acts as schema for pushbuffer parser and userspace packet builders.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl50c0.h`
- **Purpose:** Defines generated `NV50_COMPUTE` (class `0x50C0`) compute engine method space.
- **Key symbols/config:** Context DMA bindings for global mem/semaphore/shader/textures; CTA program/thread stack/thread mem config; constants/buffers binding; launch controls; cache invalidation; performance counters; semaphore/reporting; global memory window descriptors.
- **Dependencies:** `nvtypes.h`.
- **Integration role:** Low-level command ABI for NV50 compute dispatch setup and launch.
- **Risks:** Very high configuration complexity; mismatched resource sizes/counts can hang/fault; launch gating (`SET_LAUNCH_ENABLE*`, ref-count waits) prone to sync bugs.
- **Study notes:** This is method-level ISA contract, not a friendly API; best read alongside driver code that sequences these writes.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl826f.h`
- **Purpose:** Defines `G82_CHANNEL_GPFIFO` (class `0x826F`) channel/GPFIFO control for G82 generation.
- **Key symbols/config:** Robust notifier semantics (channel ID / robust channel error), semaphore methods (`SEMAPHOREA-D`, acquire/release/geq), interrupt/flush controls, `SWITCH_NO_WAIT`, plus GPFIFO entry and DMA header formats.
- **Dependencies:** `nvtypes.h`.
- **Integration role:** Generation-specific GPFIFO channel contract, extending NV50 channel behavior.
- **Risks:** Robust-error notifier interpretation required for fault handling; semaphore op misuse can stall channel.
- **Study notes:** Compare with `cl506f.h` to track evolution of channel control methods.

### `sources/graphics/mesa/src/nouveau/headers/nvidia/classes/cl85b5.h`
- **Purpose:** Defines `GT212_DMA_COPY` (class `0x85B5`) dedicated DMA copy/remap engine controls.
- **Key symbols/config:** Launch descriptor (`LAUNCH_DMA`) controls pipeline/flush/semaphore/interrupt/layout/remap flags; src/dst offsets/pitch/line count; blocklinear geometry; component remap (`SET_REMAP_COMPONENTS`, const A/B); watchdog/application ID/semaphore payload.
- **Dependencies:** `nvtypes.h`; multiple context DMAs via `SET_CTX_DMA(b)`.
- **Integration role:** Later-generation copy path (including format-agnostic component remap and blocklinear handling).
- **Risks:** Bitfield-heavy launch/remap setup easy to misprogram; wrong block size/GOB height corrupts addressing; semaphore context bits in upper fields need careful packing.
- **Study notes:** Represents transition toward more programmable copy engines compared with `5039` mem2mem class.
