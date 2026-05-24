# Research: sources/base-system/sudo/plugins/sudoers/regress/env_match/check_env_pattern.c

Source group: `group-008370-98ac5adc4726`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/regress/env_match/check_env_pattern.c`

### Purpose
Small regression test driver for sudoers env-pattern matching. It reads test vectors (`pattern string expected_code`) and validates `matches_env_pattern()` behavior, reporting per-case mismatches and overall success rate.

### Important symbols / configuration
- `main(int argc, char *argv[])`
  - Accepts optional `-v` (currently ignored) and optional input file path (defaults to `stdin`).
  - Uses fixed buffers: `pattern[1024]`, `string[1024]`.
- `usage()`
  - Prints `usage: <prog> [-v] [inputfile]`.
- `matches_env_pattern(pattern, string, &full_match)` (from sudoers code)
  - Return value is combined with `full_match` into a final `got` code:
    - base match result from function (likely 0/1)
    - plus `1` if `full_match == true`
  - So expected values in data are effectively in `{0,1,2}`.
- `initprogname()` / `getprogname()`
  - sudo utility helpers for consistent program naming in logs/errors.

### Dependencies
- Standard C libs: `stdio.h`, `stdlib.h`, `string.h`.
- Sudoers internal API: `<sudoers.h>` (provides matcher + progname helpers + annotations/macros like `sudo_dso_public`, `sudo_noreturn`).
- Input format contract: whitespace-delimited `"%s %s %d\n"`.

### Integration role
Part of sudoers regression suite (`regress/env_match`): this binary executes a corpus file and serves as a quick verifier for env-pattern matching semantics, likely used in CI or local test runs when changing matcher logic.

### Risks / caveats
- `fscanf("%s")` into fixed 1024-byte arrays: potential overflow if malformed/oversized input is supplied.
- No robust parse diagnostics for partial lines (`got != 3` and not `EOF` are silently skipped).
- `-v` flag is accepted but has no effect (could confuse users expecting verbosity changes).
- Return code equals number of errors; large error counts could truncate in shells expecting 0–255 exit status.

### Study notes
- Key behavior to understand is how `matches_env_pattern()` distinguishes “match” vs “full match”; this harness encodes that as `1` vs `2`.
- Useful for reverse-engineering matcher semantics by reading test corpus and expected codes.
- If extending tests, preserve strict three-field whitespace format.

---

## `sources/base-system/sudo/plugins/sudoers/regress/env_match/data`

### Purpose
Test vector corpus consumed by `check_env_pattern.c`. Each line defines one matcher assertion:
`<pattern> <string> <expected_code>`.

### Important symbols / configuration
- `expected_code` values observed:
  - `0`: no match
  - `1`: match without `full_match`
  - `2`: match with `full_match` (inferred from harness logic)
- Patterns exercise env-specific forms:
  - Assignment/function-like payloads: `foo=(){false;}`
  - Wildcards around `=` and `()`: `foo=*`, `foo=()*`, `foo*()`, etc.
  - Path-like token matching: `MYPATH=*:/mydir:*`
  - Stress-style wildcard case: repeated `a*a*a*...` against long strings.

### Dependencies
- Consumed directly by `fscanf("%s %s %d")`; therefore:
  - No spaces allowed inside pattern/string tokens.
  - Comments/blank-line handling is not explicit in parser.

### Integration role
Defines regression expectations for env-pattern matching edge cases, especially around shell-function style env content and wildcard behavior. Acts as executable spec for matcher correctness.

### Risks / caveats
- Format is brittle due to simple scanner; accidental whitespace changes can invalidate parsing.
- Expected code semantics are implicit; not self-documented in file.
- Coverage seems targeted, not exhaustive (e.g., limited malformed-input cases).

### Study notes
- This file is the fastest way to infer intended matcher behavior for sudoers env rules.
- High-value cases:
  - Distinguishing exact-like vs partial wildcard matches (`1` vs `2`).
  - Shell function injection-shaped strings (historically security-relevant domain).
  - Catastrophic-backtracking resistance hints via long wildcard test vector.

