# Research: sources/gaming/vkd3d-proton/tests/shaders/clear/headers/vs_deferred_clear.h

Source group: `group-018361-7d5b4488d651`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/shaders/clear/headers/ps_deferred_clear.h`

- **Purpose**: Embeds precompiled pixel-shader DXBC for a deferred-clear test path. This is a static test asset, not source HLSL.
- **Important symbols/configuration**:
  - `ps_deferred_clear_code_dxbc[]`: raw DXBC words (`DWORD`).
  - `ps_deferred_clear_dxbc`: `D3D12_SHADER_BYTECODE` wrapper with pointer + byte size.
  - `UNUSED_ARRAY_ATTR`: `__attribute__((unused))` under `__GNUC__` to suppress unused warnings in test builds.
- **Dependencies**:
  - D3D12 types (`DWORD`, `D3D12_SHADER_BYTECODE`) from Direct3D headers.
  - Compiler preprocessor behavior for GNU vs non-GNU builds.
- **Integration role**:
  - Consumed by clear-related test code that needs deterministic shader bytecode without runtime compilation.
  - Bytecode metadata indicates multiple pixel outputs; the blob appears to write identical constants to several render targets (likely MRT clear validation).
- **Risks**:
  - Opaque binary makes intent hard to audit; logic changes require recompilation from original shader source.
  - Toolchain/version drift can cause bytecode incompatibilities or hard-to-diagnose test failures.
  - Silent staleness risk if header and original shader source diverge.
- **Study notes**:
  - Tokens include `SV_TARGET` signature text and repeated `1.0/0.0` constants, consistent with constant-color clears.
  - If behavior needs verification, disassemble DXBC (`fxc /dumpbin`-style tooling) and map output registers to MRT expectations.

## `sources/gaming/vkd3d-proton/tests/shaders/clear/headers/vs_deferred_clear.h`

- **Purpose**: Embeds precompiled vertex-shader DXBC used by the deferred-clear test pipeline.
- **Important symbols/configuration**:
  - `vs_deferred_clear_code_dxbc[]`: raw vertex shader bytecode.
  - `vs_deferred_clear_dxbc`: `D3D12_SHADER_BYTECODE` descriptor for pipeline setup.
  - Same `UNUSED_ARRAY_ATTR` guard pattern for warning-free static linkage.
- **Dependencies**:
  - Direct3D 12 shader bytecode types.
  - Build-time preprocessor handling for `__GNUC__`.
- **Integration role**:
  - Paired with the deferred-clear pixel shader to create a minimal draw path for clear validation.
  - Signature text in blob shows `SV_VERTEXID` input and `SV_POSITION` output, matching fullscreen primitive generation from vertex ID.
- **Risks**:
  - Binary-only representation is brittle for review/debugging.
  - Any mismatch with PS assumptions (topology, coordinate convention) can break tests without clear source-level clues.
  - Regeneration process is external to this file and easy to lose.
- **Study notes**:
  - Immediate constants (`-1.0`, `1.0`, `2.0`, `4.0`) are typical of fullscreen triangle/quad position synthesis from `SV_VertexID`.
  - For deeper analysis, disassemble DXBC and trace position math to confirm viewport coverage assumptions in clear tests.

