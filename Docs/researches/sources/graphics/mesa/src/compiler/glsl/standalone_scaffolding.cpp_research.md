# Research: sources/graphics/mesa/src/compiler/glsl/standalone_scaffolding.cpp

Source group: `group-020848-217602e2d551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/glsl/shader_cache.cpp`

- **Purpose**: Implements GLSL program metadata disk caching. It hashes shader-source-derived keys + link-affecting state, writes serialized program metadata after successful link, and attempts cache-based fast-path restore before normal compile/link.
- **Important symbols/configuration**:
  - `shader_cache_write_program_metadata(ctx, prog)`: serializes program state (`serialize_glsl_program`) and stores it under `prog->data->blake3`.
  - `shader_cache_read_program_metadata(ctx, prog)`: rebuilds key input from bindings/TF/SSO/API/GLSL/ext overrides/DRI config + per-shader hashes, then `disk_cache_get` + `deserialize_glsl_program`.
  - `compile_shaders(...)`: fallback recompile path when cache miss/corruption.
  - `GLSL_CACHE_INFO` flag enables debug logging.
  - Skips cache for fixed-function generated programs and SPIR-V.
- **Dependencies**: Mesa disk cache API (`disk_cache_*`), BLAKE3 helpers, GLSL serializer/deserializer, `string_to_uint_map` iteration, shader/link types from `main/` and `program/`.
- **Integration role**: Sits between front-end compile/link and backend binary cache; avoids redoing IR work when metadata and per-shader cache keys match.
- **Risks**:
  - Key stability depends on deterministic string construction and map iteration order.
  - Cache invalidation is conservative but fragile if new link-affecting inputs are added elsewhere and not appended to key buffer.
  - On corruption it asserts and evicts; fallback is safe but may hide recurrent corruption causes.
- **Study notes**:
  - Trace where `prog->data->blake3` is also used by backend binary caches.
  - Verify whether `string_to_uint_map::iterate` ordering is deterministic enough for cross-run cache hits.

---

## `sources/graphics/mesa/src/compiler/glsl/shader_cache.h`

- **Purpose**: Public interface for GLSL metadata cache read/write.
- **Important symbols/configuration**:
  - `shader_cache_write_program_metadata(...)`
  - `shader_cache_read_program_metadata(...)`
- **Dependencies**: `util/disk_cache.h` + forward declarations of `gl_context`, `gl_shader_program`.
- **Integration role**: Included by GLSL compile/link paths that want cache fast paths.
- **Risks**: Minimal; behavior/rules are entirely in `.cpp`.
- **Study notes**: Check all call sites to understand when cache read happens relative to link initialization.

---

## `sources/graphics/mesa/src/compiler/glsl/standalone.cpp`

- **Purpose**: Standalone GLSL compiler driver helper used by `glsl_compiler`-style tools and potentially driver-side standalone flows.
- **Important symbols/configuration**:
  - `initialize_context(...)`: sets API/version, enables broad extensions, fills `ctx->Const` limits by GLSL version, configures basic NIR options.
  - `standalone_compile_shader(...)`: parses requested GLSL version, initializes context, loads files by extension -> shader stage, compiles each shader, optionally links via `gl_nir_link_glsl`.
  - `standalone_compiler_cleanup(...)`: destroys program, screen, builtins ref.
  - `standalone_options`: controls dumps (`dump_ast/hir/lir`), link, logs-only, lower-precision capability toggles.
- **Dependencies**: GLSL front-end, NIR linker, standalone scaffolding helpers, Mesa context/program internals, pipe screen caps.
- **Integration role**: Thin executable-facing orchestration layer over core compiler/linker APIs.
- **Risks**:
  - Extension-to-stage mapping is filename-suffix based and strict.
  - `load_text_file` uses `fseek/ftell` pattern and treats short reads as error; large/special files may behave poorly.
  - Context capabilities are synthetic; results may differ from real driver constraints.
- **Study notes**:
  - Compare standalone limits with spec minima and driver reality when reproducing bugs.
  - Check how `lower_precision` affects downstream optimization/legalization paths.

---

## `sources/graphics/mesa/src/compiler/glsl/standalone.h`

- **Purpose**: C-facing API for standalone compile/cleanup entry points.
- **Important symbols/configuration**:
  - `struct standalone_options` (version, dump flags, link/log/precision toggles).
  - `standalone_compile_shader(...)`, `standalone_compiler_cleanup(...)`.
- **Dependencies**: Requires `gl_context`/`gl_shader_program` types from Mesa headers at include sites.
- **Integration role**: Stable interface for tool frontends invoking standalone compiler pipeline.
- **Risks**: ABI-like struct changes can break external users.
- **Study notes**: Audit option defaults in caller code; this header does not define them.

---

## `sources/graphics/mesa/src/compiler/glsl/standalone_scaffolding.cpp`

- **Purpose**: Supplies stripped-down Mesa runtime functions so GLSL compiler/linker can run without full driver/runtime stack.
- **Important symbols/configuration**:
  - Stubbed logging/reference functions (`_mesa_warning`, `_mesa_problem`, `_mesa_reference_*`, `_mesa_shader_debug`).
  - Minimal object lifecycle: `_mesa_new_shader`, `_mesa_delete_shader`, `_mesa_delete_linked_shader`.
  - `_mesa_clear_shader_program_data(...)`: clears linked shaders and key program-data collections.
  - `initialize_context_to_defaults(...)`: allocates fake `pipe_screen`, sets many extensions/cap limits, installs `Driver.NewProgram`.
  - `standalone_create_shader_program`, `standalone_destroy_shader_program`, `standalone_add_shader_source`.
- **Dependencies**: `main/mtypes.h`, range remap utilities, hash-backed binding maps, BLAKE3 hashing, pipe screen structs.
- **Integration role**: Enables standalone toolchain to call shared compiler/linker code expecting Mesa runtime hooks.
- **Risks**:
  - Memory ownership is delicate (mix of `ralloc`, `malloc/free`, C++ `new/delete`).
  - Some stubs are no-op simplifications; behavior may diverge from full Mesa (reference counting, debug hooks).
  - `_mesa_new_shader` asserts only vertex/fragment stages, while other codepaths can create more stages via different constructors.
- **Study notes**:
  - Good file for understanding minimal invariants required by GLSL front-end.
  - Track cleanup paths for linked shader/program parameter allocations to avoid standalone leaks.

---

## `sources/graphics/mesa/src/compiler/glsl/standalone_scaffolding.h`

- **Purpose**: Declares standalone scaffolding hooks and helpers consumed by standalone compiler code.
- **Important symbols/configuration**:
  - Declarations for stubbed Mesa APIs and cleanup helpers.
  - Inline `_mesa_shader_enum_to_shader_stage(GLenum)` mapping for shader type resolution.
  - Factory/destructor helpers for standalone shader programs and context init.
- **Dependencies**: `main/menums.h`, `program/prog_statevars.h`, Mesa core types.
- **Integration role**: Contract layer ensuring standalone `.cpp` can compile against expected Mesa symbols.
- **Risks**: Enum mapping asserts on unknown shader enums; new stages require updates.
- **Study notes**: Keep this header in sync with scaffolding implementation and any Mesa API signature shifts.

---

## `sources/graphics/mesa/src/compiler/glsl/string_to_uint_map.cpp`

- **Purpose**: C wrappers around C++ `string_to_uint_map` for mixed C/C++ Mesa code.
- **Important symbols/configuration**:
  - `string_to_uint_map_ctor/dtor`
  - `string_to_uint_map_put`
  - `string_to_uint_map_get` (returns bool; out-param only on hit)
- **Dependencies**: C++ class from `string_to_uint_map.h`.
- **Integration role**: ABI bridge for C codepaths that need binding/name maps.
- **Risks**: Ownership/lifetime depends on callers using ctor/dtor consistently.
- **Study notes**: Wrapper is intentionally thin; semantics (value biasing, iteration) live in header class.

---

## `sources/graphics/mesa/src/compiler/glsl/string_to_uint_map.h`

- **Purpose**: Defines `string_to_uint_map` class plus C-callable wrapper declarations.
- **Important symbols/configuration**:
  - Internal storage: Mesa hash table with string keys.
  - `put/get/clear/iterate`.
  - Value encoding: stores `value + 1` to distinguish missing keys from stored zero; therefore `UINT_MAX` is forbidden.
  - Iteration callback wrapper (`string_map_iterate_wrapper_closure`) and `subtract_one_wrapper`.
- **Dependencies**: `util/hash_table.h`, libc alloc/string APIs.
- **Integration role**: Used for shader binding maps and other name->index mappings (notably cache key construction in `shader_cache.cpp`).
- **Risks**:
  - Non-thread-safe and allocation-heavy iteration wrapper.
  - Iteration order follows hash table order, not explicitly sorted.
  - Potential confusion from `UINT_MAX` unsupported invariant.
- **Study notes**:
  - If deterministic serialization/hashing needs stable order, callers may need explicit key sorting outside this map.
  - Validate key duplication/free logic when updating map semantics.

