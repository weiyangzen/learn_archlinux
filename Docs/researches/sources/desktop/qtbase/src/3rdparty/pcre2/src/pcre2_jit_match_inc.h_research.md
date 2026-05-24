# Research: sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_jit_match_inc.h

Source group: `group-014031-b54311ef5dbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_internal.h`
- **Purpose:** Core internal contract for PCRE2; defines cross-module constants, opcode model, compile/match flags, Unicode/property machinery, private symbol naming, and internal function/table declarations.
- **Important symbols/config:** `PCRE2_CODE_UNIT_WIDTH` validation, `PRIV(name)` indirection, `PCRE2_EXP_DECL/DEFN`, newline/BSR defaults (`BSR_DEFAULT`, `NLTYPE_*`), UTF decode macros (`GETUTF8*`), whitespace sets (`HSPACE_*`, `VSPACE_*`), opcode enum (`OP_*`), opcode metadata (`OP_NAME_LIST`, `OP_LENGTHS`), property tags (`PT_*`), class encodings (`XCL_*`, `ECL_*`), pattern flags (`PCRE2_*` bitfield flags).
- **Dependencies:** `config.h` (optional), public `pcre2.h`, `pcre2_ucp.h`, mode-dependent `pcre2_intmodedep.h`, utility header `pcre2_util.h`, optional Valgrind headers.
- **Integration role:** Shared by compiler, interpreter, DFA, JIT, and `pcre2test`; centralizes ABI-like internal invariants so all engines interpret bytecode and character properties identically.
- **Risks:** Heavy macro logic and cross-file invariants (comments explicitly require synchronized updates in `pcre2_compile.c`, `pcre2_dfa_match.c`, `pcre2_auto_possess.c`, JIT sources); charset mode matrix (`EBCDIC`/`SUPPORT_UNICODE`) is fragile; pointer-based decode macros assume caller guarantees bounds.
- **Study notes:** Treat this as the “internal spec” before touching parser/opcode/JIT logic; when changing opcodes/properties/classes, audit all referenced sync points and test all widths (8/16/32) plus UTF/non-UTF paths.

### FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_intmodedep.h`
- **Purpose:** Width-specific layer (8/16/32) for encoding/decoding compiled bytecode units and defining hidden runtime/compile structures.
- **Important symbols/config:** `PUT/GET`, `PUT2/GET2`, `LINK_SIZE` remapping, `IMM2_SIZE`, `MAX_PATTERN_SIZE`, `TABLE_GET`, UTF navigation macros (`GETCHAR*`, `BACKCHAR`, `FORWARDCHAR`, `PUTCHAR`), conversion helpers (`CU2BYTES`, `BYTES2CU`).
- **Key structures:** Real contexts (`pcre2_real_general_context`, `pcre2_real_compile_context`, `pcre2_real_match_context`, `pcre2_real_convert_context`), compiled code (`pcre2_real_code`), match data (`pcre2_real_match_data`), compile state (`compile_block`), matcher frames (`heapframe`), NFA/DFA execution blocks (`match_block`, `dfa_match_block`).
- **Dependencies:** Requires `PCRE2_CODE_UNIT_WIDTH` defined; consumed via `pcre2_internal.h`; depends on constants/types/macros declared there.
- **Integration role:** Bridges abstract engine logic with concrete code-unit layout and memory representation; effectively defines internal ABI between compile-time and runtime modules.
- **Risks:** Include-order and multi-include complexity (intentional `#undef`/redefine behavior); alignment-sensitive `heapframe` assumptions; structure layout assumptions are referenced externally (comments mention `pcre2_substitute.c` and `pcre2_match.c` hand-built context behavior).
- **Study notes:** Any change here requires broad regression across architectures, widths, UTF modes, serialization/deserialization paths, and sanitizer builds.

### FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_jit_char_inc.h`
- **Purpose:** JIT codegen for character-level matching, especially class handling (`OP_CLASS`/`OP_XCLASS`/`OP_ECLASS`), Unicode property checks, literals, and grapheme cluster (`\X`) behavior.
- **Important symbols/config:** XCLASS/ECLASS flags (`XCLASS_*`, `ECL_*`), range extraction helpers (`xclass_compute_ranges`, `xclass_update_min_max`), property-path compiler (`compile_xclass_matchingpath`), ECLASS evaluator (`compile_eclass_matchingpath`), literal fast path (`byte_sequence_compare`), main dispatch (`compile_char1_matchingpath`, `compile_charn_matchingpath`).
- **Dependencies:** SLJIT emit API/macros, UCD tables (`ucd_stage1/2`, `ucd_records`, script/bool sets), opcode/property definitions from internal headers, UTF helpers from mode-dependent macros.
- **Integration role:** Converts PCRE2 bytecode semantics into machine-code branches and backtrack jumps; this is the core of JIT matching correctness/performance for char-consuming opcodes.
- **Risks:** Very high semantic density; multiple specialized fast paths (bitset, CMOV, unaligned loads, partial/invalid UTF) increase divergence risk; explicit comments note duplicated `extuni` logic must stay synced with interpreter implementations.
- **Study notes:** For bugs, isolate by opcode family (class, property, extuni, literal) and compare JIT vs interpreter behavior under UTF-valid/invalid and partial modes.

### FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_jit_match_inc.h`
- **Purpose:** Runtime JIT entrypoint implementation (`pcre2_jit_match`) plus fallback local machine stack executor for JIT code.
- **Important symbols/config:** Mode index selection via `PCRE2_PARTIAL_SOFT/HARD`, `jit_machine_stack_exec`, `jit_arguments` setup, `oveccount` clamping by `functions->top_bracket`, result propagation to `match_data`, MemorySanitizer unpoison hook.
- **Dependencies:** Included from `pcre2_jit_compile.c`; uses `pcre2_real_code`, JIT function table (`executable_functions`), `pcre2_match_context` callbacks/limits, SLJIT stack structures.
- **Integration role:** Connects compiled JIT code to public API contract and updates canonical match result state consumed by callers.
- **Risks:** Relies on upstream sanity checks (“handled by pcre2_match” comment); wrong/missing JIT mode functions produce `PCRE2_ERROR_JIT_BADOPTION`; callback-provided stack misuse can fail at runtime.
- **Study notes:** Good focal point for API-level discrepancies (rc mapping, partial behavior, mark/startchar propagation, ovector size handling).

### FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_jit_misc_inc.h`
- **Purpose:** JIT lifecycle utilities: free read-only JIT data, free compiled JIT code, free allocator caches, create/assign/free JIT stacks, report JIT target and code size.
- **Important symbols/config:** `PRIV(jit_free_rodata)`, `PRIV(jit_free)`, `pcre2_jit_free_unused_memory`, `pcre2_jit_stack_create`, `pcre2_jit_stack_assign`, `pcre2_jit_stack_free`, `PRIV(jit_get_target)`, `PRIV(jit_get_size)`.
- **Dependencies:** SLJIT allocation/free APIs (`sljit_allocate_stack`, `sljit_free_stack`, `sljit_free_code`, optional `sljit_free_unused_memory_exec`), PCRE2 memory controller (`pcre2_memctl`).
- **Integration role:** Owns JIT memory/resource lifecycle and public JIT stack management API used by match contexts.
- **Risks:** Lifetime correctness depends on callers keeping stack/context ownership disciplined; partial builds without `SUPPORT_JIT` silently degrade to stubs/null behavior; size/rounding checks in stack creation are critical for overflow safety.
- **Study notes:** Useful entry for memory-leak, allocator, or shutdown bugs; verify all three compile modes are freed (`JIT_NUMBER_OF_COMPILE_MODES`).

