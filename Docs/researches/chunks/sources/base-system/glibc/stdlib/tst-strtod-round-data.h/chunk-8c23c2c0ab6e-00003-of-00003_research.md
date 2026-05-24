### [sources/base-system/glibc/stdlib/tst-strtod-round-data.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdlib/tst-strtod-round-data.h) (chunk 3/3)

**Purpose**
- This tail chunk is a large conformance data table for `strtod`-family rounding tests, using many `TEST("input", ...)` entries.
- It focuses on extreme/boundary parsing behavior: underflow to zero/subnormal, overflow to infinity, signed zero, and tight halfway/near-halfway rounding cases.

**Important symbols / data shape**
- Repeated macro form: `TEST("numeric-string", <bool>, <many expected tuples...>)`.
- Expected values are hexadecimal FP literals (`0x...p...`), `INF`, `-INF`, and signed zero (`-0x0p+0`).
- Per expected value, two booleans follow; from this chunk they appear to encode status expectations (likely exception/errno/inexact/underflow flags), but exact column meaning is not visible here.
- Inputs include:
  - Very long decimal strings around tiny magnitudes (e.g., `...e-4966`) to test deep underflow/subnormal edges.
  - Large integers near binary32/binary64/binary128 overflow boundaries (`3402823669...`, `1797693134...`).
  - Dense sequences near `1.0` with progressively smaller decimal increments, checking rounding transitions at many precisions.
  - Hex-input edge cases near subnormal boundaries (`0x0.7ffff...p-1022`, `...p-16382`, etc.).

**Dependencies / configuration signals**
- Depends on a surrounding test harness that defines `TEST`, `INF`, and interprets tuple fields.
- Data is clearly intended for multiple FP targets/precisions/rounding modes (repeated blocks per input), but exact mapping is outside this chunk.
- Uses C hex-float literals and likely requires compiler/toolchain support expected by glibc tests.

**Integration role**
- This header is a pure test vector source consumed by glibc stdlib conversion tests (not production runtime logic).
- It provides deterministic cross-platform expectations for numeric string parsing under different FP environments.

**Risks / maintenance concerns**
- Extremely high-volume literal data is hard to audit manually; copy/edit mistakes are easy.
- Without macro/field definitions, misreading tuple semantics is a real risk during maintenance.
- Platform differences in long-double formats can make interpretation tricky unless the harness normalizes expectations per target.

**Study notes**
- Next step for full semantic mapping: inspect where `TEST` is defined and where this header is included, then map each tuple column to `(type, rounding mode, expected flags)`.
- Build a small parser/script to diff neighboring cases (especially near `1.0` and subnormal thresholds) to verify monotonicity and boundary intent.
- Treat this file as authoritative ground truth for parser behavior at numeric edges; changes should be mechanically validated, not hand-edited.
