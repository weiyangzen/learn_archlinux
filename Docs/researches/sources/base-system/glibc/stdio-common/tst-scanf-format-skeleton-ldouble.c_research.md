# Research: sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-ldouble.c

Source group: `group-002595-e8c80a10a44d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-short-i.input`
- **Purpose:** Data-driven cases for `%hi` (signed short, base-auto integer parse), including assignment-suppressed forms and width-limited forms.
- **Important symbols/config:** Record layout matches skeleton format: `format:input:expected_result:expected_count[:expected_value]:`.
- **Dependencies:** Parsed by `tst-scanf-format-skeleton.c` via stdin.
- **Integration role:** Validates sign handling, `0x`/octal/`0b` prefixes, overflow/wrap behavior, width effects (`%1hi`, `%2hi`, `%4hi`, `%7hi`), and leading-space skipping.
- **Risks & study notes:** Contains many glibc-specific `%b` cases; expected values encode truncation/wrap semantics, so failures often indicate parser-width or base-detection regressions.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-c.c`
- **Purpose:** Instantiates generic scanf test skeleton for character conversions.
- **Important symbols/config:** `typedef char *type_t;` then includes `tst-scanf-format-character.h` and common skeleton.
- **Dependencies:** Relies on helper header to provide required callable objects expected by the skeleton.
- **Integration role:** Binds generic engine to `%c/%s`-style value storage.
- **Risks & study notes:** Type is pointer-based; correctness depends on helper’s allocation/termination checks.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-char.c`
- **Purpose:** Signed-char integer test instantiation.
- **Important symbols/config:** `typedef signed char type_t;` + `tst-scanf-format-integer.h`.
- **Dependencies:** Generic skeleton + integer helper.
- **Integration role:** Exercises integer conversions targeted to `signed char`.
- **Risks & study notes:** Signed overflow/truncation expectations are architecture-sensitive if assumptions drift from helper logic.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-double.c`
- **Purpose:** Double-precision floating conversion instantiation.
- **Important symbols/config:** `typedef double type_t;` + `tst-scanf-format-real.h`.
- **Dependencies:** Real helper + common skeleton.
- **Integration role:** Reuses parsing harness for `%f/%e/%g`-family behavior into `double`.
- **Risks & study notes:** Locale/rounding edge cases likely handled in helper, not here.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-float.c`
- **Purpose:** Float conversion instantiation.
- **Important symbols/config:** `typedef float type_t;` + real helper include.
- **Dependencies:** `tst-scanf-format-real.h`, shared skeleton.
- **Integration role:** Same as double variant but narrower destination type.
- **Risks & study notes:** Precision-loss expectations must match helper verification rules.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-int.c`
- **Purpose:** `int` integer conversion instantiation.
- **Important symbols/config:** `typedef int type_t;` + integer helper include.
- **Dependencies:** `tst-scanf-format-integer.h`, shared skeleton.
- **Integration role:** Core signed integer target for many `%d/%i/%x/%o/%u/%b` datasets.
- **Risks & study notes:** Width and overflow interpretation is delegated to helper + input expectations.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-ldouble.c`
- **Purpose:** Long-double conversion instantiation.
- **Important symbols/config:** `typedef long double type_t;` + real helper.
- **Dependencies:** real helper + skeleton.
- **Integration role:** Extends same harness to highest floating precision path.
- **Risks & study notes:** ABI/platform differences in `long double` can affect expected matching.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-llong.c`
- **Purpose:** Signed `long long` integer instantiation.
- **Important symbols/config:** `typedef long long int type_t;`.
- **Dependencies:** integer helper + shared skeleton.
- **Integration role:** Large-width signed integer pathway.
- **Risks & study notes:** Dataset must encode 64-bit assumptions consistently.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-long.c`
- **Purpose:** Signed `long` integer instantiation.
- **Important symbols/config:** `typedef long int type_t;`.
- **Dependencies:** integer helper + skeleton.
- **Integration role:** Tests `long` conversion semantics (LP64/ILP32 sensitive).
- **Risks & study notes:** Value-range expectations differ across data model if not normalized.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-short.c`
- **Purpose:** Signed `short` integer instantiation.
- **Important symbols/config:** `typedef short int type_t;`.
- **Dependencies:** integer helper + skeleton.
- **Integration role:** Used with `%h*` conversion datasets.
- **Risks & study notes:** Especially sensitive to truncation/width edge cases.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-uchar.c`
- **Purpose:** Unsigned-char integer instantiation.
- **Important symbols/config:** `#define TYPE_T_UNSIGNED_P 1`, `typedef unsigned char type_t;`.
- **Dependencies:** integer helper + skeleton.
- **Integration role:** Enables unsigned overflow checks in `read_integer` path and value verification.
- **Risks & study notes:** Negative input cases intentionally validate modulo/wrap expectations.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-uint.c`
- **Purpose:** Unsigned-int instantiation.
- **Important symbols/config:** `TYPE_T_UNSIGNED_P=1`, `typedef unsigned int type_t;`.
- **Dependencies:** integer helper + skeleton.
- **Integration role:** Unsigned `%u/%x/%o/%b` validation for `unsigned int`.
- **Risks & study notes:** Saturation vs wrap expectations come from test data/helper contract.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-ullong.c`
- **Purpose:** Unsigned long long instantiation.
- **Important symbols/config:** `TYPE_T_UNSIGNED_P=1`, `typedef unsigned long long int type_t;`.
- **Dependencies:** integer helper + skeleton.
- **Integration role:** 64-bit unsigned conversion coverage.
- **Risks & study notes:** Large literal handling and boundary behavior are critical.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-ulong.c`
- **Purpose:** Unsigned long instantiation.
- **Important symbols/config:** `TYPE_T_UNSIGNED_P=1`, `typedef unsigned long int type_t;`.
- **Dependencies:** integer helper + skeleton.
- **Integration role:** Unsigned long conversion path.
- **Risks & study notes:** Data-model dependence (`unsigned long` width) matters.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton-ushort.c`
- **Purpose:** Unsigned short instantiation.
- **Important symbols/config:** `TYPE_T_UNSIGNED_P=1`, `typedef unsigned short int type_t;`.
- **Dependencies:** integer helper + skeleton.
- **Integration role:** `%hu/%ho/%hx/%hb` style coverage target.
- **Risks & study notes:** Width-limited scans and wraparound are high-signal areas.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton.c`
- **Purpose:** Generic data-driven engine for scanf-family conformance tests.
- **Important symbols/config:** Core functions `read_input`, `read_integer`, `do_scanf`, `do_test`; appends `%lln` to every format to verify consumed character count; `TYPE_T_UNSIGNED_P` toggles parser overflow policy; local `dladdr` stub to speed `mtrace`.
- **Dependencies:** C stdlib headers, glibc `support/check.h`, `support/support.h`, definitions from includer (`scanf_under_test`, `verify_input`, `pointer_to_value`, `initialize_value`, `type_t`).
- **Integration role:** Central parser/validator for all `.input` datasets and all wrapper families (`scanf`, `sscanf`, `vscanf`, etc.).
- **Risks & study notes:**  
  - Record parsing is strict; malformed separators immediately fail.  
  - `read_integer` only parses decimal metadata fields, not test input payloads.  
  - Error codes are negative and reused for I/O/format/runtime failures, so mismatches can look similar without line context.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-skeleton.h`
- **Purpose:** Shared declarations/constants for skeleton-driven tests.
- **Important symbols/config:** `SIZE_CHUNK`, error enum (`INPUT_*`, `OUTPUT_*`), static declarations for `read_integer`, `read_input`, global `line`.
- **Dependencies:** `<stddef.h>`.
- **Integration role:** Contract between wrappers/helpers and core skeleton.
- **Risks & study notes:** Static declarations mean each TU gets private state; include ordering must remain consistent.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-c.c`
- **Purpose:** `sscanf` test entry for character conversions.
- **Important symbols/config:** Includes skeleton header, `tst-scanf-format-ss.h`, then instantiation include.
- **Dependencies:** `ss` wrapper macro + character skeleton instantiation.
- **Integration role:** Binds core engine to string-source scanning.
- **Risks & study notes:** Uses nonstandard include of a `.c` file; build system must compile as intended.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-char.c`
- **Purpose:** `sscanf` signed-char conversion test entry.
- **Important symbols/config:** Includes `ss` wrapper + signed-char instantiation include.
- **Dependencies:** skeleton header, `tst-scanf-format-ss.h`, skeleton-char TU include.
- **Integration role:** Concrete executable for this type/backend pairing.
- **Risks & study notes:** Same `.c`-include coupling as above.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-double.c`
- **Purpose:** `sscanf` double conversion test entry.
- **Important symbols/config:** Includes double instantiation.
- **Dependencies:** `tst-scanf-format-ss.h` and skeleton-double TU.
- **Integration role:** String-backed floating parse validation.
- **Risks & study notes:** Floating compare semantics live in helper, not this file.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-float.c`
- **Purpose:** `sscanf` float conversion test entry.
- **Important symbols/config:** Includes float instantiation.
- **Dependencies:** skeleton + `ss` wrapper + float type TU.
- **Integration role:** Backend/type permutation coverage.
- **Risks & study notes:** Narrow float precision edge cases depend on helper.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-int.c`
- **Purpose:** `sscanf` int conversion test entry.
- **Important symbols/config:** Includes int instantiation.
- **Dependencies:** `ss` wrapper + skeleton-int TU.
- **Integration role:** Primary integer backend test for `sscanf`.
- **Risks & study notes:** None beyond shared harness assumptions.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-ldouble.c`
- **Purpose:** `sscanf` long-double conversion test entry.
- **Important symbols/config:** Includes ldouble instantiation.
- **Dependencies:** `ss` wrapper + skeleton-ldouble TU.
- **Integration role:** High-precision string-source parse coverage.
- **Risks & study notes:** Platform `long double` format can vary.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-llong.c`
- **Purpose:** `sscanf` long-long conversion test entry.
- **Important symbols/config:** Includes llong instantiation.
- **Dependencies:** `ss` wrapper + skeleton-llong TU.
- **Integration role:** 64-bit signed integer coverage for `sscanf`.
- **Risks & study notes:** Boundary literals must match host width expectations.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-long.c`
- **Purpose:** `sscanf` long conversion test entry.
- **Important symbols/config:** Includes long instantiation TU.
- **Dependencies:** `ss` wrapper + skeleton-long.
- **Integration role:** `long` conversion backend path.
- **Risks & study notes:** LP64/ILP32 differences matter.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-short.c`
- **Purpose:** `sscanf` short conversion test entry.
- **Important symbols/config:** Includes short instantiation TU.
- **Dependencies:** `ss` wrapper + skeleton-short.
- **Integration role:** Short integer path for string scanning.
- **Risks & study notes:** Width truncation cases are common failure points.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-uchar.c`
- **Purpose:** `sscanf` unsigned-char conversion test entry.
- **Important symbols/config:** Includes uchar instantiation (`TYPE_T_UNSIGNED_P=1` via included TU).
- **Dependencies:** `ss` wrapper + skeleton-uchar.
- **Integration role:** Unsigned char + string-source permutation.
- **Risks & study notes:** Negative input wrap tests are intentional.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-uint.c`
- **Purpose:** `sscanf` unsigned-int conversion test entry.
- **Important symbols/config:** Includes uint instantiation TU.
- **Dependencies:** `ss` wrapper + skeleton-uint.
- **Integration role:** Unsigned int backend path.
- **Risks & study notes:** Overflow expectations rely on dataset semantics.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-ullong.c`
- **Purpose:** `sscanf` unsigned long long conversion test entry.
- **Important symbols/config:** Includes ullong instantiation TU.
- **Dependencies:** `ss` wrapper + skeleton-ullong.
- **Integration role:** 64-bit unsigned backend path.
- **Risks & study notes:** Largest-number cases are high-value regressions.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-ulong.c`
- **Purpose:** `sscanf` unsigned long conversion test entry.
- **Important symbols/config:** Includes ulong instantiation TU.
- **Dependencies:** `ss` wrapper + skeleton-ulong.
- **Integration role:** Unsigned long path.
- **Risks & study notes:** Width model affects expectations.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss-ushort.c`
- **Purpose:** `sscanf` unsigned short conversion test entry.
- **Important symbols/config:** Includes ushort instantiation TU.
- **Dependencies:** `ss` wrapper + skeleton-ushort.
- **Integration role:** Unsigned short backend path.
- **Risks & study notes:** Base-prefix + width interactions are dense in related inputs.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ss.h`
- **Purpose:** Wrapper macro implementing `scanf_under_test` for `sscanf` backend.
- **Important symbols/config:** Persistent buffer (`sscanf_buf`), chunked growth with `xrealloc`, destructor frees buffer, macro reads input until `:`, NUL-terminates, pushes `:` back with `ungetc`, then calls `sscanf`.
- **Dependencies:** `read_input` from skeleton, `SIZE_CHUNK`, `INPUT_*` codes.
- **Integration role:** Adapts line-stream test data into in-memory string scanning while preserving parser behavior expected by skeleton.
- **Risks & study notes:**  
  - Depends on successful `ungetc` of `:`.  
  - Macro complexity (`goto out`, statement-expression) is GCC-extension dependent.  
  - Incorrect delimiter handling would desynchronize record parsing.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-uchar-b.input`
- **Purpose:** Unsigned-char binary conversion (`%hhb`) dataset.
- **Important symbols/config:** Tests plain binary and `0B`/`0b` prefixes, sign variants, assignment suppression, multiple widths (`1,2,3,5`), and whitespace-prefixed records.
- **Dependencies:** Consumed by skeleton + unsigned char instantiation.
- **Integration role:** Validates `%b` extension behavior and modulo-8-bit outcomes.
- **Risks & study notes:** `%b` is extension-specific; many expected values encode width truncation before numeric interpretation.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-uchar-o.input`
- **Purpose:** Unsigned-char octal conversion (`%hho`) dataset.
- **Important symbols/config:** Covers octal literals with/without leading `0`, sign handling, widths (`1,2,3,5`), suppression, and whitespace variants.
- **Dependencies:** Skeleton + `unsigned char` type path.
- **Integration role:** Verifies base-8 parsing and 8-bit wrap.
- **Risks & study notes:** Width behavior around prefixes (`0...`) is easy to regress.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-uchar-u.input`
- **Purpose:** Unsigned-char decimal conversion (`%hhu`) dataset.
- **Important symbols/config:** Boundary values (`255`, `256`, `297`), signs, widths (`1,2,3,5`), suppression, whitespace variants.
- **Dependencies:** Skeleton + uchar unsigned instantiation.
- **Integration role:** Checks decimal parsing modulo 256 and width-limited partial parses.
- **Risks & study notes:** Negative-input handling to unsigned is explicitly asserted.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-uchar-x.input`
- **Purpose:** Unsigned-char lowercase-hex conversion (`%hhx`) dataset.
- **Important symbols/config:** Mixed-case digits, optional `0x/0X`, signs, widths, suppression, whitespace cases.
- **Dependencies:** Skeleton + uchar path.
- **Integration role:** Validates hex parser acceptance and prefix/width interactions.
- **Risks & study notes:** Prefix consumed/not-consumed behavior under tight widths is heavily tested.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-uchar-xx.input`
- **Purpose:** Unsigned-char uppercase-hex conversion (`%hhX`) dataset.
- **Important symbols/config:** Same structure as `%hhx`, ensuring `%X` conversion parity.
- **Dependencies:** Skeleton + uchar path.
- **Integration role:** Confirms `%x` vs `%X` behavior consistency.
- **Risks & study notes:** Differences should be only conversion specifier letter, not parse semantics.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ullong-b.input`
- **Purpose:** Unsigned long long binary conversion (`%llb`) dataset.
- **Important symbols/config:** Very large binary literals around 64-bit limits, widths (`1,2,15,25`), signs, prefix variants, suppression, whitespace forms.
- **Dependencies:** Skeleton + ullong unsigned instantiation.
- **Integration role:** Stress-tests 64-bit `%b` parsing, overflow behavior, and width clipping.
- **Risks & study notes:** Extension-heavy and boundary-heavy; ideal for detecting integer overflow handling regressions.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ullong-o.input`
- **Purpose:** Unsigned long long octal (`%llo`) dataset.
- **Important symbols/config:** Includes near/at-overflow octal literals, widths (`1,2,15,25`), sign and plus forms, whitespace variants.
- **Dependencies:** Skeleton + ullong unsigned path.
- **Integration role:** Validates base-8 parsing for 64-bit unsigned with wrap/saturation expectations from dataset.
- **Risks & study notes:** Long octal strings are fragile to off-by-one width and overflow logic.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ullong-u.input`
- **Purpose:** Unsigned long long decimal (`%llu`) dataset.
- **Important symbols/config:** Exact max `18446744073709551615`, overflow `+1`, alternate overflow values, widths (`1,2,15,25`), signed forms, whitespace variants.
- **Dependencies:** Skeleton + ullong unsigned path.
- **Integration role:** Core decimal boundary validation for 64-bit unsigned.
- **Risks & study notes:** Expected handling of overflow appears to clamp/retain max in dataset semantics; verify helper/backend contract if failures occur.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ullong-x.input`
- **Purpose:** Unsigned long long hex lowercase (`%llx`) dataset.
- **Important symbols/config:** Boundary hex values (`ffffffffffffffff`, `10000000000000000`), mixed prefix usage, widths (`1,2,15,25`), sign variants, whitespace variants.
- **Dependencies:** Skeleton + ullong unsigned path.
- **Integration role:** High-coverage hex parsing and width-clipping checks for 64-bit unsigned.
- **Risks & study notes:** Prefix with constrained width is a common parser edge.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ullong-xx.input`
- **Purpose:** Unsigned long long hex uppercase (`%llX`) dataset.
- **Important symbols/config:** Mirrors `%llx` cases to enforce `%X` equivalence.
- **Dependencies:** Skeleton + ullong path.
- **Integration role:** Confirms case-insensitive hex acceptance and specifier parity.
- **Risks & study notes:** Should only differ in conversion character; semantic divergence indicates bug.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ushort-b.input`
- **Purpose:** Unsigned short binary (`%hb`) dataset.
- **Important symbols/config:** 16-bit boundary values, sign variants, widths (`1,2,4,7`), prefixes, suppression, whitespace variants.
- **Dependencies:** Skeleton + ushort unsigned instantiation.
- **Integration role:** Verifies `%b` semantics for 16-bit unsigned destinations.
- **Risks & study notes:** Many expected values derive from width-limited parse before conversion.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ushort-o.input`
- **Purpose:** Unsigned short octal (`%ho`) dataset.
- **Important symbols/config:** Octal limits (`177777`, `200000`), widths (`1,2,4,7`), sign/prefix forms, suppression, whitespace forms.
- **Dependencies:** Skeleton + ushort path.
- **Integration role:** Base-8 unsigned short coverage with truncation/wrap assertions.
- **Risks & study notes:** Overflow-to-zero / modulo behavior is explicit in expected values.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ushort-u.input`
- **Purpose:** Unsigned short decimal (`%hu`) dataset.
- **Important symbols/config:** Boundary values around `65535`, widths (`1,2,4,7`), signed inputs, whitespace variants.
- **Dependencies:** Skeleton + ushort path.
- **Integration role:** Decimal unsigned short conversion correctness and width truncation checks.
- **Risks & study notes:** Negative-to-unsigned behavior is intentionally tested.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ushort-x.input`
- **Purpose:** Unsigned short lowercase hex (`%hx`) dataset.
- **Important symbols/config:** `ffff`/`10000` boundaries, `0x` prefixes, widths (`1,2,4,7`), sign/whitespace variants.
- **Dependencies:** Skeleton + ushort path.
- **Integration role:** Hex parser edge coverage for 16-bit unsigned.
- **Risks & study notes:** Width + prefix interactions are dense and high-signal.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-ushort-xx.input`
- **Purpose:** Unsigned short uppercase hex (`%hX`) dataset.
- **Important symbols/config:** Mirrors `%hx` coverage for `%X`.
- **Dependencies:** Skeleton + ushort path.
- **Integration role:** Ensures `%x/%X` parity at 16-bit target width.
- **Risks & study notes:** Any mismatch with `%hx` likely parser branch inconsistency.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-c.c`
- **Purpose:** `vscanf` character-conversion test entry.
- **Important symbols/config:** Includes skeleton header, `tst-scanf-format-v.h`, and character skeleton TU.
- **Dependencies:** `v` backend wrapper + core skeleton.
- **Integration role:** Backend/type permutation for varargs `vscanf`.
- **Risks & study notes:** Relies on helper macro/function in `tst-scanf-format-v.h` (not shown).

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-char.c`
- **Purpose:** `vscanf` signed-char conversion test entry.
- **Important symbols/config:** Includes `v` wrapper and signed-char instantiation.
- **Dependencies:** skeleton header, `tst-scanf-format-v.h`, skeleton-char TU.
- **Integration role:** `vscanf` + signed-char integer path.
- **Risks & study notes:** Same `.c` include pattern and backend helper dependency.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-double.c`
- **Purpose:** `vscanf` double conversion test entry.
- **Important symbols/config:** Includes double instantiation TU.
- **Dependencies:** `tst-scanf-format-v.h` + skeleton-double.
- **Integration role:** Varargs backend coverage for floating conversion.
- **Risks & study notes:** Floating verification logic is external in helper headers.

### FILE: `sources/base-system/glibc/stdio-common/tst-scanf-format-v-float.c`
- **Purpose:** `vscanf` float conversion test entry.
- **Important symbols/config:** Includes float instantiation TU.
- **Dependencies:** `v` wrapper + skeleton-float.
- **Integration role:** Completes shown `vscanf` frontend permutations.
- **Risks & study notes:** Precision expectations depend on real-helper verify rules.

