# Research: sources/graphics/mesa/src/asahi/isa/test/test-disassembler.c

Source group: `group-020799-d72d01f09dac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/asahi/isa/test/__init__.py`
- **Purpose:** Empty package marker for the Python test directory.
- **Important symbols/configuration:** None (no code, no constants, no exports).
- **Dependencies:** Implicit Python package/import behavior only.
- **Integration role:** Enables `test` to be treated as a module/package in environments that still rely on `__init__.py`.
- **Risks:** Low; behavior is implicit and undocumented, so future cleanup may remove it without realizing packaging impact.
- **Study notes:** Verify whether this repo still needs explicit package markers (modern namespace packages may not).

### FILE: `sources/graphics/mesa/src/asahi/isa/test/cases.txt`
- **Purpose:** Golden test corpus mapping encoded instruction bytes to expected disassembly text.
- **Important symbols/configuration:** Line format is `hexbytes<spaces>assembly`; includes broad opcode coverage (control flow, ALU, load/store, atomics, texture/sample ops, barriers, stack ops, conversions, SIMD/shuffle, etc.).
- **Dependencies:** Consumed by C harness (`test-disassembler.c`) and conceptually aligned with Python disassembler logic (`disasm.py`).
- **Integration role:** Primary regression oracle for ISA disassembly correctness and instruction-length decoding.
- **Risks:** Strict text matching is brittle (spacing, token naming, suffix ordering); file is large and mostly uncommented, so intent of individual edge cases is hard to recover; malformed lines are not self-describing.
- **Study notes:** Useful to categorize by instruction family and flag “edge” vectors (signed immediates, sparse/gather variants, cache/discard hints, unknown barriers) for targeted debugging.

### FILE: `sources/graphics/mesa/src/asahi/isa/test/disasm.py`
- **Purpose:** Python reference/discovery disassembler for AGX ISA test workflows.
- **Important symbols/configuration:**  
  - `match_instr(raw)`: picks instruction schema and length from `isa.instrs`.  
  - `map_value`, `map_mod`, `map_op`, `operand`: convert bitfields/modifiers/enums into textual operands.  
  - `decode_float_immediate`: custom 8-bit float-immediate decoding.  
  - `disasm(raw_in)`: builds final asm string, checks unexpected set bits, returns signed length (`-length` on unexpected bits).  
  - `__main__`: sequentially disassembles a binary blob and stops on `trap`.
- **Dependencies:** Heavy dependency on external `isa` description tables (`instrs`, `encodings`, `enums`, masks/bit extractors); standard libs `math`, `sys`, `binascii` (with `math` apparently unused).
- **Integration role:** Developer-facing decoder and sanity checker; mirrors the same textual form used by golden tests.
- **Risks:**  
  - Matching depends on iteration order of `isa.instrs` (can matter for overlapping encodings).  
  - Unexpected-bit diagnostics print to stdout and signal via negative length, which can complicate scripted use.  
  - Minimal input validation/assert-driven failure paths can terminate on malformed ISA metadata.
- **Study notes:** Start by tracing `disasm -> map_op -> operand` to understand operand rendering rules (`count`, `mask`, `sx/zx`, `size16/32/64`, cache/discard prefixes `$`/`^`).

### FILE: `sources/graphics/mesa/src/asahi/isa/test/test-disassembler.c`
- **Purpose:** C test harness that validates disassembler output against `cases.txt`.
- **Important symbols/configuration:**  
  - `parse_nibble`: hex char to nibble conversion.  
  - Case parser reads contiguous hex bytes until first space, then compares emitted assembly text.  
  - Core call: `agx2_disassemble_instr((void *)code, outputp, 0, false)`.  
  - Pass/fail counters and nonzero exit on failures for CI.
- **Dependencies:** `asahi/isa/disasm.h` implementation, GNU `open_memstream`, Mesa utility macros (`ARRAY_SIZE`), C stdlib headers.
- **Integration role:** Canonical automated regression test for instruction text + decoded instruction length.
- **Risks:**  
  - `parse_nibble` only handles lowercase hex and does no strict validation.  
  - `parse_hex` is currently unused (maintenance smell).  
  - Exact `strcmp` comparison is formatting-sensitive; harmless textual differences fail tests.  
  - `open_memstream` portability is limited outside GNU-like libc environments.
- **Study notes:** If tests fail, first inspect whitespace/newline conventions and returned instruction length; many failures come from formatting drift rather than semantic decode errors.

