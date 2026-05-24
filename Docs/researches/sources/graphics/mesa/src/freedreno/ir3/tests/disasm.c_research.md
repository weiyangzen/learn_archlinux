# Research: sources/graphics/mesa/src/freedreno/ir3/tests/disasm.c

Source group: `group-020936-108b0a317e16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/ir3/tests/delay.c`

**Purpose**
- Unit test for IR3 delay-slot legalization behavior (`ir3_legalize`), specifically how many NOP/delay slots are required before a final consumer instruction.
- Uses small hand-written assembly snippets with expected delay counts.

**Important symbols / configuration**
- `TEST(n, ...)`: packs inline assembly text and expected delay into `tests[]`.
- `tests[]`: curated hazard scenarios (ALU/SFU dependencies, repeats `(rptN)`, relative source markers `(r)`, unrelated sources).
- `parse_asm()`: parses assembly into `ir3_shader`; hard-fails on parser errors.
- `fixup_wrmask()`: sets src/dst `wrmask` for instructions before legalization; required because delay calculation depends on correct masks.
- `calc_nops()`: walks backward from end and counts inserted `OPC_NOP` repeats plus ALU `instr->nop`.
- Device setup in `main()`: fixed `.gpu_id = 630` (Adreno 6xx-style target for this test).

**Dependencies**
- IR3 compiler/assembler/shader APIs: `ir3.h`, `ir3_assembler.h`, `ir3_shader.h`.
- Freedreno device info path: `fd_dev_id`, `fd_dev_info_raw`.
- IR iteration macros (`foreach_instr_*`, `foreach_src`) and opcode helpers (`is_alu`, `is_meta`).

**Integration role**
- Regression guard for scheduler/legalizer hazard logic.
- Validates that legalization output matches expected pipeline stalls for representative dependency patterns.
- Complements disasm/asm tests by focusing on post-parse scheduling correctness.

**Risks / limitations**
- `fixup_wrmask()` is intentionally simplistic; comment notes tex/mem src/dst shape is not fully modeled.
- Only tests one GPU family (`630`), so cross-generation timing differences are not exercised.
- `calc_nops()` only counts delay before the selected last non-meta instruction; does not validate whole-program scheduling quality.
- Test expectations are literal integers; algorithm changes may require broad expectation updates.

**Study notes**
- Good entry point for understanding IR3 hazard modeling assumptions around `wrmask`, repeat semantics, and nop insertion.
- The `(rptN)` and `(r)` cases are key for understanding per-lane/relative-source timing treatment.


## `sources/graphics/mesa/src/freedreno/ir3/tests/disasm.c`

**Purpose**
- Large round-trip ISA test for IR3:
1. Decode binary instruction -> disassembly string.
2. Parse expected disassembly -> encode binary.
3. Compare both against expected vectors.
- Covers many categories (`cat0`..`cat7`) and generations (4xx/5xx/6xx/7xx/8xx).

**Important symbols / configuration**
- Macros `INSTR_4XX/5XX/6XX/7XX/8XX` and `_RAW`: compact test vector constructors.
- `struct test`: fields for target (`gpu_id`/`chip_id`), source form (`instr` text hex pair or `instr_raw`), expected disasm string, and `parse_fail`.
- `tests[]`: extensive corpus from dEQP traces, blob observations, and custom crafted edge cases.
- `add_generated_tests()`: programmatically adds offset-variant `stib.b` / `ldib.b` tests to expand coverage.
- `trim()`: normalizes trailing newline from disasm output.
- `main()`:
  - Builds `all_tests` via `u_vector`.
  - Decodes with `ir3_isa_disasm(..., isa_decode_options{show_errors=true,no_match_cb=print_raw})`.
  - Lazily caches per-chip compilers (`compilers[10]`) and assembles expected text via `ir3_parse_asm`.
  - Reports decode/asm/encode failures separately and prints bit-diff hints for single-bit mismatches.

**Dependencies**
- Mesa util helpers: `util/macros.h`, `util/u_vector.h`, `util_bitcount64`, `ffs`.
- IR3 frontend/backend: parser, compiler creation, shader variant binary access.
- ISA decoder: `freedreno/isa/ir3-isa.h`.
- Memory helpers: `ralloc_context`, `ralloc_asprintf`.

**Integration role**
- Core compatibility/regression suite for textual ISA representation and binary encoding stability.
- Acts as a safety net when changing parser grammar, disassembler formatting, opcode tables, or generation-specific decode logic.
- Also documents known blob-vs-Mesa disasm differences inline.

**Risks / limitations**
- String equality makes tests sensitive to formatting/token spelling changes even when semantics are unchanged.
- Some expected deviations are gated by comments / `#if 0`, indicating known “dontcare” bits and unresolved encoding differences.
- `compilers[10]` indexes by `dev_info->chip`; assumes chip enum range fits fixed array.
- Coverage is broad but still example-driven; unrepresented opcode/flag combinations may regress undetected.
- Summary denominator prints use `ARRAY_SIZE(tests)` (static set) even though generated tests are added dynamically.

**Study notes**
- Best single file to learn IR3 textual syntax conventions across generations.
- The mix of real-world dEQP-derived vectors plus synthetic edge cases is useful for identifying parser/disassembler boundary behavior.
- Single-bit diff reporting is handy for debugging encoder field placement mistakes quickly.

