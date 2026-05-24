## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_jit_compile.c` (chunk 1/2)

### Purpose
This chunk is the core front/mid section of PCRE2’s JIT compiler backend (SLJIT-based). It translates PCRE2 bytecode opcodes into machine code paths for matching and backtracking, with heavy specialization for UTF modes, partial matching, recursion, and stack/frame management.

### Important symbols and configuration
- Build/config gates:
  - `#ifdef SUPPORT_JIT` (entire file)
  - `SUPPORT_UNICODE`, `PCRE2_CODE_UNIT_WIDTH` (8/16/32 behavior split)
  - `SLJIT_*` config and debug defines
- Core runtime structs:
  - `jit_arguments`: runtime call ABI between matcher and generated code
  - `executable_functions`: compiled entrypoints/read-only heads/sizes per mode
  - `compiler_common`: central compilation state (locals, ovector layout, labels/jumps, flags)
- Backtracking model:
  - `backtrack_common` + derived structs (`assert_backtrack`, `bracket_backtrack`, `recurse_backtrack`, etc.)
  - Encodes matching path vs backtrack path generation state
- Key layout macros:
  - register assignments (`STR_PTR`, `STR_END`, `STACK_TOP`, etc.)
  - local/ovector/private-data addressing (`OVECTOR`, `PRIVATE_DATA`, `STACK(i)`)

### Dependencies
- Internal PCRE2 engine definitions: `pcre2_internal.h`
- Embedded SLJIT compiler implementation: `../deps/sljit/sljit_src/sljitLir.c`
- JIT helpers included later in chunk:
  - `pcre2_jit_simd_inc.h`
  - `pcre2_jit_char_inc.h`
- Optional sanitizer integration: MemorySanitizer interface include.

### Integration role in the engine
- Performs opcode analysis/planning before emission:
  - `next_opcode`, `check_opcode_types`, `set_private_data_ptrs`
  - frame/recurse metadata sizing (`get_framesize`, `get_recurse_data_length`)
- Emits low-level control flow and data movement for:
  - stack growth/restoration
  - capture/mark/`(*THEN)`/`(*SKIP)` state
  - partial-match semantics (`PCRE2_JIT_PARTIAL_SOFT/HARD`)
  - UTF decode/validation forward/backward paths
- Implements fast-path prefilters:
  - prefix scan (`scan_prefix`)
  - first-char/start-bitmap/newline/requested-char fast-forward
  - SIMD-accelerated variants when available
- Begins opcode-specific emitters for assertions/refs/recurse/callout (`compile_*matchingpath` family).  
  (Chunk ends mid-`compile_callout_matchingpath`.)

### Risks and tricky areas
- Very high control-flow complexity with macro-heavy codegen; hard to reason about correctness.
- Many mode cross-products (UTF validity, partial modes, newline types, code-unit width) increase regression surface.
- Private-data/frame offset accounting is fragile; mismatches can corrupt backtracking state.
- Invalid UTF fallback paths are intricate and performance-sensitive.
- Fixed machine stack constants (`MACHINE_STACK_SIZE`, growth policy) can be limiting under deep patterns.

### Study notes
- Read in this order:
  1. Data model/macros (`compiler_common`, register/local/ovector macros)
  2. Prepass analyzers (`check_opcode_types`, `set_private_data_ptrs`, repeat/early-fail detectors)
  3. Frame/recurse save-restore (`get_framesize`, `init_frame`, `copy_recurse_data`)
  4. Character I/O primitives (`peek/read/move_back`, UTF helpers)
  5. Fast-forward scanners (`scan_prefix`, start bits, requested char)
  6. Opcode emitters (`compile_simple_assertion_matchingpath`, ref/recurse/callout paths)
- While studying, track every place that writes/reads `PRIVATE_DATA(cc)` and `OVECTOR_*`; those are the critical invariants for generated-code correctness.
