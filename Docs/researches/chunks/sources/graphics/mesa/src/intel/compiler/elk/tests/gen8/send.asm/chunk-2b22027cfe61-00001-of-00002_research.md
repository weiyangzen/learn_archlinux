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
