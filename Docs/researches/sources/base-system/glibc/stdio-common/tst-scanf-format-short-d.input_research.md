# Research: sources/base-system/glibc/stdio-common/tst-scanf-format-short-d.input

Source group: `group-002594-cf30ebd5ac31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/stdio-common/tst-printf.sh`
- **Purpose:** Golden-output regression script for `tst-printf` covering integer/float/string/length-modifier formatting behavior.
- **Key symbols/config:** `common_objpfx`, `test_program_prefix`, `status`; runs test binary, captures output, then `cmp` against here-doc expectations.
- **Dependencies/integration:** Shell harness around compiled `stdio-common/tst-printf`; part of glibc test pipeline.
- **Risks/study notes:** Contains two alternative expected blocks (notably `long` width differences), so portability relies on ABI-specific output. Extremely brittle to formatting drift (locale/rounding/line endings).

### `sources/base-system/glibc/stdio-common/tst-printfsz-islongdouble.c`
- **Purpose:** Verifies `printf_size` respects `printf_info.is_long_double`.
- **Key symbols/config:** `struct printf_info info`, `info.spec = L'f'`, toggles `info.is_long_double`.
- **Dependencies/integration:** Uses `<printf.h>` extension API and `support/test-driver.c`.
- **Risks/study notes:** Arch-independent by design; explicitly avoids `is_binary128 && is_long_double` combos due ABI variance.

### `sources/base-system/glibc/stdio-common/tst-printfsz-islongdouble.sh`
- **Purpose:** Output checker for previous test.
- **Key symbols/config:** Runs test, compares output to literal `2k4k`.
- **Dependencies/integration:** Shell wrapper invoked by test harness.
- **Risks/study notes:** Comment mentions `is_binary128` while filename/tests are `islongdouble` (comment drift).

### `sources/base-system/glibc/stdio-common/tst-printfsz.c`
- **Purpose:** Tests nonstandard `%b/%B` “size” formatting after runtime registration.
- **Key symbols/config:** `register_printf_function('b'/'B', printf_size, printf_size_info)`, `DIAG_IGNORE...` for deprecated/format warnings, expected strings via `strcmp`.
- **Dependencies/integration:** Depends on glibc printf extension hooks and legacy `test-skeleton.c`.
- **Risks/study notes:** Uses deprecated API intentionally; strong golden-string coupling.

### `sources/base-system/glibc/stdio-common/tst-put-error.c`
- **Purpose:** Ensures `fprintf` returns error when underlying I/O fails.
- **Key symbols/config:** `mkstemp` + `fdopen`, `setlinebuf`, then `close(fd)`/`unlink` to force write failures; checks negative `fprintf` results.
- **Dependencies/integration:** Uses `error()` for fatal diagnostics, `test-skeleton.c` harness.
- **Risks/study notes:** Relies on line-buffer flush behavior and newline in formats to force immediate failure path.

### `sources/base-system/glibc/stdio-common/tst-read-offset.c`
- **Purpose:** Exhaustive state-machine test for read offsets around `ungetc` and state-clearing operations.
- **Key symbols/config:** Enumerations for open modes, base offsets, clear methods, verify methods; interposed `malloc` with `fail` flag to force fallback path.
- **Dependencies/integration:** Uses many stdio APIs (`fseek*`, `fsetpos*`, `fflush`, `fclose`, `ftell*`, `lseek`) plus `support/check.h`, temp-file helpers.
- **Risks/study notes:** High combinatorial coverage; sensitive to stdio/POSIX edge semantics (esp. underlying FD offset guarantees). Good reference for libio behavior contracts.

### `sources/base-system/glibc/stdio-common/tst-renameat2.c`
- **Purpose:** Validates `renameat2` semantics (plain rename, `RENAME_NOREPLACE`, invalid flag combinations).
- **Key symbols/config:** `_Static_assert` flag equivalence, temp directory setup, `rename_without_existing_target`, size checks.
- **Dependencies/integration:** Linux-specific syscall wrapper behavior through glibc, support temp-file utilities.
- **Risks/study notes:** Gracefully handles kernels lacking flagged `renameat2` support (`EINVAL` probe path).

### `sources/base-system/glibc/stdio-common/tst-rndseek.c`
- **Purpose:** Randomized correctness test for seek/read consistency across stream-opening variants.
- **Key symbols/config:** Deterministic seed `srandom(42)`, repeated `fseek` + `fgetc_unlocked/fgetc` checks.
- **Dependencies/integration:** Uses `test-skeleton.c`, temp file path under `/tmp`.
- **Risks/study notes:** Mixed `r` and `rw` modes exercise different stdio internals; code resets `result` (not OR) at one point, which can hide earlier failures.

### `sources/base-system/glibc/stdio-common/tst-scanf-binary-c11.c`
- **Purpose:** Instantiates binary-integer scanf tests in C11/no-extensions mode.
- **Key symbols/config:** `TEST_C23=0`, `_GNU_SOURCE` undefined, includes shared `tst-scanf-binary-main.c`.
- **Dependencies/integration:** Macro-driven variant build.
- **Risks/study notes:** Validates that C23 binary forms are *not* accepted in strict C11 behavior path.

### `sources/base-system/glibc/stdio-common/tst-scanf-binary-c23.c`
- **Purpose:** Instantiates same tests in C23 feature mode.
- **Key symbols/config:** `_ISOC23_SOURCE`, `TEST_C23=1`.
- **Dependencies/integration:** Shared main template.
- **Risks/study notes:** Ensures new binary integer forms parse when C23 feature set is enabled.

### `sources/base-system/glibc/stdio-common/tst-scanf-binary-gnu11.c`
- **Purpose:** GNU11-mode instantiation for binary integer scanf behavior.
- **Key symbols/config:** `TEST_C23=1`, `STD="gnu11"`.
- **Dependencies/integration:** Shared template include.
- **Risks/study notes:** Confirms GNU extensions expose binary parsing even outside strict C23 mode.

### `sources/base-system/glibc/stdio-common/tst-scanf-binary-gnu89.c`
- **Purpose:** GNU89-mode instantiation counterpart.
- **Key symbols/config:** `TEST_C23=0`, `STD="gnu89"`.
- **Dependencies/integration:** Shared template include.
- **Risks/study notes:** Captures legacy-mode behavior boundary for `%i` and related scans.

### `sources/base-system/glibc/stdio-common/tst-scanf-binary-main.c`
- **Purpose:** Core matrix test for binary integer scanning across `scanf` family and length modifiers.
- **Key symbols/config:** `FNX` macro indirection for narrow/wide variants, wrappers for `v*scanf`, checks `%i`, `%b`, `%lb`, `%llb`, and `SCNb*` macros.
- **Dependencies/integration:** `support/check.h`, `xstdio`, `libc-diag` warning suppression for pre-GCC-12 `%b`.
- **Risks/study notes:** Very broad coverage; behavior switches via `TEST_C23` and feature macros, so mode-specific expected outcomes are central.

### `sources/base-system/glibc/stdio-common/tst-scanf-bz27650.c`
- **Purpose:** Regression test for BZ #27650 (`fscanf` matching past `INT_MAX` input length).
- **Key symbols/config:** `fopencookie` stream, `io_read` emits >`INT_MAX` bytes without newline, `fscanf("%*[^\n]")` should consume to EOF.
- **Dependencies/integration:** cookie I/O API, `mtrace`, support driver with extended timeout.
- **Risks/study notes:** Stress/long-running by design; catches premature termination bugs in input matcher bookkeeping.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-c-b.input`
- **Purpose:** Data table for `%[...]` scanset character-conversion cases.
- **Key symbols/config:** Colon-delimited vectors encoding format, input, expected assignment count, consumed count, and expected captured text.
- **Dependencies/integration:** Consumed by scanf-format skeleton tests.
- **Risks/study notes:** Encodes whitespace/width/suppression edge cases; format of table itself is strict and parser-sensitive.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-c-c.input`
- **Purpose:** Input vectors for `%c` character conversion.
- **Key symbols/config:** Tests widths, suppression (`*`), and raw-character (non-whitespace-skipping) behavior.
- **Dependencies/integration:** Shared scanf-format harness reads these lines.
- **Risks/study notes:** `%c` differs from `%s` semantics; this file documents that boundary clearly.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-c-s.input`
- **Purpose:** Input vectors for `%s` conversion behavior.
- **Key symbols/config:** Width and suppression coverage, with leading-space handling.
- **Dependencies/integration:** Shared format-test skeleton.
- **Risks/study notes:** Important for verifying whitespace skipping and null-termination expectations.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-char-d.input`
- **Purpose:** Signed-char decimal (`%hhd`) conversion vectors.
- **Key symbols/config:** Overflow wrap/clamp expectations, widths, sign variants, suppression entries.
- **Dependencies/integration:** Integer-format skeleton parser/validator.
- **Risks/study notes:** ABI assumptions around `signed char` range are embedded in expected values.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-char-i.input`
- **Purpose:** Signed-char `%hhi` vectors with base auto-detection (`dec/hex/octal/binary prefixes`).
- **Key symbols/config:** Massive matrix over signs, prefixes (`0x`, `0`, `0b`), widths, whitespace.
- **Dependencies/integration:** Parsed by generic integer scanf-format harness.
- **Risks/study notes:** High-value file for base-detection edge behavior and field-width truncation semantics.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-character.h`
- **Purpose:** Verification adapter for character-output scanf-format tests.
- **Key symbols/config:** `SCANF_BUFFER_SIZE`, next-to-fault allocation, `initialize_value`, `verify_input` byte-wise matcher.
- **Dependencies/integration:** Depends on `support/next_to_fault.h`; plugged into template skeleton via macros.
- **Risks/study notes:** Detects missing terminator/overrun and partial writes; includes `%s`-specific delimiter nuance.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-c.c`
- **Purpose:** Instantiates `fscanf`-based character-conversion tests (`%c` family).
- **Key symbols/config:** Includes `tst-scanf-format-f.h` + shared skeleton C implementation.
- **Dependencies/integration:** Template-instantiation unit.
- **Risks/study notes:** Behavior fully determined by included skeleton/data files.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-char.c`
- **Purpose:** Instantiates `fscanf` signed-char conversion tests.
- **Key symbols/config:** Includes char-specific skeleton template.
- **Dependencies/integration:** Uses generic harness wrappers/macros.
- **Risks/study notes:** Thin wrapper; correctness lives in shared skeleton + input vectors.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-double.c`
- **Purpose:** Instantiates `fscanf` double conversion tests.
- **Key symbols/config:** Includes double skeleton implementation.
- **Dependencies/integration:** Uses real-number verifier helpers.
- **Risks/study notes:** Floating-byte-pattern comparisons can be architecture-sensitive (handled by shared helper logic).

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-float.c`
- **Purpose:** Instantiates `fscanf` float conversion tests.
- **Key symbols/config:** Includes float skeleton variant.
- **Dependencies/integration:** Shared harness stack.
- **Risks/study notes:** Same template-driven caveats as other wrappers.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-int.c`
- **Purpose:** Instantiates `fscanf` int conversion tests.
- **Key symbols/config:** Includes int skeleton variant.
- **Dependencies/integration:** Shared integer verifier/harness.
- **Risks/study notes:** Width/overflow expectations defined in associated `.input` files.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-ldouble.c`
- **Purpose:** Instantiates `fscanf` long-double conversion tests.
- **Key symbols/config:** Includes long-double skeleton.
- **Dependencies/integration:** Uses real-number verifier handling special long-double formats.
- **Risks/study notes:** Cross-arch long-double representation differences are a key risk area (addressed by helper logic).

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-llong.c`
- **Purpose:** Instantiates `fscanf` long-long conversion tests.
- **Key symbols/config:** Includes llong skeleton.
- **Dependencies/integration:** Shared integer harness.
- **Risks/study notes:** Mostly a build-time specialization unit.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-long.c`
- **Purpose:** Instantiates `fscanf` long conversion tests.
- **Key symbols/config:** Includes long skeleton.
- **Dependencies/integration:** Shared harness and data vectors.
- **Risks/study notes:** `long` width ABI differences can affect expectations if vectors are not conditioned.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-short.c`
- **Purpose:** Instantiates `fscanf` short conversion tests.
- **Key symbols/config:** Includes short skeleton.
- **Dependencies/integration:** Shared integer verifier.
- **Risks/study notes:** Focuses on truncation/overflow semantics for narrow integer type.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-uchar.c`
- **Purpose:** Instantiates `fscanf` unsigned-char conversion tests.
- **Key symbols/config:** Includes uchar skeleton.
- **Dependencies/integration:** Shared scanf-format harness.
- **Risks/study notes:** Unsigned wrap behavior is validated via common integer adapter.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-uint.c`
- **Purpose:** Instantiates `fscanf` unsigned-int conversion tests.
- **Key symbols/config:** Includes uint skeleton.
- **Dependencies/integration:** Shared integer-format scaffold.
- **Risks/study notes:** Thin specialization wrapper.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-ullong.c`
- **Purpose:** Instantiates `fscanf` unsigned long long conversion tests.
- **Key symbols/config:** Includes ullong skeleton.
- **Dependencies/integration:** Shared harness.
- **Risks/study notes:** Overflow boundary checks depend on associated vector files.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-ulong.c`
- **Purpose:** Instantiates `fscanf` unsigned long conversion tests.
- **Key symbols/config:** Includes ulong skeleton.
- **Dependencies/integration:** Shared scaffolding.
- **Risks/study notes:** ABI-dependent width concerns similar to signed `long`.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f-ushort.c`
- **Purpose:** Instantiates `fscanf` unsigned short conversion tests.
- **Key symbols/config:** Includes ushort skeleton.
- **Dependencies/integration:** Shared integer harness.
- **Risks/study notes:** Narrow-type truncation edge cases delegated to input vectors.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-f.h`
- **Purpose:** Wrapper macro selecting `fscanf(stdin, ...)` as the function under test.
- **Key symbols/config:** `scanf_under_test(...)` maps EOF/error to internal sentinel codes.
- **Dependencies/integration:** Included by `tst-scanf-format-f-*` instantiation units.
- **Risks/study notes:** Centralizes stdin error normalization for consistent harness behavior.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-integer.h`
- **Purpose:** Verification adapter for integer scanf-format tests.
- **Key symbols/config:** `TYPE_T_UNSIGNED_P` toggles unsigned compare mode; `verify_input` parses reference integer then compares with scanned value.
- **Dependencies/integration:** Consumed by generic scanf-format skeletons.
- **Risks/study notes:** Byte-fill initialization (`0xa5`) helps catch uninitialized/partial writes.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-llong-d.input`
- **Purpose:** Test vectors for `%lld` decimal conversion.
- **Key symbols/config:** Cases cover EOF, suppression, width limits, signed bounds/overflow saturation behavior, and whitespace-prefixed inputs.
- **Dependencies/integration:** Used by long-long integer skeleton tests.
- **Risks/study notes:** Encodes precise boundary expectations around `LLONG_MIN/LLONG_MAX`.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-llong-i.input`
- **Purpose:** Test vectors for `%lli` base-auto integer conversion for long long.
- **Key symbols/config:** Dense coverage of decimal/hex/octal/binary prefixes, overflow, width truncation, optional sign, and whitespace.
- **Dependencies/integration:** Parsed by integer scanf-format framework.
- **Risks/study notes:** Critical regression corpus for base-prefix parsing rules and overflow handling.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-real.h`
- **Purpose:** Verification adapter for floating-point scanf-format tests using byte-level equality.
- **Key symbols/config:** `read_real` parser for reference tokens (`0x...p...`, `inf`, `nan(...)`), `compare_real`, `initialize_value`.
- **Dependencies/integration:** Uses support helpers and type-generic `nan*`, `ldexp`.
- **Risks/study notes:** Handles tricky ABI details (IBM/Intel long double representation quirks); this file is the core of cross-format floating validation.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-c.c`
- **Purpose:** Instantiates plain `scanf` character-conversion tests.
- **Key symbols/config:** Includes `tst-scanf-format-s.h` and skeleton C implementation.
- **Dependencies/integration:** Template wrapper.
- **Risks/study notes:** Behavior defined by shared skeleton/data; wrapper itself is minimal.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-char.c`
- **Purpose:** Instantiates plain `scanf` signed-char conversion tests.
- **Key symbols/config:** Includes char skeleton.
- **Dependencies/integration:** Shared harness.
- **Risks/study notes:** Thin specialization.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-double.c`
- **Purpose:** Instantiates plain `scanf` double conversion tests.
- **Key symbols/config:** Includes double skeleton.
- **Dependencies/integration:** Uses real verifier.
- **Risks/study notes:** Floating representation sensitivity handled in shared helper.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-float.c`
- **Purpose:** Instantiates plain `scanf` float conversion tests.
- **Key symbols/config:** Includes float skeleton.
- **Dependencies/integration:** Shared scanf-format framework.
- **Risks/study notes:** Wrapper-only file.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-int.c`
- **Purpose:** Instantiates plain `scanf` int conversion tests.
- **Key symbols/config:** Includes int skeleton.
- **Dependencies/integration:** Shared integer adapter/harness.
- **Risks/study notes:** Wrapper-only.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-ldouble.c`
- **Purpose:** Instantiates plain `scanf` long-double conversion tests.
- **Key symbols/config:** Includes ldouble skeleton.
- **Dependencies/integration:** Shared real adapter.
- **Risks/study notes:** Long-double ABI differences are addressed in common verifier.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-llong.c`
- **Purpose:** Instantiates plain `scanf` long-long conversion tests.
- **Key symbols/config:** Includes llong skeleton.
- **Dependencies/integration:** Shared integer framework.
- **Risks/study notes:** Minimal wrapper.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-long.c`
- **Purpose:** Instantiates plain `scanf` long conversion tests.
- **Key symbols/config:** Includes long skeleton.
- **Dependencies/integration:** Shared integer harness.
- **Risks/study notes:** `long` width portability is external risk.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-short.c`
- **Purpose:** Instantiates plain `scanf` short conversion tests.
- **Key symbols/config:** Includes short skeleton.
- **Dependencies/integration:** Shared integer testing scaffold.
- **Risks/study notes:** Narrow-width behavior delegated to vectors.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-uchar.c`
- **Purpose:** Instantiates plain `scanf` unsigned-char conversion tests.
- **Key symbols/config:** Includes uchar skeleton.
- **Dependencies/integration:** Shared framework.
- **Risks/study notes:** Minimal specialization wrapper.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-uint.c`
- **Purpose:** Instantiates plain `scanf` unsigned-int conversion tests.
- **Key symbols/config:** Includes uint skeleton.
- **Dependencies/integration:** Shared harness stack.
- **Risks/study notes:** Wrapper-only file.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-ullong.c`
- **Purpose:** Instantiates plain `scanf` unsigned-long-long conversion tests.
- **Key symbols/config:** Includes ullong skeleton.
- **Dependencies/integration:** Shared integer verifier/harness.
- **Risks/study notes:** Minimal wrapper.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-ulong.c`
- **Purpose:** Instantiates plain `scanf` unsigned-long conversion tests.
- **Key symbols/config:** Includes ulong skeleton.
- **Dependencies/integration:** Shared framework.
- **Risks/study notes:** ABI width differences can matter in expected data.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s-ushort.c`
- **Purpose:** Instantiates plain `scanf` unsigned-short conversion tests.
- **Key symbols/config:** Includes ushort skeleton.
- **Dependencies/integration:** Shared integer framework.
- **Risks/study notes:** Wrapper-only file.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-s.h`
- **Purpose:** Wrapper macro selecting plain `scanf(...)` as target function.
- **Key symbols/config:** `scanf_under_test(...)` remaps error/EOF into harness sentinel values.
- **Dependencies/integration:** Included by `tst-scanf-format-s-*` units.
- **Risks/study notes:** Keeps behavior aligned with `fscanf` wrapper pattern, reducing harness divergence.

### `sources/base-system/glibc/stdio-common/tst-scanf-format-short-d.input`
- **Purpose:** Test vectors for `%hd` decimal conversion (signed short).
- **Key symbols/config:** Covers range limits, overflow outcomes, width truncation, suppression, and leading-space variants.
- **Dependencies/integration:** Consumed by short integer skeleton tests.
- **Risks/study notes:** Encodes exact short-width semantics; expected results assume 16-bit short behavior.

