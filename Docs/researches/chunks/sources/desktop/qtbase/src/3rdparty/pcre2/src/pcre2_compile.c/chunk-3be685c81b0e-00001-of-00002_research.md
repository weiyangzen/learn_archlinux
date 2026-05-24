## Chunk Notes: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_compile.c` (bytes 0–262144)

### Purpose
This chunk contains the front half of PCRE2’s compiler pipeline:
1. Parse pattern text into an internal `uint32_t` meta stream (`parse_regex` and helpers).
2. Start compiling that meta stream into PCRE2 bytecode opcodes (`compile_branch`, partial here).

It also includes compiled-pattern lifecycle APIs (`pcre2_code_copy*`, `pcre2_code_free`).

### Important Symbols / Configuration
- Core limits/constants: `MAX_GROUP_NUMBER`, `MAX_REPEAT_COUNT`, `COMPILE_WORK_SIZE`, `OFLOW_MAX`.
- Option masks: `PUBLIC_COMPILE_OPTIONS`, `PUBLIC_COMPILE_EXTRA_OPTIONS`, literal-only variants.
- Meta/opcode mapping tables:
  - `meta_extra_lengths[]`
  - verb tables: `verbnames`, `verbs`, `verbops`
  - assertion aliases: `alasnames`, `alasmeta`
  - possessification map: `opcode_possessify[]`
  - POSIX classes: `posix_names`, `PRIV(posix_class_maps)`, `posix_substitutes` (Unicode builds).
- Parsing/escape helpers:
  - `read_number`, `read_repeat_counts`
  - `PRIV(check_escape)`, `get_ucp`
  - `check_posix_syntax`, `check_posix_name`, `read_name`
  - `parse_capture_list`, `manage_callouts`, `handle_escdsw`
- Main parser state machine: `parse_regex` (handles groups, options, escapes, classes, verbs, callouts, recursion, conditions).
- Compiler entry in this chunk: `compile_branch` (partial), plus `first_significant_code`.

### Dependencies
- Internal header: `pcre2_compile.h` (meta codes, opcodes, macros, structs).
- Unicode internals when enabled: UCD tables and property lookup (`PRIV(utt)` etc.).
- Build-time feature macros: `SUPPORT_UNICODE`, `SUPPORT_JIT`, `EBCDIC`, `PCRE2_CODE_UNIT_WIDTH`.
- Compile context/memory hooks via `compile_block` and `memctl` alloc/free callbacks.

### Integration Role
This file is the regex “frontend + early backend” for PCRE2 in Qt’s vendored third-party source:
- Converts pattern text into normalized meta IR.
- Resolves named groups/references and option scoping.
- Emits executable matching opcodes (continuing beyond this chunk).
- Supplies copy/free APIs used by callers holding compiled `pcre2_code`.

### Risks / Fragile Areas
- Heavy pointer arithmetic and manual buffer management (`parsed_pattern`, workspace, code vector).
- Multi-mode branching (UTF/UCP, EBCDIC, width 8/16/32) increases edge-case surface.
- Complex ambiguity handling for escapes (`\g`, octal vs backref, `\N{...}`, `\x`, `\u` modes).
- Deeply nested class/operator parsing (`CLASS_MODE_*`, `RANGE_*`) is error-prone.
- Two-pass compile length accounting (`lengthptr`) can regress into overflow/mismatch bugs.
- Extensive error-offset adjustments (`FAILED_BACK/FAILED_FORWARD`) are easy to break.

### Study Notes
- Read flow in this order: `parse_regex` → `compile_regex`/`compile_branch`.
- Treat `META_*` stream as the key IR contract between parse and compile phases.
- For debugging, `DEBUG_SHOW_PARSED` is valuable to inspect parser output.
- Pay close attention to:
  - quantifier legality and rewriting,
  - option scoping restoration with nesting,
  - named-group duplicate handling,
  - callout offset/length bookkeeping.
- This chunk ends mid-`compile_branch` (repetition/group handling); final opcode emission logic continues in the next chunk.
