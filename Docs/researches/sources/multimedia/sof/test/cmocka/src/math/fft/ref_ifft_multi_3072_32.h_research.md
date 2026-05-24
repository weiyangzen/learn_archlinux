# Research: sources/multimedia/sof/test/cmocka/src/math/fft/ref_ifft_multi_3072_32.h

Source group: `group-026121-2debc5d5e863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/test/cmocka/src/math/fft/ref_ifft_multi_3072_32.h`

**Purpose**
- Auto-generated reference dataset header for a 3072-point multi-IFFT fixed-point (`q31`) test case in the SOF `cmocka` math/FFT test suite.
- Provides deterministic input/output vectors used to validate numerical correctness of the IFFT implementation.

**Important Symbols / Configuration**
- `REF_SOFM_IFFT_MULTI_3072_NUM_TESTS` = `1`: this file defines one test vector set.
- `ifft_in_real_3072_q31[3072]`
- `ifft_in_imag_3072_q31[3072]`
- `ifft_ref_real_3072_q31[3072]`
- `ifft_ref_imag_3072_q31[3072]`
- Metadata comment indicates generation by `ref_fft_multi.m` (`v1.9-rc1-6882-ge0b90b605-dirty`) on `20-Nov-2025`.

**Dependencies**
- Requires `int32_t` (`<stdint.h>` from including translation unit).
- No functions/macros beyond static data; consumed by external test harness code.

**Integration Role**
- Acts as golden-reference fixture data for cmocka tests targeting 3072-size inverse FFT behavior in Q31.
- Naming convention matches other SOF FFT reference headers, enabling table-driven test selection by size/type.

**Observed Data Traits**
- `ifft_ref_imag_3072_q31` is entirely zero, indicating expected real-only time-domain output for this vector set.
- Input vectors include very large and very small coefficients, useful for stressing scaling/rounding and edge behavior in fixed-point arithmetic.

**Risks / Maintenance Concerns**
- Large static arrays in headers can increase compile time/object size and duplicate storage across translation units if included broadly.
- Generated artifact (`-dirty` generator version) can be overwritten; manual edits are not durable.
- Tight coupling to exact Q31 rounding/saturation behavior may cause failures across implementation changes that are numerically close but bit-different.

**Study Notes**
- Trace where this header is included to confirm expected bin ordering and normalization conventions for the tested IFFT path.
- When debugging failures, prioritize checks on scaling stage, saturation, and rounding mode before algorithmic correctness.
- Because expected imaginary output is zero, this case is especially useful for detecting symmetry-handling regressions.

