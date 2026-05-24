# Research: sources/base-system/sudo/lib/util/regress/strtofoo/strtomode_test.c

Source group: `group-008298-b552d43c97d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/util/regress/strtofoo/strtobool_test.c`
- **Purpose**: Regression test for `sudo_strtobool()` string-to-boolean parsing behavior.
- **Important symbols/config**
  - `struct strtobool_data` table drives test vectors.
  - Accept cases: `"true/false"` (mixed case), `"1/0"`, `"on/off"`, `"yes/no"`.
  - Reject cases return `-1`: `"nope"`, `"10"`, `"one"`, `"zero"`.
  - `HAVE_STDBOOL_H` selects system `stdbool.h` vs compat header.
- **Dependencies**
  - Sudo utility/fatal APIs: `initprogname`, `getprogname`, `sudo_strtobool`, `sudo_warnx_nodebug`.
  - Standard C/POSIX: `stdio`, `stdlib`, `unistd`, `getopt`.
- **Integration role**: Verifies canonical truthy/falsy tokens used by config parsing layers in `sudo` util code.
- **Risks/gaps**
  - No NULL-input test for `sudo_strtobool`.
  - Invalid-token coverage is small (no whitespace/empty-string cases).
- **Study notes**: Pattern is table-driven + summary line + process exit code equals error count (CI-friendly).

---

### `sources/base-system/sudo/lib/util/regress/strtofoo/strtoid_test.c`
- **Purpose**: Regression test for `sudo_strtoidx()` (parse `id_t` with optional separator handling and error reporting).
- **Important symbols/config**
  - `struct strtoidx_data` includes input, expected `id_t`, separator string, expected end pointer char, expected `errno`.
  - Tests success/failure, `errno`, return value, `errstr`, and `ep` behavior.
  - `#if SIZEOF_ID_T != SIZEOF_LONG_LONG` adds width-dependent expectation for `-2` conversion.
- **Dependencies**
  - Sudo APIs: `sudo_strtoidx`, `sudo_warnx_nodebug`, progname helpers.
  - Standard: `errno`, `getopt`, libc headers.
- **Integration role**: Protects low-level numeric identity parsing likely reused for UID/GID-like values across sudo config/runtime parsing.
- **Risks/gaps**
  - Numeric boundary tests are strongly 32-bit-shaped (`4294967295/6`, `-2147483649`), so portability assumptions are embedded.
  - `ep` validation only checks first char, not full pointer position semantics.
- **Study notes**: Good example of multi-axis parser validation (`value`, `errstr`, `errno`, trailing parse location).

---

### `sources/base-system/sudo/lib/util/regress/strtofoo/strtomode_test.c`
- **Purpose**: Regression test for `sudo_strtomode()` parsing of file mode strings.
- **Important symbols/config**
  - `struct strtomode_data` vectors:
    - Valid octal-like: `"755"`→`0755`, `"007"`→`007`, `"7"`→`7`
    - Invalid: `"8"` expects failure via `(mode_t)-1`.
  - Uses `errstr` sentinel pattern to detect whether function reports error.
- **Dependencies**
  - Sudo APIs: `sudo_strtomode`, warn/progname utilities.
  - Standard: libc + `getopt`.
- **Integration role**: Ensures mode parsing correctness for permission-related configuration handling.
- **Risks/gaps**
  - Very narrow invalid set (no empty/whitespace/non-digit/mixed token tests).
  - No explicit boundary/overflow cases for large mode strings.
- **Study notes**: Simpler harness than other files; focuses on output mode and error-string contract.

---

### `sources/base-system/sudo/lib/util/regress/strtofoo/strtonum_test.c`
- **Purpose**: Regression test for `sudo_strtonum()` bounded integer parsing with strict validation.
- **Important symbols/config**
  - `struct strtonum_data` includes input string, min/max bounds, expected return, expected `errno`.
  - Covers:
    - Syntax errors (`""`, `" "`, `"0,1"`, trailing junk).
    - Invalid bounds (`min > max`).
    - Range violations and exact-boundary successes.
    - `INT_*`, `UINT_MAX`, `LLONG_*` boundary behavior.
  - Checks `errstr`, return value, and `errno`.
- **Dependencies**
  - Sudo API: `sudo_strtonum`, warning/progname helpers.
  - Standard: `limits.h`, `errno.h`, `getopt`.
- **Integration role**: Core safety net for numeric parsing used where strict bounds and reliable error semantics are required.
- **Risks/gaps**
  - No leading `+`/leading-zero formatting cases.
  - No locale-related or whitespace-trimming acceptance tests beyond explicit rejection examples.
- **Study notes**: Most comprehensive of the group; useful reference for expected contract of sudo numeric parsers (strict parse + explicit error channel).

