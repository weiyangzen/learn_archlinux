# Research: sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_tgsi_action.h

Source group: `group-020984-4fb807810ddc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_tgsi.c`

- **Purpose**
  - Core TGSI-to-LLVM translation driver: parses TGSI tokens, stores instructions, dispatches per-opcode actions, fetches sources, emits LLVM values, and stores destinations.
- **Important symbols/config**
  - `LP_NUM_INSTRUCTIONS`: chunk size for dynamic instruction list growth.
  - `lp_bld_tgsi_list_init`, `lp_bld_tgsi_add_instruction`: instruction buffering before execution.
  - `lp_build_tgsi_inst_llvm`: per-instruction execution pipeline (debug hook, fetch, emit, replicate/component handling, store).
  - `get_src_chan_idx`: critical 64-bit src/dst channel mapping logic.
  - `lp_build_emit_fetch_src`, `lp_build_emit_fetch_texoffset`: source fetch + swizzle/modifier handling.
  - `lp_build_tgsi_llvm`: full translation flow (`emit_prologue`/`emit_prologue_post_decl`/`emit_epilogue` hooks, parse pass, execution pass).
- **Dependencies**
  - TGSI parsing/info utilities (`tgsi_parse_*`, `tgsi_get_opcode_info`, swizzle/type helpers).
  - LLVM C API and Gallivm builders.
  - Callback tables in `lp_build_tgsi_context` (`op_actions`, `emit_fetch_funcs`, `emit_store`, etc.).
- **Integration role**
  - Runtime “engine” that connects shader token stream to backend-specific opcode actions and register/file fetch/store callbacks.
  - Supports both SOA componentwise execution and non-componentwise/replicate modes.
- **Risks**
  - Several `assert(0)` paths (invalid swizzles, unsupported modifiers/types/files) can hard-fail debug builds.
  - Failure path in `lp_build_tgsi_llvm` after opcode translation error returns early without clearly freeing `instructions` in that branch.
  - Channel mapping for 64-bit ops is subtle; regressions likely if opcode type inference changes.
- **Study notes**
  - Read this together with `lp_set_default_actions*` setup to understand which opcodes are actually supported.
  - Track `pc` semantics: parse fills list; second pass executes until opcode `END` sets `pc = -1`.

---

## `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_tgsi.h`

- **Purpose**
  - Public interface and shared data model for TGSI translation in gallivm (contexts, params, callbacks, helper APIs).
- **Important symbols/config**
  - `struct lp_build_tgsi_context`: central state (typed builders, opcode action table, fetch/store hooks, program counter, prologue/epilogue hooks, instruction buffer).
  - `struct lp_build_tgsi_params`: external inputs/resources for building shader code (consts, inputs, samplers/images, system values, stage interfaces, SSBO/shared/payload pointers).
  - `struct lp_tgsi_info`: analysis summary (texture indirection, sampler/texture unit mismatch, unclamped immediates, output channel provenance).
  - Interface contracts: `lp_build_sampler_soa/aos`, `lp_build_image_soa`, stage-specific iface structs (`fs`, `gs`, `tcs`, `tes`, `mesh`).
  - `LP_CHAN_ALL`: sentinel for vector-wide handling.
- **Dependencies**
  - TGSI core headers, Gallivm IR helpers, LLVM types, Pipe state constants.
- **Integration role**
  - Defines the extension points used by backend/stage-specific translators while reusing common TGSI execution machinery.
- **Risks**
  - Very callback-heavy API: missing function pointers can break translation at runtime.
  - Many resource pointers/types must be coherent with shader stage and indirect access flags.
- **Study notes**
  - Use this header as the map: `.c` files implement pieces of this contract (action dispatch, analysis, SOA instruction emission).

---

## `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_tgsi_action.c`

- **Purpose**
  - Implements opcode action library: `fetch_args` and `emit` functions for TGSI opcodes, plus default action-table initialization.
- **Important symbols/config**
  - `lp_set_default_actions`: generic opcode wiring.
  - `lp_set_default_actions_cpu`: CPU-specialized wiring (SSE-friendly math/logical ops and safer/optimized paths).
  - Reusable fetch helpers: `scalar_unary_fetch_args`, `scalar_binary_fetch_args`, dot-product fetchers.
  - Special delegated actions: `rsq_action`, `sqrt_action` (indirect through context fields for backend override).
  - Defensive div/mod-by-zero patterns in integer/64-bit ops (`*_emit_cpu` with masks).
  - Bitfield/bitops support (`BFI`, `LSB`, `UMSB`, `IMSB`, `IBFE`, `UBFE`, `BREV`, `POPC`).
- **Dependencies**
  - `lp_bld_*` arithmetic/logic/convert/pack helpers + LLVM builder ops.
  - TGSI opcode enums and action contracts from `lp_bld_tgsi_action.h`.
- **Integration role**
  - Supplies the concrete per-opcode behavior that `lp_build_tgsi_inst_llvm` dispatches through `bld_base->op_actions[...]`.
- **Risks**
  - Semantic drift risk between generic vs CPU defaults (NaN handling, precision, rounding behavior).
  - Large manual opcode map is error-prone; omissions lead to unimplemented opcode failures.
  - Mixed direct LLVM ops and helper ops can produce backend-dependent behavior differences.
- **Study notes**
  - Start from `lp_set_default_actions_cpu` to see effective behavior for llvmpipe-like CPU paths.
  - Compare opcodes using helper math (`lp_build_*`) vs raw LLVM ops to spot precision/fastmath differences.

---

## `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_tgsi_action.h`

- **Purpose**
  - Defines action ABI for opcode translation and the per-instruction emission payload.
- **Important symbols/config**
  - `struct lp_build_emit_data`: packed src args, arg count, dst LLVM type, channel selectors, outputs (`output`/`output1`), instruction/opcode metadata.
  - `struct lp_build_tgsi_action`: `fetch_args`, `emit`, optional intrinsic name.
  - Initializers: `lp_set_default_actions`, `lp_set_default_actions_cpu`.
- **Dependencies**
  - LLVM C core types, forward-declared TGSI context.
- **Integration role**
  - Contract boundary between generic execution driver (`lp_bld_tgsi.c`) and opcode implementations (`lp_bld_tgsi_action.c` or target-specific overrides).
- **Risks**
  - Incorrect `arg_count`/`dst_type`/channel conventions in custom actions can silently miscompile shader ops.
- **Study notes**
  - The SOA/AOS argument packing comment is key for writing new opcode handlers correctly.

---

## `sources/graphics/mesa/src/gallium/auxiliary/gallivm/lp_bld_tgsi_info.c`

- **Purpose**
  - Performs lightweight static TGSI analysis to derive shader metadata (direct texture patterns, output provenance, immediate-range flags).
- **Important symbols/config**
  - `analysis_context`: tracks immediate values, sampler-view targets, temporary channel provenance.
  - `analyse_src`: traces source channels when simple (no indirect/abs/negate).
  - `analyse_tex`, `analyse_sample`: classify texture/sample coordinate dependencies and indirection.
  - `analyse_instruction`: propagates simple MOV/MUL relationships, updates temp/output channel info, invalidates analysis across control flow.
  - `lp_build_tgsi_info`: entry point; scans shader, runs analysis until `END`/`BGNSUB`, links color outputs via semantics, optional debug dump.
- **Dependencies**
  - TGSI scanner/parser/util/dump/string tables.
  - `lp_tgsi_info` definitions from `lp_bld_tgsi.h`.
- **Integration role**
  - Pre-translation analysis used for optimization/introspection (e.g., recognizing direct input-to-output or texture access characteristics).
- **Risks**
  - Conservative invalidation on control flow wipes temp/output provenance, reducing optimization opportunities.
  - Analysis intentionally partial (limited op propagation, no robust derivative/additional-reg tracking), so consumers must treat results as hints.
  - Shadow/sample logic has local variable shadowing (`bool shadow = false;`) in snippet; worth checking for intent/cleanup.
- **Study notes**
  - This is not a verifier; it’s a heuristic tracker. Treat `indirect_textures`, `cbuf[]`, and `output[][]` as best-effort summaries, not exact SSA facts.

