## Chunk Notes: `sources/graphics/mesa/src/amd/registers/gfx11.json` (bytes 0–262144)

### Purpose
Machine-readable GFX11 register specification for AMD in Mesa: enums, register address mappings, and bitfield layouts used to encode/decode GPU register state.

### Key Structures and Symbols
- `enums`: numeric domains for register fields (examples: `BlendOp`, `CombFunc`, `ColorFormat`, `SurfaceNumber`, `VGT_EVENT_TYPE`, `VRSrate`, `EXCP_EN`, `FLOAT_MODE`).
- `register_mappings`: binds symbolic register names to MMIO offsets (`map: {"at": ..., "to": "mm"}`), gated by `chips: ["gfx11"]`.
- `register_types`: bitfield schemas with `bits`, `name`, and optional `enum_ref`.
- Common reuse patterns:
  - Many registers share one `type_ref` (e.g., per-MRT/per-viewport/per-counter replicated registers).
  - Address high/low pairing is explicit (`*_LO`, `*_HI`).
- Major mapped blocks visible in this chunk:
  - Shader/wave/debug (`SQ_WAVE_*`, `SPI_SHADER_*`)
  - Compute dispatch/state (`COMPUTE_*`)
  - Graphics fixed-function state (`PA_*`, `VGT_*`, `DB_*`, `CB_*`, `SX_*`)
  - Thread trace/SPM/perfmon (`SQ_THREAD_TRACE_*`, `RLC_SPM_*`, many `*_PERFCOUNTER*`)
  - DMA/command processor control (`CP_*`, `SDMA*`)

### Dependencies
- Internal consistency dependencies:
  - `register_types.*.fields[].enum_ref` must match entries in `enums`.
  - `register_mappings[].type_ref` must match keys in `register_types`.
- External integration dependency:
  - Downstream Mesa AMD codegen/parsing/state-emission logic relies on these names, offsets, and bit ranges being exact.

### Integration Role
This file is the authoritative GFX11 register metadata layer used by driver-side register programming paths (graphics, compute, perf, tracing). It bridges symbolic state in code to concrete MMIO addresses and packed bitfields.

### Risks / Fragility
- Hardware correctness risk: wrong bit ranges/enum values/offsets can cause silent rendering errors, hangs, or perf issues.
- Reused `type_ref` across many registers improves deduplication but can mask per-register exceptions.
- Many `RESERVED` bits/values: accidental writes may be undefined.
- Large perf-counter matrix (select/config/result regs) is easy to miswire.
- This chunk ends mid-definition (`CP_APPEND_ADDR_HI` field text truncates at `"CAC...`), so schema completeness cannot be confirmed here.

### Study Notes
- In next chunk, verify:
  - Completion of truncated `register_types` entries.
  - No dangling `type_ref` / `enum_ref`.
  - Whether any mapped registers intentionally omit `type_ref` (raw writes) vs missing metadata.
- For practical understanding, trace one flow end-to-end:
  1. Pick a register (e.g., `CB_BLEND0_CONTROL`).
  2. Use `register_mappings` for MMIO offset.
  3. Use `register_types` + `enums` to pack fields.
  4. Compare with command emission path in AMD driver code.
