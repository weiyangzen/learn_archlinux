# Research: sources/base-system/coreutils/tests/basenc/bounded-memory.sh

Source group: `group-001170-9d77a08466d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/basenc/base64.pl`

- **Purpose**: Perl-driven functional test matrix for both `base32` and `base64` CLIs (encode/decode, wrapping, invalid args, buffer-boundary behavior).
- **Important symbols/config**:
  - `enc64($n)`, `enc32($n)`: deterministic expected-output generators for repeated `'a'` input.
  - `wrap($s,$width)`: injects line breaks and enforces trailing newline for wrapped-output expectations.
  - `gen_tests($prog)`: builds `@Tests`, including auto-generated decode cases from successful encode cases plus newline-insertion variants.
  - `@ENV{LANGUAGE,LANG,LC_ALL} = ('C') x 3`: stabilizes diagnostics for exact string matching.
  - `a3k/a3k_nl`: crafted ~4KB encoded payloads to hit decode buffer edge cases.
- **Dependencies**:
  - Relies on test harness `run_tests(...)` (provided by coreutils Perl test framework).
  - Depends on external binaries `base32` and `base64` in test PATH.
- **Integration role**:
  - Validates shared/CLI behavior (`--wrap`, `--decode`, operand parsing), decode robustness, and historical boundary conditions.
  - Includes program-specific branch for extra base64 padding/invalid-input scenarios.
- **Risks / fragility**:
  - Heavy exact-error-string assertions can break on message wording changes.
  - Auto-generated decode permutations increase coverage but can obscure which base case failed.
- **Study notes**:
  - Good example of combinatorial test expansion from canonical vectors.
  - Comments explicitly document buffer-boundary intent (“final base-64 byte in a buffer all by itself”).

---

### `sources/base-system/coreutils/tests/basenc/basenc.pl`

- **Purpose**: Broad functional coverage of `basenc` encodings other than standalone `base64/base32` programs, including decode strictness and `-i` ignore-garbage behavior.
- **Important symbols/config**:
  - Fixed vectors for `--base64`, `--base64url`, `--base32`, `--base32hex`, `--base16`, `--base2msbf/--base2lsbf` (via short forms `--base2m/--base2l` in many tests), `--z85`, `--base58`.
  - Regression vector `b64_bug49741_*`: 8K-ish decode case (`"YWJj" x 2000`) tied to historical bug.
  - Large base58 stress vectors: `32768` chars/bytes and full alphabet round-trip.
  - Post-pass loop appends `{OUT_SUBST=>'s/\n$//s'}` to normalize implicit trailing newline.
- **Dependencies**:
  - Uses `run_tests(...)` harness and `basenc` binary.
  - Locale pinned to `C` for deterministic stderr checks.
- **Integration role**:
  - Central compatibility/behavior contract for `basenc` sub-encodings, including invalid-character handling, padding tolerance, newline handling, and boundary-length rules (notably Z85 multiples-of-4/5).
- **Risks / fragility**:
  - Exact stderr checks can be brittle across wording changes.
  - Uses option abbreviations (`--base2m`, `--base2l`); future option namespace changes could make abbreviations ambiguous.
  - Contains a syntactic oddity (`..., {IN=>...}, , {OUT=>...}, ...` in `b32h_5`) that relies on Perl list permissiveness.
- **Study notes**:
  - Strong negative-path coverage (invalid chars, partial padding, mixed padding/newline streams).
  - Useful map of per-encoding semantic differences (e.g., base64url rejecting `+` and `/`).

---

### `sources/base-system/coreutils/tests/basenc/bounded-memory.sh`

- **Purpose**: Ensures `basenc` operates in bounded memory on effectively unbounded input (`/dev/zero`) for most algorithms.
- **Important symbols/config**:
  - `get_min_ulimit_v_ timeout 10 basenc --base64 /dev/null`: derives minimal viable virtual-memory limit.
  - Loop over algorithms except `--base58`, running each under `ulimit -v $(($vm+6000))` with `timeout 0.5`.
  - Expects exit code `124` (timeout), treating other exits as possible over-memory or unexpected failure.
- **Dependencies**:
  - `tests/init.sh` helpers: `path_prepend_`, `print_ver_`, `get_min_ulimit_v_`, `skip_`, `Exit`.
  - External tools: `timeout`, shell `ulimit`, `/dev/zero`.
- **Integration role**:
  - Resource-usage guardrail test complementing correctness tests; catches accidental whole-input buffering.
- **Risks / fragility**:
  - Timing-sensitive (`0.5s`) and environment-dependent; slow/loaded systems may be noisy.
  - `ulimit -v` behavior varies across platforms/shells.
- **Study notes**:
  - Explicitly excludes `--base58`, suggesting different complexity/memory profile or separate coverage strategy.

---

### `sources/base-system/coreutils/tests/basenc/large-input.sh`

- **Purpose**: Regression test for very large base58 input handling.
- **Important symbols/config**:
  - Creates `20MiB` zero file via `truncate -s20MiB file.zeros`.
  - Asserts encoded length: `basenc --base58 file.zeros | wc -c` equals `21247462`.
  - Comment documents historical failure threshold in coreutils `v9.8` (`> 15,561,475 bytes`).
- **Dependencies**:
  - `tests/init.sh` (`path_prepend_`, `print_ver_`, `framework_failure_`, `Exit`).
  - External tools: `truncate`, `wc`, `basenc`.
- **Integration role**:
  - Targeted non-memory regression check for base58 big-input correctness/algorithm stability.
- **Risks / fragility**:
  - Hardcoded expected byte count tightly couples to current encoding semantics/line-wrapping behavior.
  - Requires filesystem support and `truncate` size-suffix compatibility.
- **Study notes**:
  - Minimal but high-value: single assertion directly tied to a documented historical limit bug.

