### CHUNK `chunk-cc8a83698cbf-00003-of-00005`  
Source: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (bytes 524288–786432)

**Purpose**
- This chunk is raw test-vector data for `scanf` `%Lf` decimal floating parsing on `ldbl-96` (80-bit extended in 96-bit storage).
- It stress-tests extreme decimal lengths, signs, special values (`inf`, `nan(payload)`), and width-limited parsing (`%4935Lf`, `%5000Lf`, with and without `*` assignment suppression).

**Important symbols / format semantics (from skeleton)**
- Record grammar used here:
  - Assigned: `%[width]Lf:<input>:<result!=0>:<count>:<match>:`
  - Suppressed: `%*[width]Lf:<input>:<result>:<count>:`
- Fields map to:
  - `result`: expected scanf assignment count.
  - `count`: expected `%lln` character count appended by harness.
  - `match`: expected value encoded in harness-readable form (hex float or `nan(...)`/`inf` form).
- The chunk includes many paired lines (`%...` and `%*...`) to verify count behavior with and without assignment.

**What this chunk specifically exercises**
- Very long signed decimal mantissas near `long double` max finite boundaries:
  - Expected clamp/round to `±0x1.fffffffffffffffep16383`.
- Large positive numbers mapping to non-max finite outputs:
  - e.g. expected `0x1.1a2b3c4d5e6f7808p12346`.
- Huge runs of zeros near underflow boundary:
  - cases producing signed zero and minimal/subnormal boundary representations.
- `infinity`, `+infinity`, `-infinity` variants.
- NaN payload acceptance and sign preservation:
  - `nan()`, `nan(09A_Zaz)`, `-nan(...)`, `+nan(...)`.
- Width edge behavior around very large widths (`4935`, `5000`) and input truncation effects via expected `count`.

**Dependencies / integration role**
- Consumed by:
  - `stdio-common/tst-scanf-format-skeleton.c` (line parser + `%lln` verification).
  - `stdio-common/tst-scanf-format-real.h` (`read_real`, `verify_input`).
  - `sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c` (bitwise compare via `ieee_long_double_shape_type`).
  - `stdio-common/tst-scanf-format-f-ldouble.c` (fscanf variant wiring).
- Integration role: acts as authoritative expected-results corpus for decimal-to-`long double` scan behavior on this ABI.

**Risks / fragility**
- Highly brittle by design: any parser rounding/counting change will flip many vectors.
- Manual-edit risk is high because lines are enormous and delimiter-sensitive.
- Width/count expectations depend on exact tokenization and where parsing stops; off-by-one regressions are easy.
- Chunk is partial file view, so local interpretation must avoid assuming global case ordering/completeness.

**Study notes**
- For this file family, read vectors as parser contracts, not human-readable examples.
- Focus when debugging failures:
  1. assignment count (`result`),  
  2. consumed chars (`count` / `%lln`),  
  3. bitwise value match (`match`, including NaN payload/sign and signed zero).
