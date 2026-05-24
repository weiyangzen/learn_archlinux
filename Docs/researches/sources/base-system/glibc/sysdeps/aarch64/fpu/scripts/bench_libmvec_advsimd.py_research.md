# Research: sources/base-system/glibc/sysdeps/aarch64/fpu/scripts/bench_libmvec_advsimd.py

Source group: `group-002630-ec98d1a2b9cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/scripts/bench_libmvec_advsimd.py`

- **Purpose**: Generates C benchmark source for AArch64 AdvSIMD libmvec entry points, based on a function descriptor string (e.g., precision + function name) and prebuilt scalar input datasets.
- **Important symbols/configuration**:
  - `TEMPLATE`: Full C scaffold including NEON loads, argument structs, variant table, benchmark macro bindings, and `bench-libmvec-skeleton.c` include.
  - `rowlen`: Fixed lane count by precision (`double -> 2`, `float -> 4`), used as `STRIDE`.
  - `prec_short`: Chooses `vld1q_f64` vs `vld1q_f32`.
  - `arity`: Derived from `## args:` line by counting precision token occurrences; selects unary vs binary call macros/structs.
  - `fname`: Mangled vector symbol `_ZGVnN{rowlen}{v...}_{func}[f]`.
  - `in_data`: Generated initializer blocks from transposed input columns.
- **Dependencies**:
  - Python stdlib: `sys`.
  - External data files: `../benchtests/libmvec/{func}-inputs` or `{func}f-inputs`.
  - Generated C depends on `<arm_neon.h>`, `<math.h>`, and `bench-libmvec-skeleton.c`.
- **Integration role**: Part of glibc’s benchmark generation pipeline for vector math on AArch64; bridges scalar input fixtures to architecture-specific vector-call benchmarks.
- **Risks / fragility**:
  - `name.split("-")` expects exactly 4 tokens; malformed names fail immediately.
  - `arity` inference via string count is brittle if metadata format changes.
  - Assumes input lines split with exact `", "` delimiter.
  - No guard for missing `## args:` or empty data; likely raises exceptions.
  - `atype` is computed but unused (possible leftover).
- **Study notes**:
  - Data is transposed so each function argument becomes one contiguous C array.
  - Benchmark function writes to `volatile` vector `ret` to reduce dead-code elimination risk.
  - Generated benchmark supports only arity 1 or 2 via template macros/structs.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/scripts/bench_libmvec_sve.py`

- **Purpose**: Generates C benchmark source for AArch64 SVE libmvec entry points, with vector-length-agnostic execution over fixed-width (2048-bit) logical rows.
- **Important symbols/configuration**:
  - `TEMPLATE`: C scaffold using SVE intrinsics/macros (`svptrue`, `svld1`, `svst1`), benchmark glue, and skeleton include.
  - `stride`: Runtime lane count (`svcntd()` for double, `svcntw()` for float), enabling VL-agnostic sampling.
  - `rowlen`: Fixed logical row size (`double -> 32`, `float -> 64`) matching 2048-bit maximum SVE width.
  - `REQUIRE_SVE`: Build/runtime gating marker in generated C.
  - `arity`: Parsed from `## args:` as in AdvSIMD script.
  - `fname`: Mangled SVE symbol `_ZGVsMx{v...}_{func}[f]`.
- **Dependencies**:
  - Python stdlib: `sys`.
  - External data files: same benchtests input path pattern as AdvSIMD.
  - Generated C depends on `<arm_sve.h>`, `<math.h>`, and `bench-libmvec-skeleton.c`.
- **Integration role**: Produces SVE-specific benchmark translation units that can run correctly across different SVE vector lengths without regenerating per-target lane counts.
- **Risks / fragility**:
  - Same parsing assumptions as AdvSIMD (`name` format, `## args:` presence, `", "` delimiter).
  - `NUM_SAMPLES(i) ({nelems} / STRIDE)` uses runtime stride expression; correctness depends on input sizing conventions established elsewhere.
  - Comment notes `volatile` cannot be used with `svst1`; anti-optimization relies on observed compiler behavior rather than strict guarantee.
  - `atype` is also computed but unused.
- **Study notes**:
  - Key design choice is separating logical dataset row width (`rowlen`) from runtime hardware width (`stride`), preserving portability while still using full hardware vectors.
  - Unary and binary call patterns include predicate argument `PTRUE()` explicitly, reflecting SVE ABI calling style.

