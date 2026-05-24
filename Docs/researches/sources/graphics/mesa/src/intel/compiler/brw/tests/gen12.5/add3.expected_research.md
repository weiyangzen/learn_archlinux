# Research: sources/graphics/mesa/src/intel/compiler/brw/tests/gen12.5/add3.expected

Source group: `group-021488-e7c7e89f780e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12.5/add3.asm`
- **Purpose:** Handwritten Gen12.5 assembly cases for `add3` to validate parsing/encoding of 3-source integer add forms.
- **Important symbols/config:** Mixes SIMD widths (`add3(8)`, `add3(16)`), signed dword type `D`, immediates (`0x0008UW`), source modifiers (`-`, `(abs)`), and regioning/exec controls (`align1`, `1Q/1H/2H`, dependency tags like `I@2`).
- **Dependencies:** Depends on Intel EU ISA syntax support in Mesa’s `brw` assembler and modifier encoding rules.
- **Integration role:** Input side of an assembler golden test; paired with `add3.expected` to assert exact binary output.
- **Risks/study notes:** Good modifier coverage, but only a few immediates/types and no saturation/flag write variants; failures here usually indicate operand modifier, source order, or control-field packing regressions.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12.5/add3.expected`
- **Purpose:** Golden machine-code bytes for the `add3.asm` instructions.
- **Important symbols/config:** One 16-byte encoded instruction per source line; byte differences reflect exec size, sign/abs modifiers, and instruction-control bits.
- **Dependencies:** Consumed by test harness comparing assembler output bytes against this file.
- **Integration role:** Regression lock for Gen12.5 `add3` encoding stability.
- **Risks/study notes:** Opaque to humans; any ISA spec change or encoder refactor can cause broad diffs that need careful revalidation, not blind rebaseline.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12.5/send.asm`
- **Purpose:** Coverage for `send` instruction assembly across multiple message families and descriptor forms.
- **Important symbols/config:**  
  - Predication/control: `(+f0.0.any8h)`, `(+f0.0.any32h)`, `WE_all`, `1N/1Q/1H`, `@1`, `$N`.  
  - Message targets/types: `ugm`, `slm`, `tgm`, `hdc1`, `rt accel`.  
  - Operations include `load`, `store`, `store_cmask`, `atomic_or`, `fence`, typed surface write, RT accel sends.  
  - Descriptor styles: immediate exdesc/desc hex (`0x...`) and indirect descriptor (`a0.1<0>UD`), plus BTI/SS/bss/ex_bso/flat routing fields.
- **Dependencies:** Relies on descriptor decoding/encoding logic, send operand rules (dst/src lengths), and message-specific field packing for Gen12.5.
- **Integration role:** High-value ISA conformance test for complex send encoding paths.
- **Risks/study notes:** `send` is brittle due to many bitfields; mismatches can come from subtle descriptor layout changes. Test is broad but still sample-based (not exhaustive combinations of mlen/rlen/addressing/cache policies).

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12.5/send.expected`
- **Purpose:** Golden encoded bytes for every `send.asm` case.
- **Important symbols/config:** Encodings capture predication/control bits, register operands, and immediate/indirect descriptor fields; one encoded instruction per line.
- **Dependencies:** Used by byte-for-byte verification in the assembler test harness.
- **Integration role:** Protects against regressions in Gen12.5 `send` message encoding across memory subsystems.
- **Risks/study notes:** Hard to debug directly from hex; practical workflow is mapping failing line back to annotated `.asm` message semantics.

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12.5/swsb.asm`
- **Purpose:** Focused tests for SWSB annotation encoding (`I@`, `F@`, `A@`) across instruction classes.
- **Important symbols/config:**  
  - Repeated `mul` with `I@1..I@7`.  
  - Repeated `mov` with `F@1..F@7`.  
  - Repeated scalar `add` to `a0` with `A@1..A@7`.  
  - Uses `align1`, `1Q`, and `WE_all 1N` forms to isolate dependency-token effects.
- **Dependencies:** Depends on SWSB parser/encoder and class-specific legality (integer/float/addr dependency domains).
- **Integration role:** Tight regression test for scoreboard-distance field packing independent of algorithmic shader logic.
- **Risks/study notes:** Very systematic for distance values 1..7, but does not cover other SWSB constructs (sync tokens, combined forms, larger distances if supported).

### `sources/graphics/mesa/src/intel/compiler/brw/tests/gen12.5/swsb.expected`
- **Purpose:** Golden bytes validating exact SWSB encoding from `swsb.asm`.
- **Important symbols/config:** Progressive byte changes across each 7-line block confirm incremental dependency-distance encoding for `I`, `F`, and `A` forms.
- **Dependencies:** Comparison target for assembler output in test automation.
- **Integration role:** Ensures low-level scheduling metadata encoding remains stable through compiler/assembler changes.
- **Risks/study notes:** Byte-level lock is strong for regression detection but gives little semantic diagnostics; failures should be interpreted alongside the corresponding `.asm` block.

