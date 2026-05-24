# Research: sources/graphics/mesa/src/intel/compiler/elk/tests/gen8/send.asm

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/intel/compiler/elk/tests/gen8/send.asm`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/compiler/elk/tests/gen8/send.asm/chunk-2b22027cfe61-00001-of-00002_research.md` |
| 2 | 262144-365487 | `Docs/researches/chunks/sources/graphics/mesa/src/intel/compiler/elk/tests/gen8/send.asm/chunk-2b22027cfe61-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2b22027cfe61-00001-of-00002`

## `sources/graphics/mesa/src/intel/compiler/elk/tests/gen8/send.asm` (chunk 1/2)

### Purpose
This chunk is a dense **Gen8 `send` instruction corpus** for ELK/Mesa tests. It appears to act as golden assembly coverage for message descriptor decoding/encoding across major send targets.

### Important Symbols / Configuration Seen
- Core opcode form: `send(<exec_width>) dst src0 <desc>` and one 4-operand indirect form using `a0`.
- Execution widths heavily covered: `8`, `16`, and some `32`.
- Control/flags coverage: `EOT`, `WE_all`, predicate gating `(+f1.0)`, regioning/alignment (`align1`, `1Q`, `2Q`, `1H`, `2H`).
- Message classes covered in comments/decodes:
  - `urb` (read/write, masked, per-slot, varied channel/msg indices, varied `mlen/rlen`)
  - `sampler` (`sample`, `sample_b`, `sample_c`, `sample_l`, `sample_d`, `sample_l_c`, `sample_b_c`, `sample_d_c`, `gather4`, `gather4_c`, `gather4_po`, `gather4_po_c`, `ld`, `lod`, `resinfo`, `sampleinfo`, `ld_mcs`, `ld2dms`)
  - `dp data 1` untyped/typed reads, writes, atomics (`inc/dec/add/or/xor/and/umin/umax/imin/imax/mov/cmpwr`)
  - `const`, `gateway (barrier msg)`, `pixel interp`, `thread_spawner`, `data` (OWORD write, mfence)
- Broad descriptor-space sweeps:
  - Many `Surface`/`Sampler` IDs (including high IDs and pairs that vary together).
  - Systematic URB message index sweeps (including long runs for read/write variants).
  - Many “invalid DP DC0 message type value 16” decodes, likely intentional negative coverage.

### Dependencies
- Depends on ELK Gen8 assembler/disassembler semantics and the test harness that compares decoded message annotations.
- Implicitly depends on Intel message descriptor bitfield decoding logic for URB/sampler/dataport/gateway/pixel-interp paths.

### Integration Role
- Serves as regression coverage for **send descriptor decode correctness** and likely round-trip stability.
- Exercises normal and edge/invalid encodings in one place, so backend changes in message decode tables/bitfield extraction are caught early.

### Risks / Fragility
- Highly brittle to intentional decode-string changes (comment text/golden output drift).
- Architecture-specific: assumptions are Gen8-specific and may be misread if reused for later gens.
- Large repetitive sweeps are easy to break with subtle descriptor bitfield refactors.
- Invalid-message cases are useful but can cause noisy failures if test expectations are not tightly versioned.

### Study Notes
- Treat this as a **coverage matrix**, not algorithmic code.
- Best way to study:
  1. Group by message class (`urb`, `sampler`, `dp data`, etc.).
  2. For each class, map immediate descriptor (`0x...`) bits to decoded fields (`Surface`, `Sampler`, op, `mlen/rlen`).
  3. Track how exec width (`8/16/32`) changes payload/result lengths.
  4. Isolate intentionally invalid cases as negative tests, not bugs in this file.
- Chunk ends mid-stream, so final coverage conclusions require chunk 2.

### Chunk 2: `chunk-2b22027cfe61-00002-of-00002`

### `sources/graphics/mesa/src/intel/compiler/elk/tests/gen8/send.asm` (chunk `2b22027cfe61-00002-of-00002`)

- **Purpose**
  - This chunk is a dense conformance corpus for Gen8 `send` instruction decoding/printing, especially message descriptor interpretation across dataport, sampler, and URB paths.
  - It appears designed to exercise both valid and intentionally invalid message encodings so assembler/disassembler logic can be regression-tested.

- **Important symbols/configuration seen**
  - Core op forms: `send(8)` and `send(16)` with `align1`, `1Q/2Q/1H`, optional predicate `(+f1.0)`, and `WE_all`.
  - Payload/result controls: `mlen`, `rlen`, destinations like `gN` or `null`, and `EOT` on terminal URB writes.
  - Descriptor immediates (e.g. `0x021c00xx`, `0x041a....`, `0x0a4b....`) are heavily varied to sweep decode tables.
  - Major message families covered:
    - **DP/DC0 invalid decode cases** (`*** invalid DP DC0 message type value ...`) across wide value ranges.
    - **URB** read/write, per-slot, masked/unmasked, many message IDs (broad sequential coverage).
    - **DP data port typed/untyped** reads/writes and atomic ops (`add`, `umin`, `umax`, `and`, `or`, `xor`, `mov`, `cmpwr`, `inc`).
    - **Sampler** ops: `sample`, `sample_d`, `sample_d_c`, `sample_b_c`, `sample_l`, `sample_c`, `gather4`, `gather4_c`, `gather4_po_c`, `ld2dms`, `ld_mcs`, `sampleinfo`.
  - Surface/sampler indices are swept broadly (including high/edge-looking values like surface `254` in untyped atomic test).

- **Dependencies and integration role**
  - Depends on Gen8 ISA/message-descriptor definitions and Mesa ELK test infrastructure that validates textual decode output.
  - Integrates as a golden-like assembly test input/output region for compiler backend tooling (send encode/decode, annotation printer, parser stability).

- **Risks / maintenance concerns**
  - **High brittleness by design**: any legit decode wording/table change can break expected outputs.
  - “Invalid message type” lines are intentional test vectors; easy to misread as functional failures.
  - Generation specificity (Gen8) means reuse on other gens can cause false mismatches.
  - Chunk-only view has no surrounding test harness context, so pass/fail intent must be inferred from patterns.

- **Study notes**
  - Read this as a **matrix test**: same op class across SIMD width, mask, surface/sampler IDs, and payload sizes.
  - URB sequences show systematic slot/message-id coverage and EOT termination behavior.
  - Useful anchor for learning: compare paired SIMD8 vs SIMD16 forms to see expected `mlen/rlen` scaling and descriptor changes.
