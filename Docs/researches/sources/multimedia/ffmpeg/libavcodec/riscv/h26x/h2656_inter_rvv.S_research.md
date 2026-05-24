# Research: sources/multimedia/ffmpeg/libavcodec/riscv/h26x/h2656_inter_rvv.S

Source group: `group-023462-771dbfc5d198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/h26x/asm.S`

- **Purpose:** Shared RVV macro layer for H.26x inter-prediction assembly, including vector-length setup, power-of-two width dispatch, and `put_pixels` kernel generation.
- **Important symbols/configuration:**
  - `vsetvlstatic*` macros choose `vsetivli` vs `vsetvli` and LMUL (`mf8..m8`) from `(width, vlen, element-size)`.
  - `POW2_JMP_TABLE` + `POW2_J` build/run a jump table for widths `{2,4,8,16,32,64,128}`.
  - `put_pixels` macro emits width/vlen-specialized loops converting `uint8` source to `int16` destination via `vwmulu.vx` with factor `1<<6` (pixel << 6).
  - `func_put_pixels` emits exported function bodies named `ff_<name>_put_pixels_8_rvv_<vlen>`.
- **Dependencies:**
  - Includes `libavutil/riscv/asm.S` (function/constant macros like `func`, `endfunc`, `const`, `lpad`).
  - Uses RVV + scalar ISA ops (`clz`, `sh2add`, `lla`, vector load/widen-mul/store).
- **Integration role:** Codegen backbone reused by concrete codec files (e.g., H.265/H.266 shared paths) to avoid duplicating per-width RVV kernels.
- **Risks/constraints:**
  - Width dispatch assumes supported power-of-two widths only; unexpected `width` can misindex jump logic.
  - Destination row advance is fixed by `MAX_PB_SIZE<<1` (here 64*2), so caller layout assumptions must match.
  - Specialized `w=128,vlen=128` path manually splits into two 64-byte loads; correctness depends on buffer contiguity.
- **Study notes:** This file is mostly metaprogramming; to understand runtime behavior, expand one instantiated function (from `func_put_pixels`) and map argument registers (`a0..a6`) to the C prototype.

## FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/h26x/h2656_inter_rvv.S`

- **Purpose:** Instantiates shared macros into concrete RVV inter `put_pixels` functions for H.265/H.266 shared DSP path.
- **Important symbols/configuration:**
  - `func_put_pixels 256, 64, h2656`
  - `func_put_pixels 128, 64, h2656`
  - Generates two entry points: RVV-256 and RVV-128 variants, each with width-specialized internal labels.
- **Dependencies:**
  - Includes `libavcodec/riscv/h26x/asm.S` for all logic.
- **Integration role:** Thin assembly wrapper that selects compile-time `vlen` variants consumed by runtime DSP init/dispatch code.
- **Risks/constraints:**
  - Behavior entirely inherited from macro file; any macro bug affects both generated functions.
  - `MAX_PB_SIZE=64` hardcoded here, tying this instantiation to specific block-buffer expectations.
- **Study notes:** This file is an instantiation point; cross-check with symbol declarations and init wiring to confirm which CPU feature path selects `_256` vs `_128`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/riscv/h26x/h2656dsp.h`

- **Purpose:** Declares the externally visible RVV `put_pixels` functions for H.265/H.266 DSP.
- **Important symbols/configuration:**
  - `ff_h2656_put_pixels_8_rvv_256(...)`
  - `ff_h2656_put_pixels_8_rvv_128(...)`
  - Signature carries `dst/src/srcstride/height/mx/my/width`; assembly path uses height/width and basic pointers/stride, while `mx/my` are present for API compatibility.
- **Dependencies:**
  - Relies on FFmpeg/common C types (`int16_t`, `uint8_t`, `ptrdiff_t`, `intptr_t`) from broader include context.
- **Integration role:** C/ASM boundary contract used by RISCV DSP initialization tables and call sites.
- **Risks/constraints:**
  - Prototype/ABI mismatch with assembly register expectations would be catastrophic; this header is the authoritative contract.
  - `mx/my` unused in shown assembly generation, so callers must ensure this function is only used for the correct interpolation mode (`put_pixels`, no fractional filtering).
- **Study notes:** Verify where function pointers are assigned in RISCV H.26x DSP init to see gating by CPU features and motion-comp mode.

