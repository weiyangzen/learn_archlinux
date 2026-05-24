# Research: sources/graphics/mesa/src/panfrost/genxml/test/cs_builder.cpp

Source group: `group-021736-b6ade5f59b64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/genxml/test/cs_builder.cpp`

**Purpose**
- GoogleTest unit coverage for Panfrost command-stream builder behavior (`cs_builder`), focused on exact 64-bit instruction encoding and patching/synchronization side effects.
- Validates that high-level builder helpers (`cs_move32_to`, `cs_if`, `cs_while`, `cs_maybe`, load/store ops) produce expected binary words in `output`.

**Important symbols / configuration**
- Test fixture `CsBuilderTest`:
  - Allocates `output` buffer (`MAX_OUTPUT_SIZE = 512` words).
  - Initializes builder via `cs_builder_init` with:
    - `nr_registers = 96`
    - `nr_kernel_registers = 4`
  - Uses `cs_buffer { cpu=output, gpu=0x0, capacity=MAX_OUTPUT_SIZE }`.
- Finalization: `cs_builder_fini(&b)` in destructor.
- Core assertion pattern:
  - `EXPECT_EQ(b.root_chunk.size, ARRAY_SIZE(expected))`
  - `EXPECT_U64_ARRAY_EQUAL(output, expected, ARRAY_SIZE(expected))`

**Dependencies**
- Internal API: `cs_builder.h` (builder structs/macros/helpers, Mali condition enums).
- Test frameworks:
  - `gtest/gtest.h`
  - `mesa-gtest-extras.h` (`EXPECT_U64_ARRAY_EQUAL`, likely `ARRAY_SIZE` support).

**Integration role**
- Acts as a regression safety net for codegen semantics in Panfrost CS builder, especially:
  - Control-flow patching (`cs_maybe` + `cs_patch_maybe`, nested/early patch cases).
  - Branch offset correctness across `if`/`while`/`break`/`continue`.
  - Load/store hazard tracking and insertion of `WAIT` instructions across loops and optional blocks.
- Protects low-level GPU command correctness by checking concrete encoded words, not just structural behavior.

**Key covered behaviors**
- Basic immediate move encoding (`MOVE32`).
- Optional block patching:
  - unpatched `maybe` emits `NOP`;
  - patched `maybe` replaces it with inner instructions;
  - nested block and early patch timing both validated.
- Loop LS-tracker logic:
  - WAIT insertion/removal depending on register hazard relevance.
  - Distinct handling for `continue` vs `break`.
  - Condition-register interactions requiring extra WAIT.
- `cs_maybe` + load flush semantics:
  - Loads started outside maybe must still flush when read both inside and outside.
  - Loads started inside maybe flushed at block end, with expected outside behavior.

**Risks / fragility**
- Hardcoded raw opcodes make tests sensitive to intentional encoding changes; updates require coordinated expected-value refresh.
- Memory management issue in fixture: `output` is allocated with `new[]` but freed with `delete` (should be `delete[]`), which is undefined behavior.
- Coverage is example-based; complex interleavings of hazards/patching may still be untested.
- Uses `gpu=0x0` mock-like setup; does not validate runtime GPU address interactions.

**Study notes**
- For understanding builder internals, map each expected word comment to corresponding helper call order to infer patch/branch layout rules.
- Use these tests as executable documentation of hazard policy:
  - when WAIT is inserted pre/post loop edges,
  - how maybe-block uncertainty affects flush behavior.
- If modifying CS encoding or hazard logic, start by classifying changes into:
  - semantic changes (should alter expectations),
  - refactors (should preserve exact expectations).

