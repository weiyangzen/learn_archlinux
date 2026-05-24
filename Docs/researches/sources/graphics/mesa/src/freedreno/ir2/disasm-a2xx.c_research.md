# Research: sources/graphics/mesa/src/freedreno/ir2/disasm-a2xx.c

Source group: `group-020927-21958bc3b653`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/ir2/disasm-a2xx.c`

- **Purpose**
  - Implements A2XX shader microcode disassembly for Freedreno IR2.
  - Decodes and prints three instruction families: `CF` (control flow), `ALU`, and `FETCH`.
- **Important symbols/config**
  - Global formatting/debug: `levels[]`, `debug`, `disasm_a2xx_set_debug()`.
  - Decode/print helpers: `print_srcreg()`, `print_dstreg()`, `print_export_comment()`, `print_fetch_*()`, `print_cf_*()`.
  - Opcode metadata tables: `vector_instructions`, `scalar_instructions`, `fetch_types`, `fetch_instructions`, `cf_instructions`.
  - Main entry: `disasm_a2xx(const uint32_t *dwords, int sizedwords, int level, mesa_shader_stage type)`.
- **Dependencies**
  - Local protocol/layout headers: `disasm.h`, `instr-a2xx.h`.
  - Uses `mesa_shader_stage` and A2XX opcode/bitfield definitions.
  - C stdlib/unistd headers for basic runtime and formatting.
- **Integration role**
  - Human-readable inspection tool for compiled A2XX shader binaries in Freedreno.
  - Relies directly on `instr-a2xx.h` bitfield structs/unions as wire-format contract.
- **Risks / caveats**
  - `sizedwords` is unused; malformed/truncated input may be read past bounds.
  - `for (;;)` scan for first `cf_exec()` has no explicit bound check.
  - Several table lookups assume valid opcodes (`fetch_instructions[fetch->opc].fxn` is called unguarded).
  - Behavior depends on packed bitfield layout assumptions (compiler/ABI sensitivity inherited from header).
  - Some semantics are marked uncertain (`// ???`, `if (0) { // XXX ... }`), so output fidelity for rare fields may be incomplete.
- **Study notes**
  - Disassembly order: parse CF first, then follow `EXEC` blocks to ALU/FETCH streams.
  - `exec.serialize` is consumed in 2-bit chunks per issued op (`bit0`: fetch vs alu, `bit1`: sync marker).
  - Export register comments currently hardcoded for a few built-ins (`gl_Position`, `gl_PointSize`, `gl_FragColor`).

---

### `sources/graphics/mesa/src/freedreno/ir2/instr-a2xx.h`

- **Purpose**
  - Defines A2XX instruction encoding schema: enums and packed bitfield structs for ALU/CF/FETCH instructions.
- **Important symbols/config**
  - `PACKED` macro (`__attribute__((__packed__))`).
  - Opcode enums: `instr_scalar_opc_t`, `instr_vector_opc_t`, `instr_cf_opc_t`, `instr_fetch_opc_t`.
  - Core layouts: `instr_alu_t`, `instr_cf_*` + `instr_cf_t`, `instr_fetch_tex_t`, `instr_fetch_vtx_t`, `instr_fetch_t`, `instr_t`.
  - Addressing/allocation/filter enums (`instr_addr_mode_t`, `instr_alloc_type_t`, filter/aniso/arbitrary/sample enums).
- **Dependencies**
  - Includes `fd2_hw.h` for `a2xx_sq_surfaceformat` (`instr_surf_fmt_t` alias).
  - Consumed by disassembler and likely other IR2 tooling using raw microcode decode.
- **Integration role**
  - Canonical low-level ABI-like contract for A2XX instruction bit layout inside this subtree.
  - `disasm-a2xx.c` directly casts dword streams to these types.
- **Risks / caveats**
  - Packed C bitfields are compiler and endianness sensitive; portability risk outside expected toolchains/targets.
  - No visible static size/assert guards for struct layout correctness.
  - Typo-like field name `yeild` is part of API surface and propagates into users.
  - Many reserved/underdocumented fields; correctness depends on external hardware knowledge.
- **Study notes**
  - Track fields by dword comments in each struct; they map directly to hardware packets.
  - Union forms (`src*_reg` vs `src*_reg_byte`) expose different interpretations of same bits.
  - Predicate and addressing fields recur across ALU/FETCH/CF and are key for control semantics.

---

### `sources/graphics/mesa/src/freedreno/ir2/meson.build`

- **Purpose**
  - Build definition for `libfreedreno_ir2` as a static library.
- **Important symbols/config**
  - Target: `static_library('freedreno_ir2', [...])`.
  - Sources include `disasm-a2xx.c`, `instr-a2xx.h`, and `freedreno_xml_header_files`.
  - Build flags: `c_args : [no_override_init_args]`, `gnu_symbol_visibility : 'hidden'`.
  - `build_by_default : false`.
- **Dependencies**
  - Include dirs: `inc_freedreno`, `inc_include`, `inc_src`.
  - No extra Meson `dependencies` listed (empty array).
- **Integration role**
  - Packages IR2 disassembly/instruction definitions for opt-in linking within Mesa/Freedreno build graph.
- **Risks / caveats**
  - Not built by default; regressions can hide unless explicitly enabled/tested.
  - Empty dependency list means all requirements must arrive transitively via includes/global build context.
- **Study notes**
  - If auditing coverage, verify CI/jobs that actually build this optional target.
  - `freedreno_xml_header_files` indicates generated/shared header coupling beyond this directory.

