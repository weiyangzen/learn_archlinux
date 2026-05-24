## CHUNK Notes — `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/send.asm` (bytes `0-262144`)

### Purpose
- This chunk is a large Gen9 `send` instruction test corpus for Intel BRW/Mesa compiler tooling.
- It exercises decoding/encoding coverage for many message targets and descriptor forms, likely as a golden reference for assembler/disassembler and message descriptor interpretation.

### Important Symbols / Configuration
- Core opcode shape: `send(<exec_size>) <dst> <src> <imm_desc>` with annotated decode comments.
- Frequent control/format flags: `SIMD8`/`SIMD16`, `mlen`, `rlen`, `EOT`, `align1`, `1Q/2Q/1H`, `WE_all`.
- Message families heavily covered:
  - `urb` (read/write, per-slot, masked, many message IDs and offsets).
  - `sampler` (`sample`, `sample_c`, `sample_b_c`, `sample_l`, `sample_l_c`, `sample_d(_c)`, `gather4(_c/_po/_po_c)`, `ld`, `ld_lz`, `ld_mcs`, `ld2dms(_w)`, `lod`, `resinfo`, `sampleinfo`).
  - `hdc0`/`hdc1` and `hdc:ro` (typed/untyped reads, OWORD block read/write, typed/untyped atomics inc/dec).
  - `pi` (perspective/sample-position/per-slot interpolation messages).
  - `gateway` barrier message and `ts/btd` message presence.
- Surface/sampler indices span small and large ranges (including high IDs), plus one `sampler MsgDesc: indirect` using `a0` (indirect descriptor path).

### Dependencies
- Depends on BRW Gen9 ISA/message descriptor decode logic in Mesa Intel compiler test harness.
- Tied to descriptor bitfield definitions for URB/sampler/HDC/gateway/PI message formats.
- Implicit dependency on stable textual formatting of decoded annotations used by tests.

### Integration Role
- Acts as coverage-heavy fixture data for regression testing `send` instruction handling.
- Validates interactions among execution width, payload lengths, message target, and descriptor fields.
- Provides many edge-ish combinations (masked/per-slot URB, EOT variants, typed/untyped atomic/read mixes, indirect sampler desc).

### Risks / Maintenance Concerns
- Very brittle to intentional descriptor formatting changes in disassembly output.
- High-volume repetitive cases are hard to review manually; accidental drift is easy.
- Partial-chunk caveat: this view is truncated mid-instruction (`urb ... rlen 2`), so full-file intent/closure cannot be confirmed from this chunk alone.
- Some cases use special surfaces (e.g., `254`, `253`) and uncommon message forms; if backend semantics change, failures may be noisy and non-local.

### Study Notes
- Read by grouping on message family first (`urb`, `sampler`, `hdc*`, `pi`, `gateway`) rather than linearly.
- Track `mlen/rlen` vs `SIMD8/16` to understand payload scaling patterns.
- For URB blocks, note recurring offset strides (`2/33/65/...`) and masked/per-slot variants as systematic coverage grids.
- For sampler blocks, note progressive surface/sampler sweeps and opcode variants (`sample*`, `gather4*`, `ld*`, `resinfo`) to map descriptor encoding dimensions.
