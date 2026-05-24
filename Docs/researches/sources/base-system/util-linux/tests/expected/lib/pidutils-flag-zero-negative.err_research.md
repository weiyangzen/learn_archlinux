# Research: sources/base-system/util-linux/tests/expected/lib/pidutils-flag-zero-negative.err

Source group: `group-009336-777067137d64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/lib/pidutils-flag-negative`
- **Purpose**: Golden stdout for PID parser tests when a “negative PID allowed” flag is enabled.
- **Important symbols/config**: Shows accepted outputs for `PID: 1`, `PID: -2147`, `PID: 2147`, and parsed `inode: 122` from `1:122`-style input.
- **Dependencies**: Coupled to `test_parsepid` output formatting and to parser flag semantics for signed PID acceptance.
- **Integration role**: Regression oracle ensuring negative numeric PID values are treated as valid under this flag mode.
- **Risks**: Exact line ordering/format is strict; small message-format changes will fail tests even if behavior is correct.
- **Study notes**: Compare with `flag-unset` and `flag-zero-negative` to map which flags gate negative acceptance.

### FILE: `sources/base-system/util-linux/tests/expected/lib/pidutils-flag-negative.err`
- **Purpose**: Golden stderr for invalid inputs under “negative allowed” mode.
- **Important symbols/config**: Error tags `EINVAL` vs `ERANGE` are behavior-defining. Invalid forms include malformed `1:`, invalid inode ranges (`1:0`, `1:-122`), and zero PID (`0`) still rejected.
- **Dependencies**: `errno` mapping in parse routine and stable `test_parsepid` error string template.
- **Integration role**: Verifies distinction between syntax errors and range/semantic failures.
- **Risks**: Platform/message drift in errno naming or parser normalization can cause false negatives.
- **Study notes**: Useful for reverse-engineering parser contract for `pid[:inode]` grammar.

### FILE: `sources/base-system/util-linux/tests/expected/lib/pidutils-flag-unset`
- **Purpose**: Golden stdout when special flags are not set.
- **Important symbols/config**: Accepts only positive PID examples (`1`, `2147`) and valid `1:122` inode pair.
- **Dependencies**: Default parser mode in `test_parsepid`.
- **Integration role**: Baseline behavior reference for stricter parsing.
- **Risks**: If defaults change (e.g., allow zero/negative by default), this file becomes stale quickly.
- **Study notes**: Treat as control case for all flag-variant comparisons.

### FILE: `sources/base-system/util-linux/tests/expected/lib/pidutils-flag-unset.err`
- **Purpose**: Golden stderr for default parser mode.
- **Important symbols/config**: Negative PID forms (`-2147`, `-1:122`) rejected with `ERANGE`; malformed/inode-invalid forms still split across `EINVAL`/`ERANGE`.
- **Dependencies**: Same parser + errno semantics.
- **Integration role**: Ensures strict default rejection of negative and zero values.
- **Risks**: Semantics of `ERANGE` vs `EINVAL` for negative inputs may be implementation-sensitive.
- **Study notes**: Confirms that “unset” mode is range-strict, not syntax-only strict.

### FILE: `sources/base-system/util-linux/tests/expected/lib/pidutils-flag-zero`
- **Purpose**: Golden stdout when zero PID is explicitly allowed.
- **Important symbols/config**: Includes `PID: 0` in addition to positive and inode case.
- **Dependencies**: Zero-allow flag behavior in PID parser.
- **Integration role**: Regression guard for special-case zero handling.
- **Risks**: Zero has process-group/system semantics in Unix contexts; parser policy changes are likely.
- **Study notes**: Cross-check with `.err` to confirm which zero-related forms remain invalid (`1:0` still invalid inode).

### FILE: `sources/base-system/util-linux/tests/expected/lib/pidutils-flag-zero-negative`
- **Purpose**: Golden stdout for combined “zero + negative allowed” mode.
- **Important symbols/config**: Accepts `PID: -1443`, `PID: -2147`, `PID: 2147`, and `PID: 0`; keeps `inode: 122` case valid.
- **Dependencies**: Combined flag logic (interaction path, not just independent checks).
- **Integration role**: Validates flag composition and prevents regressions where one flag masks another.
- **Risks**: Multi-flag branches are common bug points (precedence/order issues).
- **Study notes**: Best file to inspect for full acceptance envelope.

### FILE: `sources/base-system/util-linux/tests/expected/lib/pidutils-flag-zero-negative.err`
- **Purpose**: Golden stderr under combined permissive mode.
- **Important symbols/config**: Fewer failures than other modes; remaining failures are malformed token (`1:`), invalid inode ranges (`1:0`, `1:-122`), and `-1:122` as `EINVAL`.
- **Dependencies**: Parser grammar + inode validation independent of PID sign/zero permissiveness.
- **Integration role**: Confirms permissive PID flags do not relax inode grammar/range constraints.
- **Risks**: Error-classification changes can break tests despite equivalent rejection behavior.
- **Study notes**: Indicates PID and inode validation paths are separable.

### FILE: `sources/base-system/util-linux/tests/expected/lib/pidutils-flag-zero.err`
- **Purpose**: Golden stderr when zero allowed but negative disallowed.
- **Important symbols/config**: `-2147` and `-1:122` rejected (`ERANGE`), while `1:0` and `1:-122` remain range errors.
- **Dependencies**: Zero-only flag branch.
- **Integration role**: Ensures enabling zero does not accidentally admit negative PIDs.
- **Risks**: Edge interaction between sign parsing and zero special-casing.
- **Study notes**: Compare directly with `flag-zero-negative.err` to isolate negative-policy differences.

### FILE: `sources/base-system/util-linux/tests/expected/lib/procfs-one-process`
- **Purpose**: Golden output for procfs reader handling one/multiple mocked processes with tricky command names.
- **Important symbols/config**: Fields shown per PID-like entry: `UID`, `CMDLINE`, `COMM`; includes embedded newlines and `)` in names (`'./foo\nbar'`, `'./foo )bar'`).
- **Dependencies**: `test_procfs` parser/formatter and procfs tokenization rules (`comm` field edge cases).
- **Integration role**: Regression coverage for robust parsing of process metadata with special characters/newlines.
- **Risks**: Newline-containing values are brittle in text-based assertions; formatting changes can cascade.
- **Study notes**: Highlights classic `/proc/[pid]/stat` and cmdline parsing pitfalls around delimiters and escaping.

### FILE: `sources/base-system/util-linux/tests/expected/lib/procfs-stat-nth`
- **Purpose**: Golden stdout for reading selected “nth” numeric stat fields from procfs-like data.
- **Important symbols/config**: Pattern `N: kth value`; successful reads for `1th` and `4th` across entries 1..3.
- **Dependencies**: `test_procfs` nth-field extraction logic and expected indexing convention.
- **Integration role**: Validates correct indexing and extraction of stat numbers from parsed process records.
- **Risks**: “nth” indexing off-by-one regressions are likely; odd “1th/4th” wording implies hardcoded format string.
- **Study notes**: Pair with `.err` to infer unsupported/invalid indices.

### FILE: `sources/base-system/util-linux/tests/expected/lib/procfs-stat-nth.err`
- **Purpose**: Golden stderr for failed nth-field reads.
- **Important symbols/config**: Failures for `2th` and `3th` report `Invalid argument`.
- **Dependencies**: Error handling path in stat-field accessor and `errno` propagation.
- **Integration role**: Confirms failure behavior/signaling when requesting disallowed/unavailable nth numbers.
- **Risks**: If parser starts tolerating these positions, this negative test will fail and may need redesign.
- **Study notes**: Suggests sparse-access contract (some ordinal requests intentionally invalid in fixture/parser context).

