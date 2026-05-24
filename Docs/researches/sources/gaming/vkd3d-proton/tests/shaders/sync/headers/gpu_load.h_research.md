# Research: sources/gaming/vkd3d-proton/tests/shaders/sync/headers/gpu_load.h

Source group: `group-018404-eb2a4e1a8b55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/shaders/sync/headers/gpu_load.h`

### Purpose
Provides an embedded precompiled DXBC shader blob (`gpu_load_code_dxbc`) and exposes it as a `D3D12_SHADER_BYTECODE` object (`gpu_load_dxbc`) for sync-related shader tests (likely to generate deterministic GPU workload).

### Important Symbols / Configuration
- `static const DWORD gpu_load_code_dxbc[]`
  - Raw DXBC bytecode payload (binary words baked into C source).
- `UNUSED_ARRAY_ATTR`
  - Maps to `__attribute__((unused))` on GCC, empty otherwise.
  - Prevents unused-variable warnings when this header is included but the bytecode is not referenced in a specific build path.
- `static const D3D12_SHADER_BYTECODE gpu_load_dxbc`
  - Canonical handle passed to D3D12 pipeline creation APIs; uses pointer + `sizeof(...)`.
- `#undef UNUSED_ARRAY_ATTR`
  - Keeps macro scope local to this header.

### Dependencies
- `DWORD` type (Windows/D3D-style typedef).
- `D3D12_SHADER_BYTECODE` struct (D3D12 API type).
- Implicitly depends on surrounding test code including appropriate D3D/VKD3D headers before this file.

### Integration Role
- Acts as a generated shader artifact header under `tests/shaders/sync/headers/`.
- Intended for direct inclusion by sync test sources so tests can create pipelines without runtime shader compilation.
- Supports reproducible test execution by pinning exact shader bytecode.

### Risks / Maintenance Concerns
- Opaque binary blob: hard to review/modify without original HLSL and compilation command.
- Potential drift if test intent changes but bytecode header is not regenerated.
- Toolchain/version sensitivity: DXBC generation differences can affect behavior across compilers/drivers.
- Large inline arrays can increase compile unit size and reduce readability.

### Study Notes
- To understand behavior, disassemble the DXBC blob (e.g., with a DXBC disassembler) and map instructions back to the originating shader source if available.
- Confirm where `gpu_load_dxbc` is consumed in sync tests to identify expected pipeline stage and workload pattern.
- If editing, prefer regenerating from source shader + documented compile flags rather than hand-editing DWORD data.

