### CHUNK Notes: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/tst-scanf-format-ldouble-f.input` (bytes `786432-1048576`)

- **Purpose**
  - This chunk is test data for long-double `%f`-family `scanf` parsing on the `ldbl-96` ABI.
  - It stress-tests very long decimal inputs, width-limited parsing, sign handling, `inf`/`infinity`, `nan(...)`, negative zero, and overflow/underflow edge behavior.

- **Record format and key symbols**
  - Each line follows the skeleton contract:  
    `%<[*][width]L f>:<INPUT>:<EXPECTED_RESULT>:<EXPECTED_COUNT>[:<EXPECTED_VALUE>]:`
  - Observed variants here:
    - `%5000Lf` and `%*5000Lf` (extreme width, with/without assignment suppression).
    - `%3Lf` and `%*3Lf` (small width truncation behavior).
  - Field meaning (from harness logic):
    - `EXPECTED_RESULT`: expected `scanf` assignment count (`0`/`1`, mapped negatives for errors/EOF in harness).
    - `EXPECTED_COUNT`: expected `%lln` character count (or `-1` if `%lln` not reached).
    - `EXPECTED_VALUE`: expected parsed value for successful conversions, represented as hex float (`0x...p...`), `inf`, `nan(...)`, or signed zero forms.

- **What this chunk specifically covers**
  - Massive decimal mantissas (thousands of digits) mapped to boundary results like `0x1.fffffffffffffffep16383` (max finite `ldbl-96`-range target in this suite).
  - Signed and zero-padded huge numbers (`+...`, `-...`, leading zeros).
  - Explicit `infinity`/`inf` acceptance and cases where short width (`%3Lf`) causes non-match (`result 0`, `count -1`) due to incomplete token.
  - `nan()` and `nan(09A_Zaz)` token handling, including sign variants and width interactions.
  - Negative zero textual forms (`-0.0`, `-.0`, long fractional zeros) expecting signed-zero value encodings.

- **Dependencies / integration role**
  - Consumed by `tst-scanf-format-skeleton.c` record parser and `do_scanf`.
  - Semantic verification uses `tst-scanf-format-real.h` (`read_real`, `verify_input`) and `ldbl-96` compare override (`sysdeps/ieee754/ldbl-96/tst-scanf-format-skeleton-ldouble.c`) for architecture-specific bytewise long-double matching.
  - Executed through wrapper tests like `stdio-common/tst-scanf-format-f-ldouble.c` (and analogous scanf-family wrappers).

- **Risks / fragility**
  - **Width-sensitive correctness:** tiny width changes (e.g., `%3Lf`) can legitimately flip expected `(result,count)` without changing numeric text.
  - **ABI-coupled expectations:** expected hex results and bytewise comparisons are tied to `ldbl-96`; reuse on other long-double formats would be wrong.
  - **Colon-delimited grammar is strict:** malformed separators or truncated lines break parser assumptions before numeric logic is tested.
  - **Token-completion edge cases:** partial `inf`/`nan` under width limits are easy regression points in scanner state machines.

- **Study notes**
  - Treat this file as a declarative spec for scanner behavior, not just data.
  - For debugging failures, first compare `(result,count)` before value bytes; many failures in this chunk are tokenization/width, not rounding.
  - The paired `%...` and `%*...` lines are intentional checks that assignment suppression affects only assignment count/value storage, not input consumption semantics.
