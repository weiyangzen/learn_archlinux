# Research: sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_shader_dump.c

Source group: `group-021149-ae668c986678`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_dump.c`
- **Purpose:** Core command-stream pretty-printer for SVGA 3D commands (legacy, GB, and DX paths), mainly for driver/debug tracing.
- **Important symbols/config:** `svga_dump_command`, `svga_dump_commands`, many `dump_*` helpers; macro-driven DX dump helpers (`SVGA3D_DUMP_HEADER`, `SVGA3D_DUMP_CASE_BASIC/LIST`); enum-to-string expansion from `svga3d_reg.h`.
- **Dependencies:** `svga3d_reg.h` command/struct/enums, `svga_shader_dump` for shader bytecode disassembly, `svga_format_name` for format decoding, `util/u_debug.h` logging.
- **Integration role:** Entry point for dumping raw FIFO command buffers in SVGA Gallium; called by debugging/instrumentation code to inspect command payload semantics.
- **Risks:** Large generated/manual hybrid file is drift-prone when protocol evolves; many `assert`-style assumptions are absent here so malformed sizes can still produce misleading dumps; mixed `_debug_printf`/`debug_printf` usage could create inconsistency; trailing byte-dump loop appears effectively unreachable after the dword loop.
- **Study notes:** Understand this file by following `svga_dump_commands` framing first, then `svga_dump_command` switch groups (DX macros, legacy `SVGA_3D_CMD_*`, GB commands), then helper dumpers for variable-length tails.

### `sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_dump.h`
- **Purpose:** Public interface for SVGA command dumping.
- **Important symbols/config:** `svga_dump_command(cmd_id, data, size)`, `svga_dump_commands(commands, size)`.
- **Dependencies:** `util/compiler.h` for basic type/compiler definitions.
- **Integration role:** Thin contract consumed by debug call sites without exposing implementation details.
- **Risks:** No explicit ownership/lifetime or validation contract documented in header.
- **Study notes:** Treat as stable API surface; behavior details live entirely in `svga_dump.c`.

### `sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_dump.py`
- **Purpose:** Code generator that emits C dump functions/switch scaffolding from `svga3d_reg.h` using `pygccxml`.
- **Important symbols/config:** `decl_dumper_t`, `type_dumper_t`, `cmds` manifest defining command headers/body/footer parsing rules, `dump_cmds()` emitted dispatcher.
- **Dependencies:** `pygccxml` parser/declarations visitors; GCC parse config with include paths; Python 2 style `print` usage.
- **Integration role:** Historical source-of-truth for generated portions of `svga_dump.c`; explains repetitive struct field dumping patterns.
- **Risks:** Script appears Python-2-era and likely not routinely run; current `svga_dump.c` includes substantial manual DX/GB additions, so generator output and checked-in C may diverge.
- **Study notes:** Use to understand generation pattern, not as guaranteed reproducible build step unless runtime/tooling are modernized.

### `sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_shader.h`
- **Purpose:** Bitfield token layout definitions for SVGA shader assembly stream.
- **Important symbols/config:** `sh_op`, `sh_reg`, `sh_dstreg`, `sh_srcreg`, declaration/constant structs (`sh_def`, `sh_defi`, `sh_dcl`), helpers `sh_reg_type`, `sh_dstreg_type`, `sh_srcreg_type`.
- **Dependencies:** `util/compiler.h` plus shader/enum constants from headers included by consumers.
- **Integration role:** Shared binary contract used by shader dumper/parser to reinterpret dword token streams.
- **Risks:** Bitfield packing/endianness/compiler ABI sensitivity; correctness relies on exact token layout assumptions.
- **Study notes:** Read alongside `svga_shader_dump.c` parse logic to map each instruction form to concrete token structs.

### `sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_shader_dump.c`
- **Purpose:** Disassembles SVGA shader tokens into readable assembly-like text.
- **Important symbols/config:** `svga_shader_dump`, `dump_inst`, `parse_op`, register/semantic/sample formatting helpers, `dump_info` state (`version`, `is_ps`, `indent`).
- **Dependencies:** Token structs from `svga_shader.h`, opcode metadata from `svga_shader_op.h`, shader enum/op constants from `svga3d_shaderdefs.h` and `svga_hw_reg.h`, debug output API.
- **Integration role:** Invoked from command dump path (e.g., shader define commands) to decode embedded shader bytecode.
- **Risks:** Uses `assert` heavily for unexpected opcodes/modifiers; `dwords`/`do_binary` parameters are not used for strict bounds/format control, so malformed streams could overrun logical expectations until `END`.
- **Study notes:** Version-dependent special-casing (`TEX`, `TEXCOORD`, `SINCOS`, `DCL`) is key to correctness across shader models.

### `sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_shader_dump.h`
- **Purpose:** Public prototype for shader dumping.
- **Important symbols/config:** `svga_shader_dump(const unsigned *assem, unsigned dwords, unsigned do_binary)`.
- **Dependencies:** None beyond standard compile context.
- **Integration role:** Boundary between command dumper and shader disassembler.
- **Risks:** Header suggests configurable dump modes (`do_binary`) and bounded length (`dwords`), but implementation currently underuses them.
- **Study notes:** Keep interface/implementation parity in mind if extending dump features.

### `sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_shader_op.c`
- **Purpose:** Opcode metadata table and lookup for shader disassembly.
- **Important symbols/config:** `opcode_info[]` with mnemonic, dst/src arity, indentation controls; `svga_opcode_info(op)` validator/lookup.
- **Dependencies:** `svga_shader_op.h`, opcode constants in `svga3d_shaderdefs.h`/`svga_hw_reg.h`, debug/assert utilities.
- **Integration role:** Central decoding dictionary used by `svga_shader_dump.c` generic instruction path.
- **Risks:** Table completeness is critical; unsupported/invalid entries assert at runtime; any new opcode requires synchronized table update.
- **Study notes:** `pre_dedent`/`post_indent` encode block-structure formatting (`if/loop/else/endif`) and are easy to overlook.

### `sources/graphics/mesa/src/gallium/drivers/svga/svgadump/svga_shader_op.h`
- **Purpose:** Declares shader opcode metadata schema and accessor.
- **Important symbols/config:** `struct sh_opcode_info` bitfields; `svga_opcode_info(unsigned op)`.
- **Dependencies:** None explicit.
- **Integration role:** Lightweight contract allowing dump logic to stay data-driven.
- **Risks:** Bitfield widths cap representable values (fine today, but extension-sensitive).
- **Study notes:** Useful anchor when auditing new opcode support end-to-end (defs -> table -> dumper behavior).

