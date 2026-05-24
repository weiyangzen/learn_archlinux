## `sources/graphics/mesa/src/compiler/glsl/builtin_functions.cpp` (CHUNK `30facbfd4c53-00003-of-00003`)

### Purpose
This snippet provides `_mesa_get_main_function_signature`, which retrieves the concrete `void main()` function signature from a shader symbol table and returns it only if it is actually defined.

### Important symbols / configuration
- `ir_function_signature *_mesa_get_main_function_signature(glsl_symbol_table *symbol_table)`
  - Public helper to locate shader entry point signature.
- `symbol_table->get_function("main")`
  - Looks up the `main` function symbol.
- `ir_exec_list void_parameters`
  - Empty parameter list used to match `main` as `void main()`.
- `f->matching_signature(NULL, &void_parameters, false, false, false)`
  - Requests exact signature match for `main` with no return type constraint (`NULL`) and no special matching relaxations.
- `sig->is_defined`
  - Guards against prototype-only declarations; requires an implementation body.

### Dependencies
- GLSL IR types: `ir_function`, `ir_function_signature`, `ir_exec_list`.
- `glsl_symbol_table` API (`get_function`).
- Function-signature matching logic (`matching_signature`).

### Integration role
This is a validation/accessor utility in shader compilation/linking flow: downstream stages can safely use the returned signature as the shader entry point, knowing it is a real `void main()` definition and not just a declaration.

### Risks / edge cases
- Returns `NULL` if `main` is missing, mismatched, or only prototyped, so callers must null-check.
- Strictly targets `void main()`; nonstandard signatures are intentionally rejected.
- Correctness depends on prior pipeline steps having already handled duplicate-definition errors (as comment states).

### Study notes
- The comment clarifies a subtle linker-safety intent: prevent accidental selection of shaders that only declare `main`.
- Good example of defensive IR querying: symbol lookup + exact signature match + definition check.
