# Research: sources/base-system/util-linux/tests/ts/colcrt/regressions

Source group: `group-009408-ad769d35d829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/util-linux/tests/ts/colcrt/crash1](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/crash1)
- **Purpose:** Regression/fuzz-style input meant to exercise `colcrt` on malformed/non-printable byte streams that previously triggered crashes.
- **Important symbols/config:** Mostly control bytes (`0x17`, `0x00`, mixed high-bit bytes) and long repeated runs; not human-readable test text.
- **Dependencies:** Consumed by `check_input_file` in [`regressions`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/regressions).
- **Integration role:** Fed to `colcrt` under `timeout 2` and `LC_ALL=C.UTF-8` to validate non-crash behavior and bounded execution time.
- **Risks:** Locale/terminal decoding differences can change stderr text; binary payload can hide edge-case coverage intent.
- **Study notes:** Inspect with `xxd`/`od -An -tx1` to map byte classes and correlate with parser paths in `colcrt`.

### [sources/base-system/util-linux/tests/ts/colcrt/crash2](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/crash2)
- **Purpose:** Second crash-regression corpus input, broader mixed-content sample (control bytes + printable fragments + long repeated sections).
- **Important symbols/config:** Includes NUL, low control bytes, escape-like sequences, repeated `0x1d` blocks, and trailing high-bit byte.
- **Dependencies:** Executed by [`regressions`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/regressions) via stdin redirection.
- **Integration role:** Complements `crash1` to cover different malformed-input structures and buffer-handling paths.
- **Risks:** Very large repeated regions may stress performance/memory; behavior may differ if locale/byte-classification changes.
- **Study notes:** Compare with `crash1` to identify distinct trigger motifs (run-length patterns vs mixed token patterns).

### [sources/base-system/util-linux/tests/ts/colcrt/functional](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/functional)
- **Purpose:** Main functional test script for expected `colcrt` behavior across option variants.
- **Important symbols/config:** `TS_TOPDIR`, `TS_DESC="functional"`, `LC_CTYPE='C'`, subtests `no-options`, `no-underlining`, `half-lines`, `short-options`.
- **Dependencies:** Shared harness from `functions.sh`; requires `ts_check_wcsspn` and `TS_CMD_COLCRT`; uses inputs [`nasty-input`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/nasty-input) and [`underlines`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/underlines).
- **Integration role:** Produces standardized output/error logs for harness diffing; validates both long and short CLI options.
- **Risks:** Captures only the last command’s exit code per subtest (`echo "return value: $?"` after two runs), which can mask first-run failures.
- **Study notes:** If extending, capture per-command status explicitly to avoid false negatives.

### [sources/base-system/util-linux/tests/ts/colcrt/hang1](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/hang1)
- **Purpose:** Regression input targeting historical hang/infinite-loop behavior.
- **Important symbols/config:** Dense printable range plus control/high-bit bytes near tail.
- **Dependencies:** Used only by [`regressions`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/regressions) with `timeout`.
- **Integration role:** Confirms parser/formatter progress guarantees under pathological streams.
- **Risks:** Without timeout this case could stall CI; byte-level mutations may remove hang trigger.
- **Study notes:** Keep this file stable; treat as minimized reproducer unless a better minimized case is documented.

### [sources/base-system/util-linux/tests/ts/colcrt/nasty-input](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/nasty-input)
- **Purpose:** Structured adversarial functional input covering control chars, escapes, backspace/tab behavior, long line width, and embedded NULs.
- **Important symbols/config:** Includes ESC sequences (`\x1b6`–`\x1b9`), backspace (`\b`), tab, >132-char line, explicit ASCII `0–127` sweep.
- **Dependencies:** Read by [`functional`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/functional).
- **Integration role:** Exercises text normalization and overstrike/column handling in normal test mode (not crash fuzzing).
- **Risks:** Editors may corrupt control bytes/newlines; line-number prefixes shown in snippet may be presentation artifacts, not file content.
- **Study notes:** Verify raw bytes before editing; preserve exact control characters.

### [sources/base-system/util-linux/tests/ts/colcrt/regressions](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/regressions)
- **Purpose:** Regression harness for known crash/hang inputs.
- **Important symbols/config:** `TS_DESC="regressions"`, `check_input_file()`, `timeout 2`, `env LC_ALL=C.UTF-8`, stderr normalization via `sed -i`.
- **Dependencies:** `functions.sh`, `TS_CMD_COLCRT`, external tools `timeout` and `env`, and files `crash1`, `crash2`, `hang1`.
- **Integration role:** CI safety net for robustness regressions; enforces termination and records return codes per corpus file.
- **Risks:** Hard-coded error-string rewrite targets a specific wording; portability differences in `sed -i` or libc messages can still leak instability.
- **Study notes:** Good pattern for robustness tests: bounded runtime + forced locale + message normalization.

### [sources/base-system/util-linux/tests/ts/colcrt/underlines](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/underlines)
- **Purpose:** Deterministic matrix of underscore placements to validate underlining/overstrike rendering logic.
- **Important symbols/config:** Cases cover leading, trailing, internal, consecutive, and mixed underscore patterns (`_abc`, `a_b_c`, `___abc`, `abc___`).
- **Dependencies:** Used by [`functional`](/home/sansha/Github/learn_archlinux/sources/base-system/util-linux/tests/ts/colcrt/functional), especially `--no-underlining` and default behavior.
- **Integration role:** Baseline correctness fixture for option-sensitive underline handling.
- **Risks:** Duplicate/near-duplicate patterns can obscure which exact rule regressed unless expected outputs are clearly mapped.
- **Study notes:** Useful to pair each pattern with explicit expected output comments or golden-output labels for faster triage.

