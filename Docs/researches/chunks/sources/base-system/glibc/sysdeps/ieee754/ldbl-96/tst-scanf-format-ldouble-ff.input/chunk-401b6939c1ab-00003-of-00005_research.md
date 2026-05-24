**CHUNK Notes — `tst-scanf-format-ldouble-ff.input` (chunk-401b6939c1ab-00003-of-00005)**

- **Scope observed:** This chunk is a mid-file slice of high-stress test vectors for long-double `%LF` scanning, especially with explicit field widths (`%3LF`, `%4935LF`, `%5000LF`) and assignment-suppression variants (`%*...`).

- **Purpose:** Provide data-driven expected outcomes for `scanf`-family parsing of extreme real literals, including very long decimal strings, infinities, NaNs (with payloads), signed zero, overflow/underflow boundaries, and width-limited partial-consumption behavior.

- **Record structure (confirmed from harness):**  
  Each line is `FORMAT:INPUT:RESULT:COUNT[:MATCH]:` (with `MATCH` present when `RESULT > 0`).  
  The harness appends `%lln` and validates:
  1. assignment count (`RESULT`),  
  2. consumed char count (`COUNT`),  
  3. parsed value equality against `MATCH` when conversion succeeded.

- **Important symbols/configuration visible in this chunk:**
  - Conversion specs: `%LF`, `%3LF`, `%4935LF`, `%5000LF` and `*` suppression forms.
  - Expected special outputs: `inf`, `-inf`, `nan()`, `nan(payload)`, `-nan(payload)`, `-0x0`, `0x0`.
  - Boundary hex references for `ldbl-96` extremes/subnormals, e.g. `-0x1.fffffffffffffffep16383`, `0x1p-16382`.
  - Large-width behavior explicitly tested around 4935/5000 chars with matching `COUNT`.

- **Dependencies and consumers:**
  - Parsed by scanf format skeleton logic in [tst-scanf-format-skeleton.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton.c).
  - Real-value reference decoding and verification in [tst-scanf-format-real.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdio-common/tst-scanf-format-real.h).
  - Target-specific long-double bit-pattern comparison (including ldbl-96 layout handling) via [tst-scanf-format-skeleton-ldouble.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c).

- **Integration role:** This chunk is part of the canonical input corpus feeding long-double `fscanf` format tests; it validates both lexical acceptance and exact binary result behavior for architecture-specific long-double representation.

- **Risks/fragility:**
  - Extremely long decimal literals + very large widths are sensitive to off-by-one consumption/count bugs.
  - NaN payload/sign and signed-zero checks are bit-level, so any parser normalization differences can fail even when numerically equivalent.
  - Width-limited lines near max finite/subnormal boundaries are regression hotspots for rounding and overflow/underflow transitions.
  - This chunk ends mid-record (partial line), so interpretation is intentionally limited to visible content only.

- **Study notes:**
  - Treat this file as a grammar+oracle dataset, not readable “examples.”
  - When debugging failures, first map failing line to `RESULT/COUNT/MATCH` mismatch category.
  - For `ldbl-96`, prioritize bit-pattern reasoning over arithmetic equivalence.
