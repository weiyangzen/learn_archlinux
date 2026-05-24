# Research: sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-ulong-xx.input

Source group: `group-003215-996304edd250`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/Makefile`
- **Purpose:** Wordsize-64 build/test overrides for glibc subdirs.
- **Key symbols/config:**  
  - `tests += tst-writev` (only in `misc`)  
  - `fmt-xscanf-int-convs += int long`, `fmt-xscanf-uint-convs += uint ulong` (only in `stdio-common`)  
  - `CFLAGS-strtol.c += -fno-builtin-strtoll`, `CFLAGS-strtoul.c += -fno-builtin-strtoull`
- **Dependencies/integration:** Hooks into glibc top-level make logic; enables 64-bit-specific scanf datasets and writev regression.
- **Risks:** Removing `-fno-builtin-*` can let compiler fold/redirect calls and break alias-based symbol setup.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/Versions`
- **Purpose:** ABI version script additions for 64-bit.
- **Key symbols/config:** Exports `strtoll_l` and `strtoull_l` in `GLIBC_2.3.3` due to earlier omission.
- **Dependencies/integration:** Feeds linker version map for `libc.so`.
- **Risks:** ABI regression if these symbols/version tags are changed.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/labs.c`
- **Purpose:** Reuse `labs` implementation and alias `imaxabs`.
- **Key symbols:** `weak_alias (labs, imaxabs)`.
- **Dependencies/integration:** Includes shared code from `stdlib/labs.c`; ties `inttypes.h` API to `stdlib` implementation on LP64.
- **Risks:** Alias visibility/strength mistakes can create duplicate or missing symbols.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/ldiv.c`
- **Purpose:** Reuse `ldiv` implementation and alias `imaxdiv`.
- **Key symbols/config:** Temporary macro rename `#define imaxdiv __libc_imaxdiv` to avoid include-time conflict; `weak_alias (ldiv, imaxdiv)`.
- **Dependencies/integration:** Includes `stdlib/ldiv.c`.
- **Risks:** Macro trick is fragile; small rename/order errors can break symbol binding.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/strtol.c`
- **Purpose:** On 64-bit, implement `strtoll/strtoq/strtoimax` via `strtol` codepath.
- **Key symbols/config:** Macro “irritation” renames; aliases:
  - `strong_alias (__strtol_internal, __strtoll_internal)`
  - `weak_alias (__strtol, strtoll/strtoq/strtoimax)`
  - C23 aliases for `__isoc23_strtoll/__isoc23_strtoimax`
- **Dependencies/integration:** Includes `stdlib/strtol.c`; relies on hidden-version macros.
- **Risks:** Alias/hidden-version mismatch can break internal calls or exported ABI.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/strtol_l.c`
- **Purpose:** Locale variant aliasing for `strtoll_l` to `strtol_l` internals.
- **Key symbols:** `strong_alias (____strtol_l_internal, ____strtoll_l_internal)`, weak aliases for public/c23 names.
- **Dependencies/integration:** Includes `stdlib/strtol_l.c`.
- **Risks:** Internal symbol name drift (quad-underscore forms) is easy to break.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/strtoll.c`
- **Purpose:** Placeholder indicating no separate source needed (`strtoll == strtol` on LP64).
- **Integration role:** Avoids duplicate implementation.
- **Risk:** Low; mainly documentary/build-structure clarity.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/strtoll_l.c`
- **Purpose:** Placeholder (`strtoll_l == __strtol_l` on LP64).
- **Integration role:** Confirms alias-only strategy.
- **Risk:** Low.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/strtoul.c`
- **Purpose:** Map `strtoull/strtouq/strtoumax` to `strtoul` implementation on LP64.
- **Key symbols:** strong/weak aliases for internal/public/C23 names.
- **Dependencies/integration:** Includes `stdlib/strtoul.c`.
- **Risks:** Same alias/versioning fragility as signed variant.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/strtoul_l.c`
- **Purpose:** Locale alias mapping for unsigned long long forms.
- **Key symbols:** `strong_alias (____strtoul_l_internal, ____strtoull_l_internal)`, weak aliases for `__strtoull_l/strtoull_l`.
- **Dependencies/integration:** Includes `stdlib/strtoul_l.c`.
- **Risks:** Internal name consistency and hidden-version correctness.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/strtoull.c`
- **Purpose:** Placeholder (`strtoull == strtoul` on LP64).
- **Risk:** Low.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/strtoull_l.c`
- **Purpose:** Placeholder (`strtoull_l == __strtoul_l` on LP64).
- **Risk:** Low.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-int-d.input`
- **Purpose:** Data-driven tests for `%d` into `int` on LP64.
- **Important config:** Exercises width (`%1d/%2d/%8d/%15d`), suppression (`%*d`), signs, whitespace, overflow/underflow edges around `INT32_*`.
- **Dependencies/integration:** Consumed by scanf-format test harness (inferred stdio-common generator/runner).
- **Risks:** Expected wrapped outcomes encode implementation behavior; parser changes can trigger many diffs.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-int-i.input`
- **Purpose:** `%i` into `int` with base autodetection.
- **Important config:** Decimal/hex/octal plus `0b/0B` binary forms, widths, sign handling, overflow boundaries.
- **Integration role:** Validates autodetect + field width interaction, including binary-prefix support paths.
- **Risks:** Binary `%i` expectations are sensitive to C23/parser feature gates.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-long-d.input`
- **Purpose:** `%ld` tests for signed `long` (64-bit here).
- **Important config:** `LONG_MIN/LONG_MAX` edge values, overflow clamping expectations, width/whitespace/sign combos.
- **Integration role:** Ensures long conversion semantics differ correctly from `int` datasets.
- **Risks:** Platform assumptions (LP64) baked into expected values.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-long-i.input`
- **Purpose:** `%li` signed long with base autodetection.
- **Important config:** Decimal/hex/octal/binary (`0b`) with very large boundary literals and field widths.
- **Integration role:** Stresses parser on 64-bit signed ranges under `%i`.
- **Risks:** Extremely sensitive to prefix parsing and overflow policy changes.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-uint-b.input`
- **Purpose:** `%b` tests into unsigned `int` (binary conversion extension).
- **Important config:** Signed inputs to unsigned destinations, widths, `0b/0B` prefixes, wraparound expectations.
- **Integration role:** Verifies binary-format scanner extension and unsigned modulo behavior.
- **Risks:** `%b` availability/semantics can vary by standards mode.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-uint-o.input`
- **Purpose:** `%o` into unsigned `int`.
- **Important config:** Negative textual numbers into unsigned result, width truncation, octal boundary/wrap cases.
- **Integration role:** Confirms octal path parity with binary/hex datasets.
- **Risks:** Wrap behavior assumptions may differ if conversion internals change.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-uint-u.input`
- **Purpose:** `%u` into unsigned `int`.
- **Important config:** Decimal overflow around `UINT32_MAX`, widths, `+/-`, whitespace.
- **Integration role:** Baseline unsigned decimal conversion behavior.
- **Risks:** Expected modulo results for negatives and overflow are implementation-sensitive.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-uint-x.input`
- **Purpose:** `%x` lowercase hex tests into unsigned `int`.
- **Important config:** With/without `0x`, mixed case digits, signs, width truncation.
- **Integration role:** Exercises hex parser and prefix consumption counting.
- **Risks:** Width + prefix interaction is a common regression hotspot.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-uint-xx.input`
- **Purpose:** `%X` uppercase hex format; dataset mirrors `%x`.
- **Important config:** Confirms format-specifier case-insensitivity for input acceptance.
- **Integration role:** Ensures `%X` path behavior matches `%x`.
- **Risks:** Divergence between `%x/%X` handling would be ABI-visible behavior drift.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-ulong-b.input`
- **Purpose:** `%lb` binary tests into unsigned long (64-bit).
- **Important config:** 64-bit boundary binary literals, width slicing (`1/2/15/25`), signed textual input to unsigned result.
- **Integration role:** Extends `%b` coverage to LP64 width/range.
- **Risks:** Large literal parsing + field width interactions are easy to regress.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-ulong-o.input`
- **Purpose:** `%lo` octal tests into unsigned long.
- **Important config:** 64-bit octal boundaries (`177...`, `200...`), sign handling, width effects.
- **Integration role:** LP64-specific octal coverage.
- **Risks:** Expected values depend on modulo semantics and precise consumed-length logic.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-ulong-u.input`
- **Purpose:** `%lu` decimal tests into unsigned long.
- **Important config:** Around `ULONG_MAX` (`18446744073709551615`), overflow inputs, widths, signs.
- **Integration role:** Core LP64 unsigned decimal regression guard.
- **Risks:** If overflow policy changes (saturate vs modulo), many expectations break.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-ulong-x.input`
- **Purpose:** `%lx` lowercase hex into unsigned long.
- **Important config:** 64-bit hex max and >64-bit inputs, `0x` prefixes, widths/signs.
- **Integration role:** Validates hex parser on LP64-size destination.
- **Risks:** Prefix counting + width clipping around long values can be brittle.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-scanf-format-ulong-xx.input`
- **Purpose:** `%lX` uppercase format variant for unsigned long hex.
- **Important config:** Mirrors `%lx` with specifier-case coverage.
- **Integration role:** Confirms `%lx/%lX` behavioral equivalence.
- **Risks:** Redundant-but-critical parity check; drift indicates parser dispatch bug.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/tst-writev.c`
- **Purpose:** Regression test for 64-bit syscall wrapper return-value sign-extension bug.
- **Important symbols/config:** `EXPECTED = INT32_MAX + 1`; `IOV_MAX` handling; writes to `/dev/null`; checks `writev` return equals expected.
- **Dependencies/integration:** Uses `open/writev/close`, `struct iovec`, glibc `test-skeleton.c`.
- **Risks:** Assumes kernel/filesystem accept very large vector write; environment limits can produce false negatives without `ARTIFICIAL_LIMIT`.
- **Study notes:** Key historical bug was incorrect cast to `int` in INTERNAL_SYSCALL wrappers.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/wcstol.c`
- **Purpose:** Wide-char signed conversion aliasing (`wcstoll/wcstoimax` via `wcstol`).
- **Key symbols:** strong/weak aliases plus C23 aliases.
- **Dependencies/integration:** Includes `wcsmbs/wcstol.c`; mirrors narrow-char alias strategy.
- **Risks:** Same alias/versioning fragility as `strtol` family.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/wcstol_l.c`
- **Purpose:** Locale wide-char signed aliasing.
- **Key symbols/config:** Macro remaps for internal names; weak aliases for `wcstoll_l`.
- **Dependencies/integration:** Includes `wcsmbs/wcstol_l.c`.
- **Risks:** Typo-prone macro indirection (notably triple/quad underscores).

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/wcstoll.c`
- **Purpose:** Placeholder (`wcstoll == wcstol` on LP64).
- **Risk:** Low.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/wcstoll_l.c`
- **Purpose:** Placeholder (`wcstoll_l == wcstol_l` on LP64).
- **Risk:** Low.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/wcstoul.c`
- **Purpose:** Wide-char unsigned aliasing (`wcstoull/wcstoumax` via `wcstoul`).
- **Key symbols:** strong/weak aliases, C23 alias pair.
- **Dependencies/integration:** Includes `wcsmbs/wcstoul.c`.
- **Risks:** Alias ABI/visibility regressions.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/wcstoul_l.c`
- **Purpose:** Locale wide-char unsigned aliasing.
- **Key symbols/config:** `strong_alias (____wcstoul_l_internal, ____wcstoull_l_internal)`.
- **Dependencies/integration:** Includes `wcsmbs/wcstoul_l.c`.
- **Risks:** Internal-name macro mismatch can silently break symbol graph.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/wcstoull.c`
- **Purpose:** Placeholder (`wcstoull == wcstoul` on LP64).
- **Risk:** Low.

## FILE: `sources/base-system/glibc/sysdeps/wordsize-64/wcstoull_l.c`
- **Purpose:** Placeholder (`wcstoull_l == wcstoul_l` on LP64).
- **Risk:** Low.

### Cross-file study notes
- This directory is mostly an LP64 alias layer plus data-heavy scanf regression vectors.
- The most failure-prone areas are:
  1. Alias/version-map correctness (`strto*`/`wcsto*` families).  
  2. scanf conversion edge semantics (width, sign, base prefixes, overflow).  
  3. syscall wrapper return width/sign handling (`tst-writev`).

