## Chunk Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-tgamma` (chunk `c3241c913ca1-00003-of-00010`)

- **Purpose:** This chunk is machine-generated oracle data for `tgamma` accuracy/exception testing in glibc `libm`, not algorithmic source code.
- **Observed structure:** Repeated records of the form  
  `= tgamma <rounding-mode> <fp-format> <input> : <expected-hex-result> : <status-flags>`.
- **Key symbols/config fields present:** `tgamma`, rounding modes `downward|tonearest|towardzero|upward`, formats `binary32|binary64|intel96|m68k96|binary128|ibm128`, status tags like `inexact-ok`, and occasionally `underflow errno-erange-ok`.
- **Numerical coverage in this chunk:** Dense sweeps around positive integers (`1..7` region shown), values infinitesimally above/below integers, and many negative near-integer points where gamma has poles.
- **Behavioral patterns captured:**
  - Exact integer anchors (for example around `x=1,2,3,4...`) produce exact factorial-like results where expected.
  - ULP-level deltas across rounding modes are explicitly encoded.
  - Near negative integers, expected magnitudes explode and sign alternates, matching gamma pole behavior.
  - Very negative neighborhoods in this chunk include underflow expectations for some formats (`binary32` entries show underflow+`ERANGE` acceptance).
- **Dependencies/integration role:** Consumed by glibc’s auto-libm test harness as golden output; depends on deterministic IEEE-754 rounding-mode control, per-format semantics (including long-double variants), and errno/exception policy in test runner.
- **Risks/regression sensitivities:**
  - Highly brittle to any change in `tgamma` implementation, argument reduction, rounding, or formatting of hex outputs.
  - Cross-ABI long-double differences (`intel96` vs `m68k96` vs `ibm128`) are intentional; misconfiguration can look like failures.
  - `errno-erange-ok` indicates tolerated behavior variance; tightening this inadvertently can create false negatives.
- **Study notes:** Treat this as a conformance dataset. For debugging, compare failures by `(rounding mode, format, sign side of pole, distance from integer)` rather than by raw line volume.
