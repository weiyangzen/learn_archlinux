# Research: sources/graphics/mesa/src/asahi/isa/disasm-internal.h

Source group: `group-020798-5382ae5c6e77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/asahi/isa/AGX2.xml`
- **Purpose:** Canonical AGX2 ISA schema: operand layouts, reusable encodings, enums, and instruction/group definitions used for disassembly generation.
- **Important symbols/configuration:** `<define>` aliases (`dest1`, `src1`, `saturate`, `length`, etc.), `<encoding>` state machines (`alu`, `float`, `memory`, `lod`, `texture`, etc.), many `<enum kind=...>` domains (conditions, formats, dims, barriers), and `<ins>/<group>` opcode patterns with short/long lengths (`length="x/y"`).
- **Dependencies:** Consumed by [`isa.py`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/isa/isa.py) parser and [`gen-disasm.py`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/isa/gen-disasm.py) generator.
- **Integration role:** Single source of truth for generated `agx2_disasm.c` matching logic (`mask/exact/known`) and operand/modifier printing behavior.
- **Risks:** First-match decode sensitivity due to overlapping patterns; multiple `unknown/Not clear` comments indicate reverse-engineered uncertainty; typo-like metadata (`lavel`) and questionable enum use in spots can silently affect generated text.
- **Study notes:** Start from instruction groups (`iadd`, `smp`, memory ops, control-flow ops), then map each operand `kind` to its encoding cases to understand printed operand forms.

### `sources/graphics/mesa/src/asahi/isa/__init__.py`
- **Purpose:** Empty package marker.
- **Important symbols/configuration:** None.
- **Dependencies:** Enables Python package-style imports in this directory.
- **Integration role:** Namespace plumbing only.
- **Risks:** None directly.
- **Study notes:** Ignore unless package import behavior changes.

### `sources/graphics/mesa/src/asahi/isa/agx_minifloat.h`
- **Purpose:** Encode/decode AGX 8-bit minifloat immediates and test exact representability.
- **Important symbols/configuration:** `agx_minifloat_decode`, `agx_minifloat_encode`, `agx_minifloat_exact`; format is sign(1)+exp(3)+mantissa(4), with denormal-like handling when exponent is zero.
- **Dependencies:** `math.h` (`ldexpf`, `frexpf`, `fabsf`, `signbit`), Mesa `CLAMP` macro.
- **Integration role:** Used by disassembler for pretty-printing floating immediates.
- **Risks:** `encode` is explicitly undefined for non-exact inputs; NaN/Inf/subnormal edge behavior should be treated cautiously.
- **Study notes:** Round-trip check is bitwise float equality via `memcmp`, so `-0.0` handling is intentional.

### `sources/graphics/mesa/src/asahi/isa/disasm-internal.h`
- **Purpose:** Core generic disassembly runtime: instruction match, unknown-bit detection, operand/modifier formatting.
- **Important symbols/configuration:** `disasm_ctx`, `disasm_spec`, `operand_desc`, `_disassemble_instr`, `_print_operand`, `_print_enum`, `print_modifier`, `bits`.
- **Dependencies:** Mesa bitset helpers, `u_math` (`util_sign_extend`, `util_bitcount` via generated code), minifloat decoder.
- **Integration role:** Generated decoder tables/functions call into this file to perform actual text emission and error signaling.
- **Risks:** Decode is order-dependent (first matching spec wins); unrecognized set bits are reported but decode can continue; format errors are embedded into output stream.
- **Study notes:** Read together with generated `decodings[]`: this file is stable engine logic, generator provides ISA-specific data.

### `sources/graphics/mesa/src/asahi/isa/disasm.h`
- **Purpose:** Public disassembly entry points (`agx2_disassemble_instr`, `agx2_disassemble`).
- **Important symbols/configuration:** Loop stops at `trap` byte pattern `0x08 0x00`; always calls instruction decode with `verbose=true`.
- **Dependencies:** `BITSET_WORD` and generated `agx2_disassemble_instr`.
- **Integration role:** Convenience bulk decoder over raw bytecode.
- **Risks:** No explicit guard for `i + 1 < max_len` before trap check; assumes safe/valid buffer sizing and instruction stream.
- **Study notes:** Negative return values mark decode errors while still advancing by absolute decoded length.

### `sources/graphics/mesa/src/asahi/isa/gen-disasm.py`
- **Purpose:** Mako-based code generator turning parsed ISA model into C disassembler implementation.
- **Important symbols/configuration:** Helpers (`safe_name`, `chunk`, `extract_bits`, `instr_is_trivial`), template emits enum tables, `print_<encoding>`, `print_<instr>`, and `decodings[]`.
- **Dependencies:** `mako`, local [`isa.py`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/asahi/isa/isa.py).
- **Integration role:** Build-time bridge from XML schema to executable C decode logic.
- **Risks:** Template/runtime failures surface at generation time; dictionary insertion order effectively controls decode priority.
- **Study notes:** Key behavior: source operands marked `optional=true`, so invalid source-encoding cases can print as omitted operands.

### `sources/graphics/mesa/src/asahi/isa/isa.py`
- **Purpose:** XML-to-object parser/model for ISA definitions and instruction expansion.
- **Important symbols/configuration:** `BitRange/Bits`, `Exact`, `Encoding/EncodingCase`, `Instruction`, `ISA`; `deposit_bits` handles sparse bit placement; `ensure` hard-fails on schema issues.
- **Dependencies:** `xml.etree.ElementTree`, `dataclasses`, `copy`, `functools.reduce`.
- **Integration role:** Shared semantic model consumed by generator scripts.
- **Risks:** Uses assertions/process-exit for validation (not exception-structured); negative bit indices rely on later specialization logic, so misuse outside that path can break.
- **Study notes:** Group instructions are expanded by substitution (`<group>` + child `<ins>`), preserving shared opcode constraints while varying named variants.

### `sources/graphics/mesa/src/asahi/isa/meson.build`
- **Purpose:** Build wiring for generated AGX2 disassembler library and tests.
- **Important symbols/configuration:** `custom_target` generates `agx2_disasm.c` from `gen-disasm.py` + `AGX2.xml`; static lib `libagx2_disasm`; optional C/Python tests under `with_tests`.
- **Dependencies:** Python interpreter, Meson, test files.
- **Integration role:** Ensures schema/generator changes are compiled and validated in CI/test flows.
- **Risks:** Generator output is captured from stdout; any unexpected stdout noise can corrupt generated C.
- **Study notes:** Both native and Python tests are present, useful for cross-validating decode behavior.

### `sources/graphics/mesa/src/asahi/isa/test-disasm.py`
- **Purpose:** Regression harness for Python disassembler output against canonical `cases.txt`.
- **Important symbols/configuration:** Parses hex bytes + expected asm, pads high bits with `CAFEBABE` pattern to catch accidental upper-bit dependence, optional `--update` rewrite.
- **Dependencies:** `test.disasm.disasm`, `binascii`, `textwrap`.
- **Integration role:** Fast oracle test to detect textual decode drift after XML/parser/generator changes.
- **Risks:** Output formatting is strict; benign formatting differences fail tests; update mode can overwrite expectations if used carelessly.
- **Study notes:** Good first signal when touching operand printers or enum display rules.

