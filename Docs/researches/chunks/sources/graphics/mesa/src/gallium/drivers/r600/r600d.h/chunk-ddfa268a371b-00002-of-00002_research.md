## `sources/graphics/mesa/src/gallium/drivers/r600/r600d.h` (chunk `ddfa268a371b-00002-of-00002`)

### Purpose
This chunk is a hardware definition block for the Gallium `r600` driver: register addresses, bitfield pack/unpack macros, shader texture opcode IDs, DMA packet encoding helpers, and fixed resource-ID offsets. It is used as low-level ABI glue between driver command emission code and AMD R6xx/Evergreen-era GPU packet/register formats.

### Important symbols and configuration
- `R_028E30..R_028E7C_PA_CL_UCP{1..5}_{X,Y,Z,W}`: user clip-plane coefficient registers.
- `R_038000..R_038018_RESOURCE0_WORD{0..6}`: texture/resource descriptor word register block.
- `R_028140/144`, `R_028180/184`, `R_0281C0`: ALU constant buffer size registers for PS/VS/GS.
- `R_028940/944`, `R_028980/984`, `R_0289C0`: ALU constant cache registers for PS/VS/GS.
- `R_03CFF0`, `R_03CFF4`, `R_03E200`: SQ base/start/loop constant control registers.
- `SQ_TEX_INST_*` constants: texture instruction opcode IDs (`LD`, `SAMPLE*`, comparison sample variants, gradients, etc.).
- `EG_0802C_GRBM_GFX_INDEX` and `S_0802C_*`: engine/instance selection and broadcast-write control bitfields.
- `CM_R_028AA8_IA_MULTI_VGT_PARAM` and `S_/G_/C_028AA8_*`: primitive group and wave/EOP switching controls.
- `DMA_PACKET(cmd,t,s,n)` and packet types (`WRITE`, `COPY`, `IB`, `SEMAPHORE`, `FENCE`, etc.): async DMA command header composition.
- `R600_FETCH_CONSTANTS_OFFSET_{PS,VS,FS,GS}`: fixed resource-ID ranges by shader stage.

### Dependencies
- Consumed by command submission / packet emission paths in the `r600` Gallium driver.
- Requires callers to understand hardware generation constraints (e.g., `DMA_PACKET_CONSTANT_FILL` marked “7xx only”).
- Relies on conventional `S_` (set), `G_` (get), `C_` (clear-mask) macro style used across AMD register headers.

### Integration role
- Centralizes numeric constants so higher-level state emitters can build PM4/DMA streams and register writes without hardcoding magic values.
- Enables stage-specific constant/resource indexing consistency across PS/VS/FS/GS programming.
- Supports multi-SE/instance targeting behavior through `GRBM_GFX_INDEX` helpers.

### Risks and pitfalls
- Partial chunk starts mid-token (`CL_UCP0_W ...`), so one preceding define appears truncated; consumers should verify full file context.
- Macro misuse risk: wrong field width/shifts in `S_*` helpers can silently program invalid hardware state.
- Hardware-gen mismatch risk (using 7xx-only packet types on unsupported ASICs).
- Offset constants are tightly coupled to hardware/driver conventions; accidental changes can corrupt shader resource binding.

### Study notes
- Treat this file as authoritative numeric protocol data, not algorithmic logic.
- When reading emitter code, map each packet/register write back to these symbols to confirm intended engine/stage targeting.
- Focus first on `DMA_PACKET`, `IA_MULTI_VGT_PARAM`, and `SQ_TEX_INST_*` groups; they are high-impact for draw/texture behavior and debugging command streams.
