# Research: sources/graphics/mesa/src/intel/decoder/intel_batch_decoder_stub.c

Source group: `group-021517-99e4d34b0720`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/decoder/intel_batch_decoder.c`

- **Purpose:** Core Intel batch-buffer decoder/pretty-printer. It initializes decode context, walks GPU commands, prints decoded fields, resolves state pointers, disassembles referenced shaders (via function pointer), and optionally accumulates/stats instructions.
- **Important symbols/config:**
  - `intel_batch_decode_ctx_init()/finish()` lifecycle, including XML spec loading and env flags parsing.
  - Env controls: `INTEL_DECODE` (bitflags via `debug_control`), `INTEL_DECODE_FILTERS` (comma-separated command-name filter set).
  - Address/state tracking: `surface_base`, `dynamic_base`, `instruction_base`, `bt_pool_base`, `use_256B_binding_tables`.
  - Decode registries: `state_handlers[]` (stateful side effects), `custom_decoders[]` (extra per-command decoding).
  - Recursive batch handling in `intel_print_batch()` / `intel_batch_stats()` with `n_batch_buffer_start` guard (max 100).
- **Dependencies:**
  - Public/private decoder APIs (`intel_decoder.h`, `intel_decoder_private.h`).
  - XML-driven command schema APIs (`intel_spec_*`, `intel_field_iterator_*`, `intel_print_group`).
  - Mesa utilities: hash tables, dynarray, debug options, math/macros, GEM 48-bit address canonicalization.
- **Integration role:** Central runtime glue between raw batch memory (`get_bo` callback), XML command metadata, and shader ISA backends. Brw/Elk files only plug disassembly; this file handles almost all command/state traversal logic.
- **Risks/edge cases:**
  - Heavy reliance on string-matching field names (schema renames can silently break decode paths).
  - Multiple `assert()` checks in production debug builds can hard-fail on malformed/incomplete dumps.
  - Recursion over `MI_BATCH_BUFFER_START` is bounded but still complex; wrong flags/predication interpretation could mis-walk streams.
  - Some pointer arithmetic and bounds checks are subtle; incorrect BO metadata from `get_bo` can produce misleading output.
- **Study notes:**
  - Start with `intel_print_batch()` main loop, then map special behavior via `custom_decoders[]` and `state_handlers[]`.
  - Follow base-address handlers first (`STATE_BASE_ADDRESS`, binding-table pool alloc), because later decodes depend on them.
  - Compare printing path vs stats path; they share traversal behavior but differ in side effects/output.

## `sources/graphics/mesa/src/intel/decoder/intel_batch_decoder_brw.c`

- **Purpose:** BRW-specific shader disassembly adapter for batch decoder.
- **Important symbols/config:**
  - `ctx_disassemble_program_brw()` computes shader address as `instruction_base + ksp`, fetches BO via `ctx_get_bo`, prints disassembly, optionally exports binary through `ctx->shader_binary`.
  - `intel_batch_decode_ctx_init_brw()` calls generic init, then installs `ctx->brw` and `ctx->disassemble_program`.
- **Dependencies:** `compiler/brw/brw_disasm.h`, shared decoder core/private APIs.
- **Integration role:** Backend plug-in that fulfills the abstract disassembly callback used by `intel_batch_decoder.c`.
- **Risks:** If `instruction_base` or `ksp` is wrong, decode silently skips (`!bo.map`) or disassembles wrong bytes.
- **Study notes:** Treat this as a thin strategy implementation; most behavior comes from core decoder.

## `sources/graphics/mesa/src/intel/decoder/intel_batch_decoder_elk.c`

- **Purpose:** ELK-specific equivalent of BRW adapter.
- **Important symbols/config:**
  - `ctx_disassemble_program_elk()` mirrors BRW flow using `elk_disassemble_with_errors()` and `elk_disassemble_find_end()`.
  - `intel_batch_decode_ctx_init_elk()` installs ELK ISA pointer and disassembly callback after generic context init.
- **Dependencies:** `compiler/elk/elk_disasm.h`, shared decoder core/private APIs.
- **Integration role:** Alternate shader backend for platforms/builds using ELK ISA tooling.
- **Risks:** Same address/BO validity caveats as BRW path.
- **Study notes:** Nearly one-to-one with BRW file; differences are only ISA/disassembler entry points.

## `sources/graphics/mesa/src/intel/decoder/intel_batch_decoder_stub.c`

- **Purpose:** No-op/release-driver fallback when full decoder dependencies (notably Expat path in build logic) are unavailable.
- **Important symbols/config:**
  - Stub init functions zero `intel_batch_decode_ctx`.
  - `intel_print_batch()` and `intel_batch_print_stats()` emit warning: batch logging unsupported.
  - Stats/reset functions are empty.
- **Dependencies:** `util/log.h` for `mesa_logw`.
- **Integration role:** Keeps API link-compatible while disabling decode features.
- **Risks:** Callers may assume decoding/stat collection happened; behavior degrades to warnings/no output.
- **Study notes:** Useful for understanding minimum ABI surface expected by callers.

## `sources/graphics/mesa/src/intel/decoder/intel_decoder.c`

- **Purpose:** XML spec loader + decode primitives. Parses genxml into in-memory instruction/struct/register/enum model, exposes lookup APIs, field iterators, and formatted printing helpers.
- **Important symbols/config:**
  - Spec loading: `intel_spec_load*()`, `intel_spec_load_common()`, embedded compressed XML (`genX_xml.h`) and optional file-path loading.
  - XML parser callbacks: `start_element()`, `end_element()`, with support for `<import>` and `<exclude>`.
  - Core decode logic: `intel_spec_find_instruction()`, `intel_group_get_length()`, `intel_field_iterator_*()`, `intel_print_group*()`.
  - Caching: `spec->access_cache` used by `intel_group_find_field()`.
- **Dependencies:**
  - Expat (`XML_Parser*`) for parsing.
  - zlib for embedded XML inflate.
  - Mesa util infra (`ralloc`, hash tables, lists, macros, file I/O, math/sign extension).
  - `isl` for format-name annotation.
- **Integration role:** Foundational library underpinning batch decode; `intel_batch_decoder.c` depends on this model for instruction recognition and field decoding.
- **Risks/edge cases:**
  - Parsing failures are fatal (`fail()` calls `exit(EXIT_FAILURE)`), which is harsh for library-style consumers.
  - Instruction lookup is linear scan over command hash entries; correctness first, but potential performance cost on very large streams.
  - Some assumptions/asserts on XML consistency and lengths can abort on malformed specs/data.
- **Study notes:**
  - Read in this order: spec load path -> group/field construction -> iterator decode -> print helpers.
  - `intel_group_get_length()` fallback heuristics are key for unknown/partial instruction definitions.

## `sources/graphics/mesa/src/intel/decoder/intel_decoder.h`

- **Purpose:** Public API and data-model definitions for Intel command/spec decoding and batch decoding.
- **Important symbols/config:**
  - Spec/group/field/enum/type structs and query APIs (`intel_spec_find_*`, `intel_group_get_length`, iterator APIs).
  - Decode flags (`INTEL_BATCH_DECODE_*`) and default flag set.
  - Batch decode context contract (`intel_batch_decode_ctx`): required callbacks (`get_bo`, optional `get_state_size`, `shader_binary`) and runtime state.
  - BRW/ELK-specific init entry points and common batch/stats APIs.
- **Dependencies:** device info, engine enums, Mesa hash/bitset utilities, C std types.
- **Integration role:** Shared contract between decoder internals and external users (drivers/tests/tools).
- **Risks:** Exposes many internal-ish fields in `intel_batch_decode_ctx`; misuse by callers can break invariants.
- **Study notes:** Use this as the reference for callback semantics and ownership expectations.

## `sources/graphics/mesa/src/intel/decoder/intel_decoder_private.h`

- **Purpose:** Internal header for non-public helpers shared across decoder implementation units.
- **Important symbols/config:**
  - Internal generic init `intel_batch_decode_ctx_init()` (used by BRW/ELK wrappers).
  - `ctx_get_bo()` utility declaration with canonical-address handling done in core file.
- **Dependencies:** public `intel_decoder.h`.
- **Integration role:** Separates private helper API from installed/public header surface.
- **Risks:** Minimal; main risk is accidental external reliance if include paths are too broad.
- **Study notes:** Small but important for understanding BRW/ELK init layering.

## `sources/graphics/mesa/src/intel/decoder/meson.build`

- **Purpose:** Build wiring for `intel_decoder` static libs, backend variants, stubs, and tests.
- **Important symbols/config:**
  - Conditional on `dep_expat.found()`:
    - With expat: build full decoder (`intel_decoder.c`, `intel_batch_decoder.c`) plus BRW/ELK backend libs.
    - Without expat: build stub-only implementation (`intel_batch_decoder_stub.c`), empty backend source lists.
  - `with_intel_elk` gates ELK library/dependency.
  - `idep_intel_decoder*` dependency objects exported for other Mesa components.
  - Optional `genxml_test` under `with_tests` and non-Android.
- **Dependencies:** `idep_intel_dev`, `dep_expat`, generated headers (`genX_xml_h`, `sha1_h`), and various test deps.
- **Integration role:** Encodes feature availability and fallback behavior at build time; directly controls whether runtime decode functionality exists.
- **Risks:** Silent capability downgrade when expat missing (stub path), which can surprise downstream debugging workflows.
- **Study notes:** This file explains why stub symbols exist and how BRW/ELK decoder pieces are split into separate static libraries.

