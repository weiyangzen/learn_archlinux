# Research: sources/graphics/mesa/src/etnaviv/isa/static_rules.pest

Source group: `group-020909-e0b6e6918d82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/etnaviv/isa/.clang-format`
- **Purpose:** Local formatting policy for ISA subdir C/C++-style files.
- **Important config:** Inherits parent style, keeps formatting enabled, `ColumnLimit: 100`, `BreakStringLiterals: false`, aligns consecutive bitfields.
- **Integration role:** Helps keep packed bitfield structs/macros readable and stable across contributors.
- **Risks / study notes:** Bitfield alignment formatting can hide semantic bitfield-order portability issues; style consistency does not guarantee ABI safety.

## `sources/graphics/mesa/src/etnaviv/isa/api.rs`
- **Purpose:** Rust FFI surface exposing parser entry points to C (`isa_parse_str`, `isa_parse_file`) plus result destruction.
- **Important symbols:** `isa_parse` shared unsafe helper; `etna_asm_result` lifecycle; `isa_asm_result_destroy`.
- **Dependencies:** `crate::parser::*`, `crate::util::EtnaAsmResultExt`, `isa_bindings`, `CStr`/`c_char`.
- **Integration role:** Bridge between Rust parser and C tooling (`assembler.c`/other C callers).
- **Risks / study notes:** `isa_asm_result_destroy` assumes non-null valid pointer from this API; passing invalid/null pointer is UB. UTF-8 conversion failure handled as parse failure.

## `sources/graphics/mesa/src/etnaviv/isa/asm.h`
- **Purpose:** Core C data model for parsed/assembled instructions and parser result.
- **Important symbols:** `ETNA_NUM_SRC`, swizzle macros, `etna_inst_dst`, `etna_inst_tex`, `etna_inst_src` union (register/immediate view), `etna_inst`, `etna_asm_result`.
- **Dependencies:** `etnaviv/isa/enums.h` for generated enums.
- **Integration role:** Shared ABI contract between generated encoder/decoder, Rust bindgen bindings, and C tools.
- **Risks / study notes:** Packed bitfields/unions are compiler- and endianness-sensitive; any layout drift breaks Rust bindgen interop and encode/decode correctness.

## `sources/graphics/mesa/src/etnaviv/isa/assembler.c`
- **Purpose:** CLI assembler: parse text ISA, encode to 128-bit instruction words, optionally disassemble for verification.
- **Important symbols:** `pre_instr_cb`, `store`, `main`, `util_dynarray`, `isa_parse_file`, `isa_assemble_instruction`, `etnaviv_isa_disasm`.
- **Dependencies:** parser/FFI (`isa.h`), encoder (`isa_assemble_instruction`), decoder library (`etnaviv_isa_disasm`), Mesa util dynarray.
- **Integration role:** End-user tool and test harness for parser+encoder pipeline.
- **Risks / study notes:** Minimal I/O error diagnostics; no arg count guard before parsing options; assumes parse API always returns non-null result pointer.

## `sources/graphics/mesa/src/etnaviv/isa/bindings.h`
- **Purpose:** Thin header used as bindgen input.
- **Important symbols:** Includes only `asm.h`.
- **Dependencies:** `asm.h` and generated enums transitively.
- **Integration role:** Controls which C types become `isa_bindings.rs`.
- **Risks / study notes:** Expanding this header broadens Rust ABI surface unintentionally.

## `sources/graphics/mesa/src/etnaviv/isa/disasm.c`
- **Purpose:** Minimal CLI disassembler for binary instruction streams.
- **Important symbols:** `pre_instr_cb`, `main`, `os_read_file`, `etnaviv_isa_disasm`.
- **Dependencies:** Mesa `util/os_file.h`, generated decode interface (`etnaviv-isa.h`).
- **Integration role:** Standalone decode/inspection tool.
- **Risks / study notes:** No argv length/null checks and no read failure checks before disasm call.

## `sources/graphics/mesa/src/etnaviv/isa/encode.c`
- **Purpose:** Wrapper around generated encode logic.
- **Important symbols:** `__instruction_case` opcode selector hook; `isa_assemble_instruction`.
- **Dependencies:** `encode.h` (generated from XML), `asm.h`, `isa.h`.
- **Integration role:** Converts `etna_inst` to 4 dwords via generated `encode__instruction` + `store_instruction`.
- **Risks / study notes:** `encode_state` is empty placeholder; future stateful encodings may require non-null state/plumbing updates.

## `sources/graphics/mesa/src/etnaviv/isa/enums.h.py`
- **Purpose:** Generates C enum header from ISA XML definitions.
- **Important symbols:** Mako template, `ISA(args.xml)` from compiler `isaspec`, enum name/value normalization, synthetic `opc` enum generation.
- **Dependencies:** Python `mako`, local `compiler/isaspec` Python module.
- **Integration role:** Produces `enums.h` consumed by `asm.h` and bindgen.
- **Risks / study notes:** Name normalization strips chars (`.[]#`), so collisions are possible if XML names converge post-normalization.

## `sources/graphics/mesa/src/etnaviv/isa/etnaviv.xml`
- **Purpose:** Authoritative ISA specification: bit layouts, enums, templates, display forms, encode mappings, opcode catalog.
- **Important symbols/config:** `#instruction` base bitset; derived fields (`TYPE`, `THREAD`); many extending bitsets for ALU/TEX/CF/load-store forms; opcode definitions via bit patterns.
- **Dependencies:** Consumed by `isaspec` encode/decode generators, Rust proc-macro grammar generator, enum generator.
- **Integration role:** Single source of truth driving both assembler parser grammar and binary encode/decode behavior.
- **Risks / study notes:**  
  - Contains suspicious map typos like `rc->src[...]` (likely `src->...`) in several `<encode>` blocks.  
  - At least one expression/macro reference appears inconsistent (`#instruction-has-src0` use context-dependent).  
  - Large inheritance graph means subtle metadata/valid_src mismatch can silently alter parser forms.  
  - Spelling issues (`unkown`) may propagate to generated identifiers/rules.

## `sources/graphics/mesa/src/etnaviv/isa/isa.h`
- **Purpose:** Public C header for assembler-facing API.
- **Important symbols:** `isa_assemble_instruction`, parse/destroy externs, forward declarations.
- **Dependencies:** `compiler/isaspec/isaspec.h`.
- **Integration role:** C-side stable interface for encode and Rust parse bridge.
- **Risks / study notes:** Header promises C ABI for Rust-built functions; signature/ownership mismatches would be high impact.

## `sources/graphics/mesa/src/etnaviv/isa/isa.rs`
- **Purpose:** Rust model for parsed XML ISA metadata used by proc-macro codegen.
- **Important symbols:** `ISA`, `Bitset`, `BitSetEnum`, `BitsetTemplate`, `collect_meta`, `load_from_document`.
- **Dependencies:** `roxmltree`, `indexmap`, `HashMap`.
- **Integration role:** Provides ordered bitset/enum/template view and inherited metadata resolution for grammar generation.
- **Risks / study notes:** `collect_meta` silently stops on missing parent bitset; no cycle detection in `extends` chain.

## `sources/graphics/mesa/src/etnaviv/isa/isa_proc.rs`
- **Purpose:** Procedural macro generating pest grammar and `FromPestRule` impls from ISA XML at compile time.
- **Important symbols:** `#[derive(IsaParser)]`, `parse_derive`, `generate_peg_grammar_*`, `to_upper_camel_case`, generated `FromPestRule` for enums/opcodes.
- **Dependencies:** `syn`, `quote`, `proc_macro2`, `pest_generator`, `roxmltree`, local `isa.rs`.
- **Integration role:** Eliminates manual grammar drift by synthesizing parser rules directly from XML ISA metadata.
- **Risks / study notes:** Panics at compile time on malformed attrs/XML; `to_upper_camel_case` behavior with underscores differs by mode and may produce non-intuitive rule names.

## `sources/graphics/mesa/src/etnaviv/isa/lib.rs`
- **Purpose:** Rust crate module root.
- **Important symbols:** `mod api; mod parser; mod util;`
- **Dependencies:** Internal modules only.
- **Integration role:** Assembles Rust FFI parser crate linked into C tool.
- **Risks / study notes:** No public Rust API surface here; everything intended for FFI/export.

## `sources/graphics/mesa/src/etnaviv/isa/meson.build`
- **Purpose:** Full build graph for ISA artifacts, C libs/tools, Rust proc-macro crate, bindgen output, and conditional tool enablement.
- **Important config:** Custom targets for `etnaviv-isa.{c,h}`, `enums.h`, `encode.h`; Rust deps (`indexmap`, `roxmltree`, `syn`, `pest*`); `with_tools.contains('etnaviv')` gating.
- **Dependencies:** Meson toolchain, `isaspec` generators, Python, Rust crates, Mesa internal libs.
- **Integration role:** Connects XML source-of-truth to generated C/Rust code and final executables (`etnaviv-assembler`, `etnaviv-disasm`).
- **Risks / study notes:** Build behavior bifurcates on `with_tools`; fallback dummy Rust library can mask missing parser stack in some configs.

## `sources/graphics/mesa/src/etnaviv/isa/parser.rs`
- **Purpose:** Runtime assembler parser: pest parse tree -> `etna_inst` population, including immediate handling and flags.
- **Important symbols:** `Isa` derived parser, `process`, `fill_source/destination/tex`, `f32_to_f16_fallback`, `asm_process_str/file`.
- **Dependencies:** `pest`, generated `Rule` and `FromPestRule` impls via proc-macro, bindgen types (`isa_bindings`), `EtnaAsmResultExt`.
- **Integration role:** Core conversion from assembly text format to C ABI instruction array consumed by encoder.
- **Risks / study notes:** Heavy `unwrap`/`panic` usage can abort on malformed/internal mismatches; `asm_process_file` uses `expect` and can panic on file I/O; union field writes rely on bindgen layout correctness.

## `sources/graphics/mesa/src/etnaviv/isa/static_rules.pest`
- **Purpose:** Base pest grammar primitives and lexical rules; proc-macro appends generated enum/opcode rules.
- **Important symbols:** flag tokens (`.sat`, `.hp`, etc.), `SrcRegister` forms, immediate literal families (`:f20/:f16/:s20/:u20`), destination/source/texture/target forms.
- **Dependencies:** Consumed by `isa_proc.rs` during macro expansion.
- **Integration role:** Supplies reusable terminals and operand syntax while XML-derived code defines instruction-level grammar.
- **Risks / study notes:** `Target = { ASCII_DIGIT* }` allows empty target token; permissiveness may accept malformed CF instructions unless constrained elsewhere.

## `sources/graphics/mesa/src/etnaviv/isa/util.rs`
- **Purpose:** Memory-management helpers for `etna_asm_result` across Rust/C boundary.
- **Important symbols:** `EtnaAsmResultExt` trait; `set_error`, `append_instruction`, `dealloc_error`, `dealloc_instructions`.
- **Dependencies:** `CString`, `ManuallyDrop`, raw pointer/Vec raw-parts reconstruction, bindgen structs.
- **Integration role:** Ensures parser can accumulate instructions/errors in C-owned struct and later free safely via destroy API.
- **Risks / study notes:** Safety depends on strict ownership discipline; calling dealloc with corrupted `{ptr,len,cap}` is catastrophic. `CString::new` rejects interior NUL and will panic.

