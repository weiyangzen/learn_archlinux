# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_offset.h

Source group: `group-020759-391299b84a28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_offset.h`

**Purpose**
- Defines the VPE2.0 hardware MMIO register offsets as C preprocessor macros.
- Acts as the address map layer for programming VPE pipeline blocks from driver code.

**Important symbols / configuration patterns**
- Pure `#define mm... 0x...` constants, grouped by hardware block comments:
  - `VPEC` (command/queue engine, microcode, status, perf/debug, DPM, queue0–queue7 register banks).
  - `CDC` (`VPCDC_*`, front-end/back-end sync and control).
  - `VPCNVC_CFG` (format conversion, keying, pre-CSC/degamma/alpha, per-config aliases).
  - `VPDSCL` (scaler/taps, EASF/sharpness tuning, per-instance `VPDSCL0/1` aliases).
  - `VPCM`, `VPDPP_TOP`, `VPMPC_CFG`, `VPMPC_OCSC`, `VPMPCC`, `VPMPCC_OGAM`, `VPMPCC_MCM`, `VPMPC_RMCM`, `VPFMT`, `VPOPP_PIPE`, `VPOPP_TOP`.
- Heavy aliasing for multi-instance/config blocks:
  - Generic name plus explicit instance/config names (for example `mmVPCNVC_*`, `mmVPCNVC_CFG0_*`, `mmVPCNVC_CFG1_*`).
  - Similar pattern for `*_0/*_1` and pipeline variants (`PIPE0/PIPE1`).
- Header guard: `_vpe20_chip_OFFSET_HEADER`.

**Dependencies**
- No runtime logic; compile-time dependency only.
- Expected consumers are register access code, packet builders, and field-definition headers (bitfield masks/shifts defined elsewhere).

**Integration role**
- Serves as the canonical offset source for VPE2.0 register programming across the AMD VPE library path.
- Bridges higher-level pipeline configuration code to actual HW addresses.

**Risks**
- Any incorrect offset causes writes/reads to wrong registers (hard-to-debug functional or hang issues).
- Alias-rich naming can cause accidental use of generic vs instance-specific macro.
- No type safety or bounds checks; macros rely entirely on caller correctness.

**Study notes**
- Read this file as a hardware map index, not behavior.
- Best paired with corresponding register field headers and programming sequences to understand bit meanings and write ordering.
- Repeated block structures (queue0–7, cfg0/1, pipe0/1) suggest templated hardware instances with mostly fixed stride patterns.

