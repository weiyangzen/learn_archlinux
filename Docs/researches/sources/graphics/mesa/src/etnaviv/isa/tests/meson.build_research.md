# Research: sources/graphics/mesa/src/etnaviv/isa/tests/meson.build

Source group: `group-020910-ece785738271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/etnaviv/isa/tests/disasm.cpp`

**Purpose**
- Parameterized GoogleTest suite validating Etnaviv ISA disassembly correctness from raw 128-bit instruction words.
- Secondary round-trip check (when parser is enabled): `disasm -> parse -> assemble` should reproduce original encoding, except explicitly flagged edge cases.

**Important symbols / configuration**
- `disasm_state`: test vector container with `bin[4]`, expected `disasm` string, and `flags`.
- `FLAG_FAILING_PARSE`, `FLAG_FAILING_ASM`: known limitations tracked per case.
- `DisasmTest` fixture:
  - Uses `isa_decode_options{ .show_errors = true, .branch_labels = false }`.
  - Calls `etnaviv_isa_disasm(..., 16, ...)` (16-byte instruction size) into `fmemopen` buffer.
- `TEST_P(DisasmTest, basicOpCodes)`:
  - `EXPECT_STREQ` against exact disassembly text (format-sensitive).
  - Under `#ifndef HAVE_ETNAVIV_NO_PEST`, runs `isa_parse_str`, validates parse success/failure by flags, optionally reassembles via `isa_assemble_instruction`, and compares all 4 words.
- Large `INSTANTIATE_TEST_SUITE_P` sets cover opcode families and hardware-observed patterns (`Default`, `Opcodes`, `Branch`, `Threads`, `LoadStoreVariants`, `InfNaN`, etc.).

**Dependencies**
- Internal ISA APIs: `etnaviv/isa/asm.h`, `etnaviv/isa/etnaviv-isa.h`, `etnaviv/isa/isa.h`.
- GoogleTest framework.
- Parser path depends on pest-enabled build (`HAVE_ETNAVIV_NO_PEST` disables parse/asm validation block).

**Integration role**
- Regression net for decoder string output and (optionally) parser/encoder consistency.
- Encodes real-world instruction samples (comments cite dEQP/glmark/opencl runs and GPU generations), so it anchors behavior across GC2000/3000/7000/8000-era variants.

**Risks / fragility**
- Exact string matching means spacing/newline/text-format tweaks can break tests even if semantic decode is unchanged.
- Fixture allocates `disasm_output` with `malloc` and does not show `free`/`fclose`; test-lifetime leak risk (small but present).
- `fmemopen` failure path returns early without setting deterministic fallback output; assertion behavior may become unclear.
- Many vectors marked `FLAG_FAILING_*` indicate known parser/assembler coverage gaps that can hide regressions in those areas.
- Duplicate branch test vector appears in `Branch` suite (intentional or redundant).

**Study notes**
- Good map of opcode naming conventions (`.pack`, type suffixes, rounding modes, thread suffixes `.t0/.t1`, memory qualifiers like `.local`, `.ls2`, `.denorm`).
- Useful reference for immediate literal formatting (`s20/u20/f16/f20`, `inf/nan` rendering, sign/abs syntax).
- “dontcare bits” comments document non-roundtrippable encodings; these are key when reconciling disasm vs canonical asm encoding.

---

## FILE: `sources/graphics/mesa/src/etnaviv/isa/tests/meson.build`

**Purpose**
- Registers the Etnaviv ISA disassembly unit test executable in Meson test infrastructure.

**Important symbols / configuration**
- `test('etnaviv_isa_disasm', executable(...))`.
- Executable name: `etnaviv_disasm`, source: `disasm.cpp`.
- `cpp_args: [pre_args]` propagates project-wide preprocessor/compiler args.
- Include dirs: `inc_etnaviv`, `inc_src`.

**Dependencies**
- `dependencies`: `idep_gtest`, `idep_etnaviv_enums_h`, `idep_libetnaviv_decode`.
- `link_with`: `libetnaviv_isa_rs`, `libetnaviv_encode`.

**Integration role**
- Connects test source to Mesa/Etnaviv build graph so CI/local `meson test` can execute decoder/parser/assembler validation.

**Risks / fragility**
- Tight coupling to internal libs means symbol or library split changes can break linkage.
- Behavior differs by build options affecting parser availability (`HAVE_ETNAVIV_NO_PEST` in source), so test coverage can vary per configuration.

**Study notes**
- Confirms this test is intended as a compiled C++ unit test against production decode/encode libraries, not a standalone fixture with mocks.

