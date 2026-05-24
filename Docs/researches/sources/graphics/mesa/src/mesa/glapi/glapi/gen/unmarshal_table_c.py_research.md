# Research: sources/graphics/mesa/src/mesa/glapi/glapi/gen/unmarshal_table_c.py

Source group: `group-021601-0524892b56ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/mesa/glapi/glapi/gen/static_data.py`

**Purpose**
- Defines a canonical, static ordering of GL entrypoints (`all_functions`) used by GLAPI codegen/runtime dispatch metadata.
- Builds `offsets` (`name -> index`) and `function_count` from that list.
- Provides `get_libgl_public_functions()` to read exported symbols from a `libGL.so` symbol list and normalize them to GL function names.

**Important symbols/configuration**
- `all_functions`: massive ordered list; order is semantically important.
- `offsets`: generated map; duplicate detection via explicit check + `assert False`.
- `function_count`: total dispatchable function count from this table.
- `get_libgl_public_functions(libgl_symbols_filename)`: includes only lines starting with `gl` and excludes `glX*` by checking `line[2] != 'X'`.

**Dependencies**
- Python stdlib only (`os`, `sys`; though these imports are not used in the shown code).

**Integration role**
- Acts as a stable source of truth for function-slot indexing across Mesa GLAPI generation pieces.
- `get_libgl_public_functions` is likely used by validation/filtering steps that reconcile generated APIs with exported libGL symbol sets.

**Risks**
- Manual list maintenance is error-prone (missing new entrypoints, wrong ordering, accidental duplicates).
- Ordering changes can silently break ABI/dispatch-table alignment if related generated artifacts are not regenerated together.
- `assert False` duplicate handling is blunt (fails hard, minimal diagnostics).

**Study notes**
- Trace consumers of `offsets`/`function_count` to confirm where slot stability is enforced.
- Check generation path that updates `all_functions` to understand how new extensions are onboarded safely.

---

### `sources/graphics/mesa/src/mesa/glapi/glapi/gen/typeexpr.py`

**Purpose**
- Lightweight parser/model for C-like type expressions used by code generation (pointer/const/signed/unsigned/base type/array metadata).
- Computes derived properties for marshalling/logging (`stack size`, `format string`, element size/count).

**Important symbols/configuration**
- `type_node`: atomic type component (`pointer`, `const`, `signed`, `integer`, `elements`, `name`, `size`).
- `type_table`: name-to-`type_expression` registry.
- `create_initial_types()`: seeds built-ins (`char`, `short`, `int`, `long`, `float`, `double`, `enum`) and sets class-global `type_expression.built_in_types`.
- `type_expression`:
  - Parses tokens from `type_string`.
  - `set_base_type(...)` resolves built-in or `extra_types`.
  - `get_stack_size()` returns `4` for pointers/arrays/integers, else native float size.
  - `format_string()` returns `%p` / `%f` / `%d`.

**Dependencies**
- `copy.deepcopy` for cloning base type expression templates.

**Integration role**
- Shared utility for generator scripts that need consistent interpretation of API parameter/return types and ABI packing assumptions.

**Risks**
- Hardcoded stack-slot behavior (`4`) encodes ABI assumptions; portability depends on surrounding ABI conventions.
- Error text appears swapped in two checks (`unsigned` -> “dangling signed”, `signed` -> “dangling unsigned”): likely diagnostic typo.
- Parser is intentionally narrow; uncommon C declarator forms are unsupported.

**Study notes**
- Confirm which generator(s) depend on `get_stack_size()` semantics and whether 64-bit pointer handling is abstracted elsewhere.
- Review `extra_types` providers to map custom typedef flow.

---

### `sources/graphics/mesa/src/mesa/glapi/glapi/gen/unmarshal_table_c.py`

**Purpose**
- Generates C tables mapping GL thread-command IDs to unmarshal function pointers and human-readable names.

**Important symbols/configuration**
- `header`: emits `#include "glthread_marshal.h"`.
- `out()` + `indent()` context manager: formatting helpers for generated C.
- `PrintCode(gl_XML.gl_print_base)`:
  - `printBody(api)` emits:
    - `const _mesa_unmarshal_func _mesa_unmarshal_dispatch[NUM_DISPATCH_CMD]`
    - `const char *_mesa_unmarshal_func_name[NUM_DISPATCH_CMD]`
  - Skips functions with marshal flavor `skip`/`sync`.
  - Emits extra entries for `func.packed_fixed_params` using `_packed` command variants.
- CLI expects `file_name` and `pointer_size`; parses API with `gl_XML.parse_GL_API(..., marshal_XML.marshal_item_factory(), pointer_size)`.

**Dependencies**
- Local generator modules: `gl_XML`, `marshal_XML`, `license`.
- Python stdlib: `contextlib`, `sys`.

**Integration role**
- Central bridge between parsed API metadata and runtime glthread unmarshalling dispatch tables.
- Must stay consistent with generated `DISPATCH_CMD_*` enums and unmarshalling function definitions.

**Risks**
- Any mismatch between command enum space and generated table entries can cause wrong function dispatch.
- C-cast to `_mesa_unmarshal_func` can mask signature mismatches at compile time.
- Excluding `skip`/`sync` assumes those commands are never looked up in this table.

**Study notes**
- Pair-review with enum-generation script and unmarshal function generation to verify one-to-one coverage.
- Validate how `pointer_size` influences parsed API shapes and whether generated tables differ per target ABI.

