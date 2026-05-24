# Research: sources/graphics/mesa/src/intel/executor/examples/mod/matrix.lua

Source group: `group-021527-8d4744c06375`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/executor/examples/mod/fp.lua`

- **Purpose**
  - Provides lightweight float bit-pattern encode/decode helpers for example scripts (f32, f16, bf16), returning printable numeric strings on decode and integer bit patterns on encode.

- **Important symbols/config**
  - `decode_float(bits, mantissa_bits, exponent_bits, bias)`: generic IEEE-like decoder handling zero/subnormal/normal/inf/nan.
  - `encode_float(value_str, mantissa_bits, exponent_bits, bias)`: generic encoder from string input (`tonumber`) with special-case handling and rounding.
  - Typed wrappers:
    - `decode_f32` / `encode_f32` (`23,8,127`)
    - `decode_f16` / `encode_f16` (`10,5,15`)
    - `decode_bf16` / `encode_bf16` (`7,8,127`)

- **Dependencies**
  - Lua stdlib only: `math`, `string`, numeric/bitwise operators.
  - No Mesa internal API dependency despite comment suggesting future integration.

- **Integration role**
  - Utility module likely used by Intel executor examples to prepare immediate values and inspect encoded payloads across multiple float formats.

- **Risks / caveats**
  - Precision/rounding is approximate (`math.log`, `floor(...+0.5)`) and may diverge from strict IEEE conversion in edge cases.
  - Uses Lua number semantics (typically double), so very small/large representability boundaries may not exactly match target formats.
  - NaN encoding always emits one fixed quiet-NaN payload; NaN payload/sign are not preserved.
  - `value == 0.0` path cannot preserve textual negative zero unless runtime numeric parse retains it.

- **Study notes**
  - Good reference for format layout and special-value handling.
  - If correctness becomes critical, compare with Mesa/native conversion routines and add round-trip tests around subnormals, ties, overflow, NaN payloads.

---

## `sources/graphics/mesa/src/intel/executor/examples/mod/gen.lua`

- **Purpose**
  - Generates Intel assembly text snippets for moving immediate data into GRFs and writing GRFs out, for executor examples.

- **Important symbols/config**
  - `GRF_SLOTS = devinfo.ver >= 20 and 16 or 8`: architecture-dependent dword slots per GRF.
  - `mov_ub(grf, values)`: packs byte list into 32-bit immediates and emits `mov(1) ...UD`.
  - `mov_grf(fmt, grf, values)`: general emitter for `UB`, `HF`, `BF`, `F`, `UD`.
    - `BF` writes as `UW` immediate/destination encoding.
    - `packing` controls per-GRF element density.
  - `write_grfs(grf, count)`: emits `@id r126`, repeated `@write`, and pointer increments by `GRF_SLOTS`.

- **Dependencies**
  - Relies on global `devinfo` (not defined in module).
  - Lua `string.format`, arithmetic/bitwise ops.
  - Assumes consumer understands emitted assembly directives (`@id`, `@write`, `{A@1}`).

- **Integration role**
  - Text-generation bridge between Lua-side test/example data structures and low-level ISA assembly fed to executor tooling.

- **Risks / caveats**
  - `nr`/`off`/`s` in some functions are undeclared locals (become globals), risking accidental cross-function/state pollution.
  - No validation for value ranges (e.g., UB byte bounds, format width mismatches).
  - Hardcoded register `r126` scratch/output protocol may conflict if caller expects different ABI.
  - Behavior tied to `devinfo.ver` threshold; wrong env/global can silently mis-pack data.

- **Study notes**
  - Verify call sites define `devinfo` before loading this module.
  - Add lint/tests for global leakage and per-format packing correctness.

---

## `sources/graphics/mesa/src/intel/executor/examples/mod/matrix.lua`

- **Purpose**
  - Minimal matrix helper for example workloads: creation, element access, printing, data layout conversion, and element-wise transforms.

- **Important symbols/config**
  - `M.new(rows, cols, default)`: constructs 0-indexed internal matrix storage (`self.data[i][j]`).
  - `Matrix.get/set`: bounds-checked access with informative errors.
  - `to_row_major()`: flatten to Lua 1-based array.
  - `to_interleaved_row_major(packing_factor)`: DPAS-oriented interleaving layout.
  - Constructors:
    - `new_diag(rows, cols?, value)`
    - `from_row_major(rows, cols, data)` (expects 1-based list)
    - `from_row_major_buffer(rows, cols, data)` (expects 0-based buffer-like table)
  - `apply(func)`: in-place map over elements.
  - `print_submatrix` / `print`: debugging output.

- **Dependencies**
  - Lua stdlib (`math`, `string`, `io`, `print`), no external module dependency.

- **Integration role**
  - Data-shaping utility for executor math examples, especially preparing operand layouts for instructions like DPAS.

- **Risks / caveats**
  - Mixed indexing conventions (internal 0-based vs exported flattened 1-based) are easy to misuse.
  - `to_interleaved_row_major` assumes meaningful `packing_factor`; no guard for zero/negative/non-divisor cases.
  - `print_submatrix(rows, cols)` does not validate requested submatrix bounds.
  - `default or 0` in `new` treats explicit `false` as `0` (usually fine for numeric matrices).

- **Study notes**
  - Treat this as a pedagogical helper, not a full matrix library.
  - For reliability, add tests covering indexing conversions and DPAS interleave examples shown in comments.

