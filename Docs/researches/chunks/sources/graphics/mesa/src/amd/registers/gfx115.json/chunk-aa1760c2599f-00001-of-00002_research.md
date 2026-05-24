## `sources/graphics/mesa/src/amd/registers/gfx115.json` (chunk 1/2)

### Purpose
Machine-readable register database for AMD `gfx115` GPU blocks. It encodes:
- symbolic enums (`enums`)
- register address map (`register_mappings`, mostly `mm` space offsets)
- bitfield layouts (`register_types`)

This chunk is a schema/data definition, not executable logic.

### Important symbols/configuration in this chunk
- **Pipeline/state enums**: `BlendOp`, `CombFunc`, `ColorFormat`, `SurfaceNumber`, `SurfaceSwap`, `ZFormat`, `StencilOp`, `VGT_DI_PRIM_TYPE`, `VGT_EVENT_TYPE`, `VRSrate`, `CP_PERFMON_STATE`, etc.
- **Address mapping model**:
  - each mapping binds `{chips:["gfx115"], map:{at:<offset>, to:"mm"}, name, [type_ref]}`
  - large contiguous families exist (e.g. `SPI_SHADER_USER_DATA_*_0..31`, `PA_CL_VPORT_*_0..15`, `CB_COLOR0..7_*`, many perf counters)
- **Bitfield typing model**:
  - `register_types.<TYPE>.fields[]` with `bits:[lo,hi]`, `name`, optional `enum_ref`
  - examples shown for critical control regs: `CB_BLEND0_CONTROL`, `CB_COLOR0_INFO`, `COMPUTE_PGM_RSRC1/2/3`, `COMPUTE_DISPATCH_INITIATOR`, `CPG_PERFCOUNTER*`, etc.
- **Cross-reference structure**:
  - `type_ref` in mappings points into `register_types`
  - `enum_ref` in fields points into `enums`

### Dependencies
- Depends on a consumer/parser that understands this JSON schema (`enums`/`register_mappings`/`register_types`).
- Strong internal dependency integrity:
  - mapping `type_ref` names must exist in `register_types`
  - field `enum_ref` names must exist in `enums`
- External integration is likely Mesa AMD register packing/decoding code generation and command stream validation tooling (inferred from path and structure).

### Integration role
Acts as the canonical hardware description layer for `gfx115` register programming:
- maps symbolic register names to MMIO packet offsets
- defines legal encoded values for many control paths (blend, depth/stencil, compute dispatch, shader resources, VRS, perf/trace)
- enables generated/validated bitfield packing instead of hardcoded magic numbers.

### Risks / gotchas
- **Partial chunk**: file is incomplete here (cut during `register_types.CP_CPC_SCRATCH_INDEX`), so type coverage cannot be fully validated yet.
- **Large repetitive ranges** increase risk of off-by-one or copy-paste mapping mistakes.
- **Mixed typed/untyped mappings**: many registers have no `type_ref`, requiring raw handling or separate definitions.
- **Reserved/undefined enum values** (`RESERVED_*`, `UNDEFINED*`) must not be used casually.
- **Critical field sensitivity**: compute/shader resource fields (`FLOAT_MODE`, `EXCP_EN`, trap/debug bits) are easy to misconfigure and can cause hangs or incorrect execution.

### Study notes
- In chunk 2, verify completion/consistency of `register_types` and unresolved `type_ref` targets.
- Prioritize understanding these high-impact groups first:
  1. `COMPUTE_*` dispatch/program resource regs  
  2. `SPI_SHADER_*` stage program/user-data regs  
  3. `DB_*` / `CB_*` render-target + depth/stencil state  
  4. `CP_*` synchronization, DMA, and perf control  
  5. `SQ_THREAD_TRACE_*` and perfcounter select/counter pairs for observability.
