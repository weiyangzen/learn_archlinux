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

