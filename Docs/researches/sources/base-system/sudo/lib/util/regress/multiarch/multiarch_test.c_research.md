# Research: sources/base-system/sudo/lib/util/regress/multiarch/multiarch_test.c

Source group: `group-008291-65d1cfa46a60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [multiarch_test.c](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/lib/util/regress/multiarch/multiarch_test.c)

- **Purpose**: Linux-focused regression test for `sudo_stat_multiarch()`. It validates that library/plugin paths are rewritten to architecture-qualified multiarch directories (for example `.../lib/...` to `.../lib/<machine>-linux-gnu/...`) and that already-qualified paths are handled correctly.
- **Important symbols/configuration**:
  - `ARCH_LIB` macro selects input baseline (`libx32`, `lib64`, or `lib32`) from ABI macros `__ILP32__` / `__LP64__`.
  - `struct multiarch_test { const char *inpath; char *outpath; }` holds expected mapping pairs.
  - `make_test_data()` builds 6 dynamic test cases using `uname().machine`; case 5 intentionally uses `inpath == expected multiarch path` and sets `outpath = NULL` to test “no rewrite/NULL return” behavior.
  - `main()` parses `-v` (ignored), runs tests under `#ifdef __linux__`, counts errors, prints success rate, and returns error count.
- **Dependencies**:
  - Sudo util APIs: `initprogname`, `getprogname`, `sudo_warnx`, `sudo_stat_multiarch`.
  - System/libc: `uname`, `calloc`, `asprintf`, `strcmp`, `free`, `getopt`.
  - Compile-time gating: almost all logic is Linux-only; non-Linux builds effectively no-op and return `0`.
- **Integration role**: Part of `lib/util/regress/multiarch` test coverage, confirming path-rewrite semantics in sudo’s utility layer for distro multiarch layouts (not runtime loading itself, but path decision logic feeding it).
- **Risks / edge cases**:
  - Assumes `<machine>-linux-gnu` naming convention; systems with different triplets may fail despite valid behavior.
  - `asprintf` dependency can be portability-sensitive outside GNU-like libc environments.
  - Non-Linux platforms skip tests silently, so CI may report success without exercising this path.
  - Correct memory ownership is subtle (`test_data[5]` frees `inpath` instead of `outpath`); changes here can easily introduce leaks/double-frees.
- **Study notes**:
  - This test encodes expected contract: `sudo_stat_multiarch(path, NULL)` may return rewritten path or `NULL` when no alternative is needed/found.
  - The failure branch in `make_test_data()` frees only populated outputs via sentinel walk; worth reviewing if test count changes.

