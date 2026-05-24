# Research: sources/base-system/glibc/math/auto-libm-test-out-tan

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-tan`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-tan/chunk-518f915c566b-00001-of-00002_research.md` |
| 2 | 262144-266189 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-tan/chunk-518f915c566b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-518f915c566b-00001-of-00002`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-tan` (chunk-518f915c566b-00001-of-00002)

### Purpose
This is a generated **golden-output dataset** for `tan` in glibc/libm tests.  
It enumerates expected results for many inputs across rounding modes and floating formats, including flags/errno expectations.

### Important symbols / configuration encoded in data
- **Operation marker:** lines like `tan <input-label>` begin a test group.
- **Per-case record format:**  
  `= tan <rounding-mode> <fp-format> <input-hex> : <expected-hex> : <status-flags>`
- **Rounding modes covered:** `downward`, `tonearest`, `towardzero`, `upward`.
- **FP formats covered:** `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- **Status expectations:** frequent `inexact-ok`, plus edge cases with `underflow`, `underflow-ok`, `errno-erange-ok`.
- **Input regimes represented in this chunk:**
  - Signed zero handling (`0`, `-0`)
  - Near critical angles (`pi/4`, `pi/2`, `-pi/2`, close-neighbor bit patterns)
  - Large arguments (`0x1p65`, `1e22`, `0x1p1023`, max values)
  - Tiny/subnormal/minimum values (`min`, `min_subnorm`, `0x1p-600`, `0x1p-10000`)
  - Positive/negative symmetry samples (`x` and `-x` groups)

### Dependencies
- Consumed by glibc math test harness (auto-libm test machinery).
- Depends on runtime support for:
  - IEEE rounding-mode control
  - Multiple long-double/quad formats per target ABI
  - Exception/errno behavior checks (underflow + `ERANGE` expectations)

### Integration role
This file is a **reference oracle** used to compare actual `tan` outputs against precomputed expectations per architecture/format/rounding mode. It helps catch regressions in:
- argument reduction,
- near-singularity behavior,
- correct rounding at ULP boundaries,
- subnormal/underflow handling.

### Risks / review flags
- Highly architecture-format-specific; easy to break when porting or changing long-double ABI.
- Very sensitive to tiny algorithmic changes (ULP-level churn may cause broad diff noise).
- Mixed `underflow` vs `underflow-ok`/`errno-erange-ok` semantics require careful harness interpretation.
- This chunk is **truncated** (ends mid-record), so full-case coverage cannot be concluded from chunk alone.

### Study notes
- Treat as generated test artifact, not hand-maintained logic.
- For debugging failures, focus on clusters:
  1. Around `pi/2` (argument-reduction stress),
  2. Extreme magnitudes (`max`, huge exponents),
  3. Subnormal/minimum inputs (underflow/errno policy),
  4. Rounding-mode deltas (especially `upward` vs `downward`).

### Chunk 2: `chunk-518f915c566b-00002-of-00002`

### File: `sources/base-system/glibc/math/auto-libm-test-out-tan` (chunk `00002/00002`)

**Purpose**
- This chunk is expected-output data for glibc `libm` `tan` tests, focused on very small negative inputs near subnormal/underflow boundaries.
- It encodes per-format, per-rounding-mode reference results plus floating-point exception/`errno` expectations.

**Important symbols/configuration visible in chunk**
- Operation key: `tan`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary64`, `binary128`, `ibm128`, `intel96`, `m68k96`.
- Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`.
- Example pattern:  
  `= tan <rounding> <format> <input> : <expected> : <flags...>`.

**Dependencies**
- `tan` implementations for each supported floating type backend.
- Runtime floating-point environment behavior (rounding mode + exception semantics).
- Platform-specific long-double format behavior (`intel96`, `m68k96`, `ibm128`).
- Test harness that parses this auto-generated expectation format.

**Integration role**
- Acts as a golden-output fragment used by glibc math regression tests.
- Verifies cross-architecture correctness for edge-case tiny inputs, especially underflow signaling and rounding-direction correctness.

**Risks / fragility**
- Highly sensitive to architecture/libm backend differences; minor ulp or tininess-detection differences can fail tests.
- `errno`/underflow expectations can vary with compiler flags, hardware FP mode, or non-IEEE behavior.
- As this is auto-generated expected text, manual edits risk desynchronizing from generator logic.

**Study notes**
- For tiny `x`, results mostly follow `tan(x) ≈ x`, with directional rounding perturbations (often slightly more negative for `downward`).
- Some cases show underflow expected in one format but not others, reflecting differing exponent ranges and format-specific tininess handling.
- Boundary inputs like `-0x4p-1076`, `-0x8p-16448`, `-0x4p-16496` are useful probes for subnormal edge behavior across formats.
