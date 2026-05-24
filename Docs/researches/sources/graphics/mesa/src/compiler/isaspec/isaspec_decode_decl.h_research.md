# Research: sources/graphics/mesa/src/compiler/isaspec/isaspec_decode_decl.h

Source group: `group-020853-fa87d794d988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/isaspec/.editorconfig`
- **Purpose:** Local style policy for C/C++/Yacc-like sources under `isaspec`.
- **Important config:** `indent_style=tab`, `indent_size=8`, `max_line_length=78`.
- **Dependencies:** Editor support for `.editorconfig`.
- **Integration role:** Keeps generated/runtime C code formatting consistent with Mesa conventions.
- **Risks:** If contributors use different editor defaults, diffs become noisy.
- **Study notes:** Scope is only `*.{c,h,cpp,hpp,cc,hh,y,yy}`.

### `sources/graphics/mesa/src/compiler/isaspec/README.rst`
- **Purpose:** Conceptual spec for XML-driven ISA description + generated assembler/disassembler.
- **Important symbols/config:** `bitset`, `field`, `pattern`, `override`, `derived`, `expr`, `template`, `encode/map`, field types (`branch`, `absbranch`, etc.), `displayname`.
- **Dependencies:** XML schema interpreted by `isa.py`; codegen by `decode.py`/`encode.py`; runtime decode library.
- **Integration role:** Canonical model explaining inheritance-based bitset matching and how encode/decode semantics map to generated C.
- **Risks:** Notes explicit current limits (max field 64b, fixed instruction size); complex overrides can be hard to reason about.
- **Study notes:** Key formula is match via `(val & mask) & ~dontcare == match`; branch-label behavior and `call="true"` matter for disassembly output.

### `sources/graphics/mesa/src/compiler/isaspec/decode.py`
- **Purpose:** Generates ISA-specific C/H decode+disasm glue from XML.
- **Important symbols/config:**
  - `FieldDecode`, `State.decode_fields()` for inherited `<map>` resolution.
  - `State.resolve_simple_field()` (explicitly marked limited for overrides).
  - Large Mako templates emit enum/expression tables, bitset/case tables, decode callbacks, wrappers (`*_isa_disasm`, `*_isa_decode`).
  - CLI: `--xml`, `--out-c`, `--out-h`.
- **Dependencies:** `mako.template.Template`, local `ISA` parser (`isa.py`), runtime includes `isaspec_decode_decl.h` + `isaspec_decode_impl.c`.
- **Integration role:** Bridges XML model to concrete tables/functions consumed by generic decode runtime.
- **Risks:** Override-aware field resolution is approximate; wrong field type pick can affect generated decode assignment code.
- **Study notes:** `prefix()` and `guard()` derive API names/header guards from output filename; failures print rich Mako traceback then exit 1.

### `sources/graphics/mesa/src/compiler/isaspec/encode.py`
- **Purpose:** Generates ISA-specific encoder C code from XML by inverting display/case logic.
- **Important symbols/config:**
  - Control model: `Case` → `DisplayField` → `FieldCase`.
  - `State.extractor*()` resolves `<encode><map>`; fallback warns and emits `0`.
  - `expr_extractor()` handles derived/bitset fields in expression context.
  - `encode_bitset_template` emits nested `if/else` for overrides and field packing.
  - CLI: `--xml`, `--out-h` (output is C-like generated content despite arg name).
- **Dependencies:** `mako`, `re`, `ISA`, `BitSetDerivedField`, `BitSetAssertField`.
- **Integration role:** Produces encoder routines (`encode<root>`) and expression evaluators aligned with decode display semantics.
- **Risks:** Missing mappings silently degrade to warning + zero encoding; `resolve_simple_field()` has same override limitation; complexity of generated control flow can hide edge bugs.
- **Study notes:** Snippet de-dup (`root.snippets`) avoids duplicated encoding bodies across similar leaf bitsets.

### `sources/graphics/mesa/src/compiler/isaspec/isa.py`
- **Purpose:** Core XML parser/validator and in-memory ISA model for both generators.
- **Important symbols/config:**
  - Data model classes: `BitSet`, `BitSetCase`, `BitSetField`, `BitSetDerivedField`, `BitSetAssertField`, `BitSetPattern`, `BitSetEnum`, `BitSetExpression`, `ISA`.
  - Parsing helpers: `extract_pattern`, `get_bitrange`, template resolution.
  - Validation: bit-range/type checks, float width checks, leaf fully-defined bit coverage, generation-range consistency.
  - Utility emitters: `format()`, `value()`, `split_bits()`, `all_bitsets()`.
- **Dependencies:** `xml.etree.ElementTree`, `re`, `os`.
- **Integration role:** Single source of truth for semantics used by both `decode.py` and `encode.py`.
- **Risks:** Multiple asserts enforce invariants and can hard-fail generation; `BitSetDecode` parsing appears to call `xml.find('encode')` (likely typo path) but class is currently empty so impact is limited.
- **Study notes:** Imports are recursive via `<import file=...>` with `base_path`; leaf table supports per-gen variants by storing lists.

### `sources/graphics/mesa/src/compiler/isaspec/isaspec.c`
- **Purpose:** Runtime printing helper maintaining output column tracking.
- **Important symbols/config:** `isa_print(struct isa_print_state*, const char *fmt, ...)`.
- **Dependencies:** `vasprintf`, `strlen`, `fputc`, `free`; `util/u_string.h`.
- **Integration role:** Shared by decode runtime to emit disassembly while honoring alignment tags.
- **Risks:** If `vasprintf` fails, function silently returns without output.
- **Study notes:** `line_column` resets on newline and increments per emitted char.

### `sources/graphics/mesa/src/compiler/isaspec/isaspec.h`
- **Purpose:** Public runtime interface/types for disassembly/decode hooks/options.
- **Important symbols/config:**
  - `isa_decode_value`, `isa_entrypoint`, `isa_print_state`.
  - `isa_decode_options` callbacks: `field_cb`, `field_print_cb`, `pre_instr_cb`, `post_instr_cb`, `no_match_cb`.
  - Controls: `gpu_id`, `show_errors`, `max_errors`, `branch_labels`, `stop`, entrypoint list.
- **Dependencies:** std headers + Mesa `util/bitset.h`.
- **Integration role:** Contract consumed by generated ISA-specific APIs and generic decode implementation.
- **Risks:** Callback misuse can break output/flow; `options` NULL handling must be done by callers/runtime.
- **Study notes:** `entrypoints` support custom function-like labels in branch-label mode.

### `sources/graphics/mesa/src/compiler/isaspec/isaspec_decode_decl.h`
- **Purpose:** Internal shared declarations for generated decode C (tables/types/function pointers).
- **Important symbols/config:**
  - Table structs: `isa_enum`, `isa_field_params`, `isa_field`, `isa_case`, `isa_field_decode`, `isa_bitset`.
  - `isa_field.type` enum covers primitive, assert, nested-bitset, custom print paths.
- **Dependencies:** Included from generated header path, relies on `bitmask_t` from generated file context.
- **Integration role:** ABI between generated static tables and generic runtime (`isaspec_decode_impl.c`).
- **Risks:** Must not be included standalone (explicit warning); layout changes affect generated code compatibility.
- **Study notes:** `isa_bitset` includes generation range and parent pointer, enabling inheritance and GPU-id filtering.

### `sources/graphics/mesa/src/compiler/isaspec/isaspec_decode_impl.c`
- **Purpose:** Generic decode/disasm engine used by generated per-ISA code.
- **Important symbols/config:**
  - Core state: `decode_state`, `decode_scope`.
  - Matching/eval: `find_bitset`, `find_field`, `resolve_field`, `evaluate_expr` (with per-scope cache).
  - Output/decode paths: `display`, `decode_bitset`, `disasm`, `isa_disasm`, `isa_decode`.
  - Branch labeling + entrypoint sorting (`cmp_entrypoints`, prepass logic).
- **Dependencies:** Mesa util libs (`bitset`, `hash_table`, `ralloc`, math/float helpers, logging), generated extern root `__instruction[]`.
- **Integration role:** Executes generated bitset/case/expr tables and callbacks for printing and structure decode.
- **Risks:** Recursion guard is shallow (`expr_stack[8]`); malformed display braces could overrun parsing loop assumptions; decode errors capped per instruction.
- **Study notes:** Two-pass mode when `branch_labels` enabled: first pass discovers targets with hooks disabled, second pass prints labels and full output.

### `sources/graphics/mesa/src/compiler/isaspec/meson.build`
- **Purpose:** Build wiring for isaspec tools/library.
- **Important symbols/config:** `find_program('decode.py')`, `find_program('encode.py')`, `isaspec_py_deps = files('isa.py')`, `libisaspec` static library from `isaspec.c` with `build_by_default: false`.
- **Dependencies:** Meson, Python programs, `idep_mesautil`.
- **Integration role:** Exposes codegen tools and core helper library to Mesa build graph.
- **Risks:** Since `libisaspec` is not built by default, downstream targets must explicitly depend on it.
- **Study notes:** `idep_isaspec_decode` exports local include dir for generated decode artifacts.

