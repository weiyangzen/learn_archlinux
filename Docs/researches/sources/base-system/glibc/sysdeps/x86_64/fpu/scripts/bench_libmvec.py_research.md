# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/scripts/bench_libmvec.py

Source group: `group-003253-0193cb4b51f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/scripts/bench_libmvec.py`

**Purpose**
- Generates C benchmark sources for libm/libmvec functions from `../benchtests/libmvec/<func>-inputs`.
- Encodes scalar vs vector calling conventions (including x86 SIMD width/ISA gating) and emits data/variant tables consumed by `bench-libmvec-skeleton.c`.

**Important symbols and configuration**
- `main(args)`: expects one CLI token like `bench-double-vlen4-...`; splits by `-` into `func_types`.
- `parse_file(func_types)`: parses `##` directives (`name`, `args`, `includes`, `include-sources`, `ret`, `init`) plus value rows grouped by current variant name.
- `gen_source(...)`: core emitter; decides:
  - scalar (`STRIDE == 1`) vs vector symbol mangling (`_ZGV...`),
  - float/double mode,
  - AVX/AVX2/AVX512 feature macro (`REQUIRE_AVX*`),
  - function prototype, benchmark call macros, return retention, init macro, and epilogue include.
- `_print_arg_data(...)`: emits `struct args`, per-variant arrays, `CALL_BENCH_FUNC`, and variant access macros.
- `_process_directive(...)`: validates `## args:` first field against `func_types[1]` (type consistency check).
- Templates drive emitted C (`BENCH_VEC_TEMPLATE`, `BENCH_SCALAR_TEMPLATE`, `STRUCT_TEMPLATE`, `ARGS_TEMPLATE`, `VARIANTS_TEMPLATE`, `EPILOGUE`).

**Dependencies**
- Python stdlib only: `sys`, `os`, `itertools`, `re` (note: `re` is imported but unused).
- Input contract with bench input files in `../benchtests/libmvec/`.
- Output contract with glibc benchmark harness via `#include <bench-libmvec-skeleton.c>`.
- For vector benchmarks, generated C depends on `<x86intrin.h>` and target ISA macros.

**Integration role**
- Sits in glibc’s x86_64 FPU benchmarking pipeline as a code generator, not runtime benchmark logic itself.
- Bridges declarative test vectors/directives to compilable microbench sources tailored per vector length/type/ISA variant.

**Risks / sharp edges**
- Tightly coupled to naming grammar (`func_types` index assumptions and `vlen*` parsing); malformed function names will misparse or fail.
- `all_vals` iteration relies on insertion order for stable variant ordering (safe on modern Python 3, but implicit).
- Data packing logic enforces chunking by `max_vlen` and stride; malformed input row widths can silently produce wrong struct initialization shapes.
- `DEFINES_TEMPLATE` uses `%(func)s` placeholder while call site passes `funcname` key; no-arg path may raise formatting error if reached.
- Error handling is immediate `EX_DATAERR`; no partial diagnostics aggregation.

**Study notes**
- Best read flow: `main` -> `parse_file` (input schema) -> `gen_source` (ABI/ISA decisions) -> `_print_arg_data` (layout/data expansion).
- To understand emitted symbol names, focus on `_ZGV` construction from `prefix_vtable`, `argtype_vtable`, `vlen`, and float suffix handling.
- If extending directives, `_process_directive` and template consumption points in `gen_source` are the minimal touchpoints.

