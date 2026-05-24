# Research: sources/virtualization-containers/qemu/target/arm/tcg/helper-sme-defs.h

Source group: `group-036686-24088c7de6d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/arm/tcg/helper-defs.h`

- **Purpose**: Central declaration table for ARM TCG helper entry points. It exposes scalar ARM ops, exception/control-flow helpers, CP/system register access helpers, VFP/NEON floating-point helpers, crypto/CRC helpers, and large `gvec`/SVE/SME2 vector helper families.
- **Important symbols/configuration**:
  - `DEF_HELPER_*` / `DEF_HELPER_FLAGS_*` macros define helper signatures used by TCG codegen.
  - Call flags (`TCG_CALL_NO_RWG`, `NO_WG`, `NO_RWG_SE`, etc.) encode side-effect/optimization contracts.
  - Key argument types: `env` (CPU state), `fpst` (FP status), `ptr` (vector/memory buffers), `cptr` (cp-reg descriptor), `vaddr`/`tl` address-like types.
  - Macro-generated groups (`PAS_OP`, repeated typed families like `gvec_*`, `sve2_*`, `sme2_*`) reduce boilerplate but create many tightly-coupled declarations.
- **Dependencies**:
  - Depends on TCG helper macro infrastructure and ARM CPU state/type definitions.
  - Implementations are spread across ARM target helper C files (for example comments reference `neon_helper.c`), not in this header.
- **Integration role**:
  - Acts as ABI boundary between translator/emitter and runtime helper implementations.
  - Enables instruction lowering to helper calls when direct TCG expansion is impractical or needs precise architectural side effects.
- **Risks**:
  - Signature drift between declaration and implementation can silently miscompile.
  - Incorrect helper flags can break optimization safety (reordering/elimination around stateful operations).
  - Very large surface area increases maintenance burden and regression risk when adding new ISA features.
- **Study notes**:
  - Best read by clusters: core ARM integer/control, VFP scalar FP, NEON, `gvec`, then SVE/SME2.
  - Track naming conventions (`*_idx`, `*_nf`, `*_ah`, `*_rm`) to infer operation variant semantics quickly.

---

### `sources/virtualization-containers/qemu/target/arm/tcg/helper-mve-defs.h`

- **Purpose**: Helper declaration registry for ARM M-profile Vector Extension (MVE/Helium) operations in TCG.
- **Important symbols/configuration**:
  - Nearly all entries are `DEF_HELPER_FLAGS_*` with `TCG_CALL_NO_WG` (and a smaller set `NO_RWG`) indicating constrained side effects.
  - Covers MVE memory patterns (contiguous, scatter/gather, offset/writeback variants), integer/vector ALU, saturating/rounding shifts, predicate operations (`vpsel`, `vctp`), reductions (`vaddv`, `vmaxv`, `vminv`), scalar-lane forms, and FP/complex helpers.
  - Uses systematic suffixes (`b/h/w`, `sb/ub`, `scalar*`, `sg_*`, `os_*`, `wb_*`) that encode element width and addressing/typing mode.
- **Dependencies**:
  - Depends on shared helper macro/type system plus M-profile CPU state (`env`) and vector buffer pointers (`ptr`).
  - Implementations live in MVE-specific helper source files in the ARM TCG backend.
- **Integration role**:
  - Provides callable backend for MVE instructions that require lane masking/predication, saturation flag behavior, or complex memory semantics not cheaply represented in pure TCG ops.
- **Risks**:
  - High combinatorial variant count makes omissions/inconsistent semantics likely when extending instruction coverage.
  - Memory-form helpers (scatter/gather/writeback) are sensitive to address calculation and side-effect ordering bugs.
  - Flag mismatch (`NO_WG` vs `NO_RWG`) can invalidate optimizer assumptions.
- **Study notes**:
  - Learn by families: load/store forms -> arithmetic/saturating shifts -> multiply-accumulate -> reductions -> FP/complex.
  - Use suffix taxonomy as a decoding key; it is the fastest path to understanding each helper without reading all implementations first.

---

### `sources/virtualization-containers/qemu/target/arm/tcg/helper-sme-defs.h`

- **Purpose**: Helper declarations for AArch64 SME/SME2/SME2.1 TCG emulation paths, including ZA tile/array operations, streaming-mode state, and matrix/tensor-style arithmetic.
- **Important symbols/configuration**:
  - `set_svcr` and `sme_zero` manage SME architectural state/control behavior.
  - `sme_mova_*`/`sme2_*mova*` families model transfers between vector registers and ZA slices.
  - Extensive `ld1*/st1*` sets include element width, orientation (`_h`/`_v`), endianness (`_be`/`_le`), and MTE-tagged variants (`*_mte`).
  - Arithmetic clusters: `fmopa/fmops/bfmopa`, integer `*mopa*`, dot products, widening MACs, conversion/pack/unpack, clamp/select, zip/uzp.
  - Flags are mostly `TCG_CALL_NO_RWG`; memory access helpers use `NO_WG`.
- **Dependencies**:
  - Requires ARM SME state in `env`, FP state via `fpst`, vector/tile storage via `ptr`, and target-length/address-like types (`tl`, `i64`).
  - Relies on ARM TCG translator selecting correct helper by ISA level (SME vs SME2 vs SME2p1) and instruction form.
- **Integration role**:
  - Implements complex SME semantics (ZA layout, streaming execution behavior, predicated matrix ops) that are difficult to inline in generic TCG IR.
  - Bridges new architectural features into the existing ARM helper-call execution model.
- **Risks**:
  - Variant explosion (type/endianness/orientation/ISA-level) increases mismatch and copy-paste defect risk.
  - Memory + MTE paths are correctness-sensitive and easy to desynchronize from non-MTE equivalents.
  - Cross-family naming similarity (`smopa`, `sumopa`, `usmopa`, `smopa2`) can hide subtle signedness/dataflow differences.
- **Study notes**:
  - Start with state/control and `mova` helpers, then memory helpers, then arithmetic groups.
  - Keep an ISA-level map (SME, SME2, SME2p1) while reading to avoid conflating availability and semantics.

