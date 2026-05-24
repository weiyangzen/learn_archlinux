# Research: sources/base-system/glibc/timezone/tst-timezone.c

Source group: `group-003276-da2c4c1de365`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/timezone/private.h`
- **Purpose:** Core internal portability/config header for tzcode (zic/zdump/localtime stack), not a public API.
- **Key symbols/config:** Feature-test macros (`_GNU_SOURCE`, `_TIME_BITS=64`), compatibility toggles (`PORT_TO_C89`, `SUPPORT_C89`, `SUPPORT_POSIX2008`), capability probes (`HAVE_*`), attribute macros (`ATTRIBUTE_*`), time-range helpers (`TIME_T_MIN/MAX`, `TYPE_BIT`), optional symbol renaming when `TZ_TIME_T`.
- **Dependencies/integration:** Pulled by tz C sources; centralizes libc/compiler differences and fallback shims (`strnlen`, `mempcpy`, `restrict`, overflow helpers).
- **Risks/study notes:** Heavy macro surface can change ABI/behavior globally if inclusion order is wrong; especially study `TZ_TIME_T` renaming paths and `SUPPORT_POSIX2008` branches when debugging symbol/export mismatches.

### `sources/base-system/glibc/timezone/simplebackw`
- **Purpose:** Minimal backward-compatibility link set.
- **Key symbols/config:** `Link Etc/UTC UTC`, `Link Etc/Universal Universal`.
- **Dependencies/integration:** Consumed by `zic` to produce alias zone files.
- **Risks/study notes:** Low risk; mainly ensures legacy names resolve.

### `sources/base-system/glibc/timezone/solar87`
- **Purpose:** Synthetic 1987 Riyadh “apparent solar time” dataset.
- **Key symbols/config:** Daily `Rule sol87` entries with second-level SAVE offsets; `Zone Asia/Riyadh87` at `3:07:04` with rules active only for 1987; `Link` to `Mideast/Riyadh87`.
- **Dependencies/integration:** Parsed by `zic` into TZif transitions.
- **Risks/study notes:** Very dense hand-maintained transitions; intended historical/special-use data, not modern civil-time policy.

### `sources/base-system/glibc/timezone/solar88`
- **Purpose:** Same pattern as `solar87`, for year 1988.
- **Key symbols/config:** `Rule sol88` daily offsets; `Zone Asia/Riyadh88`; compatibility `Link Mideast/Riyadh88`.
- **Dependencies/integration:** `zic` input file.
- **Risks/study notes:** Similar maintainability/verification risk due to large transition table volume.

### `sources/base-system/glibc/timezone/solar89`
- **Purpose:** Same pattern for 1989, with documented explicit astronomical approximation formula.
- **Key symbols/config:** `Rule sol89`, `Zone Asia/Riyadh89`, `Link Mideast/Riyadh89`.
- **Dependencies/integration:** `zic` input.
- **Risks/study notes:** Formula/rounding assumptions are embedded in comments; useful for understanding provenance and expected precision.

### `sources/base-system/glibc/timezone/southamerica`
- **Purpose:** Major tzdb source for South America and nearby Atlantic regions.
- **Key symbols/config:** Large `Rule` blocks (`Arg`, `Brazil`, `Chile`, `Para`, `Uruguay`, etc.) and many `Zone` definitions (`America/Argentina/*`, `America/Sao_Paulo`, `America/Santiago`, etc.), with extensive historical notes.
- **Dependencies/integration:** Primary policy/history input for `zic`; drives runtime timezone behavior in glibc.
- **Risks/study notes:** Mixed source quality and explicit uncertainty in comments; many politically volatile DST rules and future projections (some marked approximate), so verify against newer tzdb revisions when investigating modern timestamps.

### `sources/base-system/glibc/timezone/systemv`
- **Purpose:** Legacy System V-style DST rules kept mostly as commented reference.
- **Key symbols/config:** `Rule SystemV` transitions; `Zone SystemV/*` lines intentionally commented out.
- **Dependencies/integration:** Mostly archival unless uncommented and compiled intentionally.
- **Risks/study notes:** Historically limited model (no half-hour Newfoundland, outdated U.S. rule assumptions).

### `sources/base-system/glibc/timezone/test-tz.c`
- **Purpose:** Regression test for `mktime` behavior under several `TZ` env values.
- **Key symbols/config:** `tests[]` mapping TZ strings to expected epoch seconds; fixed `struct tm` input.
- **Dependencies/integration:** Uses libc `setenv`, `mktime`; exits success/failure for test harnesses.
- **Risks/study notes:** Epoch expectations are brittle across implementation changes; good smoke test for TZ parsing defaults (`""`, `:UTC`, `UTC0`).

### `sources/base-system/glibc/timezone/tst-bz28707.c`
- **Purpose:** Bug regression for truncated TZif handling where transition/type arrays are sparse.
- **Key symbols/config:** Sets `TZ=XT5`, calls `tzset`, asserts `tzname[1] == "-03"`.
- **Dependencies/integration:** glibc support test framework (`support/check.h`, `test-driver.c`).
- **Risks/study notes:** Relies on crafted test zone semantics; errno check is diagnostic-only by design.

### `sources/base-system/glibc/timezone/tst-bz29951.c`
- **Purpose:** Ensures `daylight`/`timezone` globals are correct when last DST transition changes DST flag without offset delta.
- **Key symbols/config:** `set_timezone("XT6")`; checks `daylight != 0`, `timezone == -7200`, and `localtime` re-initialization behavior.
- **Dependencies/integration:** libc timezone globals plus support test macros.
- **Risks/study notes:** Targets subtle state initialization bugs; valuable for regression around tzset/localtime interaction.

### `sources/base-system/glibc/timezone/tst-timezone.c`
- **Purpose:** Broad validation of `tzset`, `tzname`, `timezone`, `daylight`, and `mktime` behavior across representative zones.
- **Key symbols/config:** `tests[]` expected tuples per zone; explicit post checks including London/GMT case.
- **Dependencies/integration:** Uses old `test-skeleton.c`; relies on environment mutation (`putenv`) and libc globals.
- **Risks/study notes:** Sensitive to tzdb content/version and abbreviation policy; useful for catching regressions in global variable refresh semantics.

### `sources/base-system/glibc/timezone/tst-tzset.c`
- **Purpose:** Robustness test for `tzset` against malformed/unexpected inputs and very large TZ files/variables.
- **Key symbols/config:** Crafts TZif-like files (`create_tz_file`), imposes `RLIMIT_AS`, tests `XT1..XT4`, huge sparse files, huge TZ strings.
- **Dependencies/integration:** glibc support helpers, large-file APIs (`open64`, `lseek64`), resource limits.
- **Risks/study notes:** Exercises memory/overflow/error-path hardening; important for crash/time-out regression coverage.

### `sources/base-system/glibc/timezone/tzfile.h`
- **Purpose:** Defines TZif on-disk layout and parser limits.
- **Key symbols/config:** `TZ_MAGIC`, `struct tzhead`, format notes for v2+/v3+ semantics, limit macros (`TZ_MAX_TIMES`, `TZ_MAX_TYPES`, `TZ_MAX_CHARS`, `TZ_MAX_LEAPS`).
- **Dependencies/integration:** Shared contract between `zic` output and runtime readers (`tzset`/localtime code).
- **Risks/study notes:** Limit macros are security/perf relevant; RFC alignment changes here ripple into reader/writer compatibility.

### `sources/base-system/glibc/timezone/tzselect.ksh`
- **Purpose:** Interactive timezone selection script producing a `TZ` value.
- **Key symbols/config:** CLI options (`-c`, `-n`, `--help`, `--version`), continent/country/region and coordinate workflows, heavy AWK-based table processing.
- **Dependencies/integration:** Requires POSIX-like shell plus `awk`, `date`, `sort`, optional `iconv`; reads `iso3166.tab`, `zone1970.tab`/`zonenow.tab`.
- **Risks/study notes:** Complex shell+awk quoting and locale/encoding handling are primary fragility points; test with non-UTF8 and minimal shells.

### `sources/base-system/glibc/timezone/version`
- **Purpose:** Stores timezone data release identifier.
- **Key symbols/config:** `2026b`.
- **Dependencies/integration:** Included by tools/tests (`version.h` generation flow) for reporting/version stamping.
- **Risks/study notes:** Low technical risk; operationally important for reproducibility and support triage.

### `sources/base-system/glibc/timezone/yearistype`
- **Purpose:** Helper script for zic rule predicates (`even|odd|uspres|nonpres|nonuspres`).
- **Key symbols/config:** Exit status indicates match; validates year/type argument format.
- **Dependencies/integration:** Called by tz build workflows when rule files use `TYPE`.
- **Risks/study notes:** Simple string-pattern logic; edge behavior depends on shell pattern matching conventions.

### `sources/base-system/glibc/timezone/zdump.c`
- **Purpose:** CLI utility to dump timezone transitions and formatted local/UTC views.
- **Key symbols/config:** Options `-c`, `-t`, `-i`, `-v`, `-V`; transition search (`hunt`), year-to-time conversion (`yeartot`), formatting helpers (`show`, `showtrans`, `format_utc_offset`), compatibility shims when APIs are missing.
- **Dependencies/integration:** Built atop `private.h` portability layer and tz APIs (`tzalloc`, `localtime_rz`, `mktime_z`), plus gettext.
- **Risks/study notes:** Contains overflow-sensitive arithmetic and fallback paths for nonstandard platforms; study `hunt` and formatting logic first when debugging transition boundary output anomalies.

