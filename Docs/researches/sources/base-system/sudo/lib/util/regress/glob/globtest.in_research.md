# Research: sources/base-system/sudo/lib/util/regress/glob/globtest.in

Source group: `group-008287-329d30bc5b20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/lib/util/regress/glob/files`
- **Purpose**: Fixture manifest of fake executable paths under `fake/bin/` used by glob regression tests.
- **Important symbols/config**: Not code; key detail is inclusion of unusual filename `fake/bin/[` plus many command-like names (`sha256`, `rmdir`, etc.) to exercise character classes, brace expansion targets, and prefix matching.
- **Dependencies**: Depends on test setup creating these paths exactly; `globtest.in` expected outputs are tightly coupled to this list.
- **Integration role**: Acts as the canonical dataset that glob patterns are matched against in the regression harness.
- **Risks**: Any fixture drift (missing/extra/renamed files) will cause deterministic test failures in `globtest.in` cases.
- **Study notes**: Use this file first when debugging expected-vs-actual mismatches; validate filesystem order assumptions only when `GLOB_NOSORT` is involved.

## `sources/base-system/sudo/lib/util/regress/glob/globtest.c`
- **Purpose**: Standalone regression driver that parses test cases, executes `glob()`, and compares actual matches to expected lines.
- **Important symbols/config**:
  - `MAX_RESULTS` limits expected results per case to 256.
  - `struct gl_entry` stores one test case: pattern, flags, expected results.
  - Header line format: `[pattern] <FLAG1|FLAG2|...>`; supports `GLOB_*` flags plus `NONE`.
  - Entry parsing is strict (newline required, valid `[]` and `<>` delimiters).
- **Dependencies**:
  - Uses system `glob.h` when `HAVE_GLOB`, otherwise `compat/glob.h`.
  - Uses sudo utility interfaces (`initprogname`, `getprogname`, `sudo_dso_public`).
  - Runtime dependency on fixture filesystem content.
- **Integration role**: Core validator for `lib/util` glob behavior, including optional extensions (`GLOB_BRACE`, `GLOB_TILDE`) and POSIX-style bracket classes in patterns.
- **Risks**:
  - `globfree(&gl)` is never called, so each test leaks glob-allocated memory.
  - On count mismatch path, expected `entry.results[]` strings are not freed.
  - Error reporting on `glob()` failure uses `errno`; some `glob` return codes (e.g., nomatch) may not map cleanly to `errno`, so diagnostics can mislead.
- **Study notes**:
  - Default glob sorting means expected output order matters unless `GLOB_NOSORT`.
  - Add new flags by extending the parser’s `strcmp` chain.
  - Failure output distinguishes count mismatch vs element mismatch, which helps isolate fixture drift vs ordering/content bugs.

## `sources/base-system/sudo/lib/util/regress/glob/globtest.in`
- **Purpose**: Declarative test vector file consumed by `globtest.c`.
- **Important symbols/config**:
  - Case format matches parser contract: `[pattern] <flags>` followed by expected paths.
  - Current scenarios cover:
    - Character class prefix match (`[[:alpha:]]*`).
    - Brace expansion with `GLOB_BRACE` (`rm{,dir,ail}`).
    - Digit class exact and prefix (`sha[[:digit:]]`, `sha[[:digit:]]*`).
    - Simple range (`ca[a-z]`).
- **Dependencies**: Expected lines depend directly on `fake/bin/*` fixtures from the `files` manifest.
- **Integration role**: Defines behavior baseline for regression checks; effectively documents intended glob semantics for this test scope.
- **Risks**:
  - Order-sensitive expected outputs can fail if glob implementation or locale sorting behavior differs.
  - Uses extensions (`GLOB_BRACE`) that may vary across libc/compat implementations.
- **Study notes**:
  - To add a case, keep expected paths fully explicit and ordered as produced by current glob implementation.
  - For portability-focused tests, isolate extension-dependent cases with explicit flags like this file does.

