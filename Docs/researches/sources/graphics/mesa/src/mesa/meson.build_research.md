# Research: sources/graphics/mesa/src/mesa/meson.build

Source group: `group-021593-ef2db772c20d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/meson.build`

### Purpose
This Meson file defines how Mesa’s core `src/mesa` static library (`libmesa`) is assembled: source inventory, code-generation steps, optional SIMD build, platform-specific flags, include paths, and internal dependencies.

### Important symbols / configuration
- `files_libmesa`: primary source list spanning `main/`, `math/`, `program/`, `state_tracker/`, and `vbo/`.
- `subdir('glapi')`, `subdir('program')`: pulls in subordinate build logic first.
- `_shader_replacement`: optional path trigger for generating `shader_replacement.h` via `process_shaders.py`.
- `format_fallback_c`: generated from `main/format_fallback.py` + `main/formats.csv`.
- `get_hash_h`: generated from `get_hash_generator.py` + GL API XML (`gl_and_es_API.xml`), captured output.
- `format_info.h`: generated in `foreach` loop from `format_info.py` + `formats.csv`.
- Generated parser/dispatch/marshal assets appended to `files_libmesa` (e.g., `mesa_lex`, `main_dispatch_h`, `main_unmarshal_table_c`).
- `with_sse41`: conditionally builds `libmesa_sse41` from `main/sse_minmax.c`.
- `with_platform_windows`: adds `-D_GDI32_` to avoid MS header `dllimport` conflicts for `gl*`.
- `libmesa`: `static_library('mesa', ...)`, hidden symbol visibility, `build_by_default : false`.

### Dependencies
- Internal Meson vars/targets from other scripts: `mesa_lex`, `main_api_exec_c`, marshal/unmarshal outputs, etc.
- Python toolchain (`prog_python`) for multiple codegen targets.
- Include dirs: `inc_include`, `inc_src`, `inc_mesa`, `inc_gallium`, `inc_gallium_aux`, `main/`.
- Link/deps: `libmesa_sse41` (optional), `idep_libglsl`, `idep_nir`, `idep_vtn`, `idep_mesautil`.

### Integration role
Acts as the central aggregation point for classic Mesa frontend/state-tracker/VBO code and generated GL API/format glue before higher-level drivers/components consume `libmesa`.

### Risks / observations
- `main/es1_conversion.c` appears listed twice in `files_libmesa` (possible duplication oversight).
- `_shader_replacement` target is `build_always_stale : true`, which can reduce incremental build efficiency.
- Heavy reliance on generated artifacts means build correctness is sensitive to Python scripts and upstream variable wiring.

### Study notes
Focus next on where generated symbols originate (`glapi` subdir and parser/marshal generators), and verify whether duplicate source entries are tolerated or unintended in current Meson behavior.

