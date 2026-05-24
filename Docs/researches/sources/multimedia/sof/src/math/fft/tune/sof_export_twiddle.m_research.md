# Research: sources/multimedia/sof/src/math/fft/tune/sof_export_twiddle.m

Source group: `group-025914-0356abd4757f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/math/fft/tune/README.md`

- **Purpose**: Operational guide for generating FFT twiddle-factor C headers used by SOF FFT code, including both power-of-two and non-power-of-two workflows.
- **Key commands/configuration**:
  - Power-of-two flow (assumed max FFT size `1024`):
    - `sof_export_twiddle(32, 'twiddle_32.h', 1024);`
    - `sof_export_twiddle(16, 'twiddle_16.h', 1024);`
  - Non-power-of-two flow (for max size `3072`):
    - `sof_export_twiddle(32, 'twiddle_3072_32.h', 2048, 3072, 'FFT_MULTI_TWIDDLE_SIZE', 'multi_twiddle');`
  - Explicit copy targets under `../../../include/sof/audio/coefficients/fft/`.
- **Dependencies**:
  - Requires GNU Octave (`octave -q --eval ...`).
  - Relies on `sof_export_twiddle.m` being available in Octave path/current dir.
- **Integration role**:
  - Bridges offline coefficient generation and firmware/include tree consumption.
  - Encodes current project assumptions (`1024` for standard path, `3072` variant for multi-twiddle).
- **Risks / gotchas**:
  - “Current assumption” wording means configs can drift from actual runtime FFT limits.
  - Manual `cp` steps are error-prone (stale/mismatched headers if skipped).
  - Relative copy paths depend on invocation directory.
- **Study notes**:
  - This is a procedural doc, not authoritative validation logic.
  - For reproducibility, pairing with a scripted build step would reduce manual mistakes.

## FILE: `sources/multimedia/sof/src/math/fft/tune/sof_export_twiddle.m`

- **Purpose**: Octave generator that emits C headers containing quantized twiddle arrays (`cos` real, `-sin` imag) for FFT implementations.
- **Important symbols/configuration**:
  - Function signature: `sof_export_twiddle(bits, fn, fft_size_max, denom, str_size_max, str_var)`.
  - Defaults:
    - `fn='twiddle.h'`
    - `fft_size_max=1024`
    - `denom=fft_size_max`
    - `str_size_max='FFT_SIZE_MAX'`
    - `str_var='twiddle'`
  - Supported formats:
    - `bits=16` => Q1.15 (`int16_t`)
    - `bits=32` => Q1.31 (`int32_t`)
  - Generated symbols:
    - Macro: `<str_size_max>` set to `fft_size_max`
    - Arrays: `<str_var>_real_<bits>[]`, `<str_var>_imag_<bits>[]`
- **Implementation details**:
  - Uses `i=0:(fft_size_max-1)`.
  - Computes `cos(i*2*pi/denom)` and `-sin(i*2*pi/denom)`.
  - Quantization in helper `c_export_int`:
    - Scale by `2^qy`, `round`, clamp to signed range.
    - `minint` deliberately `-2^(N-1)+1` to avoid C90 unsigned-constant warning.
  - Emits header guard from output file basename uppercased.
- **Dependencies**:
  - Octave built-ins: `fileparts`, `datestr`, `now`, math funcs, file I/O.
  - No external library linkage at generation time; output depends on C `<stdint.h>`.
- **Integration role**:
  - Produces static coefficient headers consumed by SOF FFT code in include tree.
  - `denom`/`str_size_max`/`str_var` parameters enable alternate twiddle sets (e.g., multi-size/non-power-of-two support) without changing consumer-side naming conventions manually.
- **Risks / limitations**:
  - Hard fail for unsupported `bits` values.
  - Comment text says generated from `/ FFT_SIZE_MAX` even when `denom` differs; doc mismatch risk.
  - Output arrays are full-length and uncompressed; header size grows linearly.
  - No internal verification step (e.g., round-trip numeric error checks).
- **Study notes**:
  - Key extension points are `denom` and symbol naming knobs, not FFT math itself.
  - If consumers assume exact macro/string names, custom `str_size_max`/`str_var` must be coordinated carefully.

