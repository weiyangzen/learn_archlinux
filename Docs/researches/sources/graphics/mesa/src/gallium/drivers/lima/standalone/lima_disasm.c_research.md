# Research: sources/graphics/mesa/src/gallium/drivers/lima/standalone/lima_disasm.c

Source group: `group-021062-b9e471f85c49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/lima/standalone/lima_disasm.c`

### Purpose
Standalone CLI utility (`lima_disasm`) that reads an MBS1 shader binary container, extracts the `DBIN` chunk, and disassembles it for Lima/Mali legacy GPUs:
- Fragment path: per-instruction decode via `ppir_disassemble_instr`
- Vertex path: whole-program decode via `gpir_disassemble_program`

### Important Symbols / Configuration
- `print_usage()`:
  - Supports only `--help` and a positional `FILE`.
- `mbs_chunk` (`__packed__`):
  - 4-byte chunk tag + 32-bit chunk size.
- `extract_shader_binary(char *filename, uint32_t *size, bool *is_frag)`:
  - Validates `MBS1` header.
  - Detects shader container type: `CFRA` (fragment) or `CVER` (vertex).
  - Skips version field, iterates chunks until `DBIN`, returns raw binary + size.
- `main(...)`:
  - Parses args, calls extractor, routes to PPIR or GPIR disassembler.

### Dependencies
- Mesa utility allocator: `util/ralloc.h` (`ralloc_size`, `ralloc_free`).
- Lima IR/disasm headers:
  - `ir/pp/codegen.h` (fragment disasm types/functions)
  - `ir/gp/codegen.h` (vertex disasm types/functions)
- Standard C libs: stdio/string/stdint/err.

### Integration Role
- Developer-facing diagnostic tool under `standalone/`.
- Bridges serialized shader binaries (MBS1 format) and human-readable instruction output.
- Useful for reverse-engineering, compiler/debug validation, and shader inspection outside full driver runtime.

### Risks / Gaps
- File handle leak: `fopen` result is never `fclose`d on success or error paths.
- Minimal format validation:
  - Assumes simple layout and “single shader” case.
  - Does not verify nested chunk boundaries against parent sizes.
- Trusts chunk sizes from file:
  - Potential oversized allocation (`ralloc_size`) and unsafe `fseek`.
- Error text inconsistency: reports `"CBIN segment not found!"` while searching for `DBIN`.
- Fragment loop assumes well-formed control words (`ctrl->count`), no explicit guard against zero/invalid count.

### Study Notes
- Good entry point for understanding Lima disassembly flow separation:
  - PPIR instruction-stream walking vs GPIR program-level decode.
- The block comment documents MBS1 chunk hierarchy and intended future parsing scope; this is intentionally a partial parser that only extracts executable payload (`DBIN`).

