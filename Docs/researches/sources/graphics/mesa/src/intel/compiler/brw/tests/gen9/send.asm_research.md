# Research: sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/send.asm

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/send.asm`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/send.asm/chunk-3ae48194e7cc-00001-of-00002_research.md` |
| 2 | 262144-287569 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/compiler/brw/tests/gen9/send.asm/chunk-3ae48194e7cc-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3ae48194e7cc-00001-of-00002`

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

### Chunk 2: `chunk-3ae48194e7cc-00002-of-00002`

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
