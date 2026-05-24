## CHUNK Notes: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/send.asm` (chunk `00002/00002`)

### Purpose
This chunk is a dense Gen9 `send` instruction test corpus focused on **message descriptor coverage** rather than shader algorithm logic. It exercises many URB and sampler message forms to verify assembly/disassembly correctness for `send(8)` and `send(16)` encodings.

### Important symbols/configuration
- `send(8)` / `send(16)`: SIMD8 vs SIMD16 message variants.
- URB read patterns:
  - Regular read: `mlen 1 rlen 2/3` with many `MsgDesc` indices (e.g., 33..129).
  - Per-slot read: `0x044a....` and `0x042a....` forms with `mlen 2`, `rlen 2/4`.
  - URB write per-slot EOT: `nullUD ... { ... EOT }` (`rlen 0`), testing thread termination message encoding.
- Sampler message families covered:
  - `sample`, `sample_lz`, `sample_b_c`, `sample_c`, `sampleinfo`, `gather4_c`.
- Surfaces/samplers span multiple IDs (`Surface = 0..15`, `Sampler = 0..7` in this chunk).
- Message payload/response sizes vary (`mlen` from 1 to 11, `rlen` from 1 to 8), intentionally stressing descriptor fields.

### Dependencies
- Intel Gen9 EU ISA `send` encoding rules (descriptor bitfields, execution size constraints).
- Mesa Intel compiler test infrastructure that checks this `.asm` against expected decode/encode behavior.
- Hardware-specific semantics for URB and sampler units.

### Integration role
This file acts as a **regression fixture** for the Intel backend test suite:
- Ensures parser/disassembler keeps annotating message descriptors correctly.
- Guards against backend changes that would break descriptor packing or displayed metadata (surface/sampler IDs, `mlen/rlen`, per-slot/EOT flags).
- Provides broad opcode-shape coverage across sampler and URB transactions in one place.

### Risks
- Hardcoded descriptor immediates are brittle: backend spec updates can require large synchronized fixture updates.
- Heavy register reuse (`g2`, `g10`, `g12`, etc.) could hide accidental overlap issues if tests only validate text round-trip, not execution semantics.
- As a chunked partial view, control-flow/setup context is missing; cannot infer end-to-end shader correctness from this slice alone.

### Study notes
- The hex descriptor immediates track the human-readable annotation closely; decoding these is a good entry point for learning Gen9 message layout.
- Repeated sequences with small immediate deltas (often `+0x10`) show systematic slot/index stepping.
- Compare SIMD8 vs SIMD16 pairs (e.g., `sample`, `sampleinfo`, `gather4_c`) to understand how `mlen/rlen` scale with execution width.
