# Research: sources/base-system/zstd/tests/cli-tests/basic/output_dir.sh.stdout.exact

Source group: `group-009610-6357f71264f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/cli-tests/basic/args.sh`
- Purpose: exercises CLI argument validation by passing clearly invalid flags/forms and checking that zstd reports parameter errors.
- Important symbols/configuration: `println` traces each command; no `set -e`, so the script continues across expected failures.
- Dependencies: `zstd` binary; test harness-provided `println`.
- Integration role: driver script paired with `.exit` and `.stderr.glob` expectations for regression coverage of argument parser error paths.
- Risks: relies on stable wording like `Incorrect parameter`; parser/help text changes can break expectations.
- Study notes: invalid cases cover unknown long option, short-option cluster misuse (`-xz`), malformed `--adapt`, malformed `--train-cover`.

### `sources/base-system/zstd/tests/cli-tests/basic/args.sh.exit`
- Purpose: expected process exit code for `args.sh`.
- Important symbols/configuration: single value `1`.
- Dependencies: harness that compares script exit status.
- Integration role: asserts the overall test script ends in failure status after invalid invocations.
- Risks: because `args.sh` runs multiple commands, final status behavior is sensitive to shell flow/order.
- Study notes: useful to verify whether test semantics are “all invalid calls should fail” vs “script should always fail.”

### `sources/base-system/zstd/tests/cli-tests/basic/args.sh.stderr.glob`
- Purpose: expected stderr pattern for `args.sh`.
- Important symbols/configuration: glob/ellipsis matching (`...`), requires `Incorrect parameter: ...`, `Usage: zstd *`, and `Options:`.
- Dependencies: zstd’s help/error formatter.
- Integration role: validates user-facing diagnostics remain present and roughly structured.
- Risks: highly coupled to phrasing and layout; localization/wording updates can cause false failures.
- Study notes: glob form intentionally tolerates surrounding text while pinning core error contract.

### `sources/base-system/zstd/tests/cli-tests/basic/help.sh`
- Purpose: validates help entry points `-h`, `-H`, and `--help`.
- Important symbols/configuration: `set -e` ensures any failing help command aborts test.
- Dependencies: `zstd`; harness `println`.
- Integration role: smoke test for short/full help command paths.
- Risks: none major beyond help-option behavior drift.
- Study notes: explicitly checks both short and long help forms, with full-help aliases expected equivalent.

### `sources/base-system/zstd/tests/cli-tests/basic/help.sh.stdout.glob`
- Purpose: expected stdout for help invocations.
- Important symbols/configuration: exact lead-in for short help; globbed `Advanced options:` presence for full help modes.
- Dependencies: zstd help output content.
- Integration role: locks key user documentation strings in CLI output.
- Risks: text-heavy golden output is brittle to doc edits/reflow.
- Study notes: confirms baseline usage block plus distinction between short help and advanced/full help.

### `sources/base-system/zstd/tests/cli-tests/basic/memlimit.sh`
- Purpose: tests parsing/validation of `--memory=` values, including invalid suffixes, valid suffixes, and overflow boundary.
- Important symbols/configuration: creates temp `file`; uses `die` for assertion failures; explicit cleanup of `file.zst`; tests `K/KB/KiB`, `M/MB/MiB`, `G/GB/GiB`, and `4G` overflow boundary.
- Dependencies: `zstd`, shell utilities (`echo`, `rm`), harness `println`/`die`.
- Integration role: regression coverage for numeric parsing and 32-bit limit checks.
- Risks: assertion logic appears suspicious for “should allow” cases (`cmd && die`) and may indicate intentional failure capture or a script bug; deserves cross-check with harness semantics.
- Study notes: boundary intent is clear: accept up to `3GiB`, reject `4GiB` as overflow.

### `sources/base-system/zstd/tests/cli-tests/basic/memlimit.sh.stderr.exact`
- Purpose: expected stderr transcript for `memlimit.sh`.
- Important symbols/configuration: exact repetition of invalid-suffix error text and overflow error text; also includes many `Should allow ...` lines.
- Dependencies: zstd parser error messages plus `die` output.
- Integration role: strict oracle for error wording and assertion flow.
- Risks: inclusion of `Should allow ...` suggests script/harness behavior may currently encode unexpected failures; this file is high-signal for investigating test correctness.
- Study notes: parser contract explicitly lists allowed suffixes; overflow path says `32-bit unsigned int`.

### `sources/base-system/zstd/tests/cli-tests/basic/memlimit.sh.stdout.exact`
- Purpose: expected stdout command trace for memlimit checks.
- Important symbols/configuration: one `+ zstd --memory=...` line per case.
- Dependencies: `println` output format consistency.
- Integration role: verifies test progression/case coverage order.
- Risks: strict ordering requirement; adding/removing cases requires synchronized updates.
- Study notes: handy checklist of all memory-format variants under test.

### `sources/base-system/zstd/tests/cli-tests/basic/output_dir.sh`
- Purpose: validates empty-string rejection for `--output-dir-mirror` and `--output-dir-flat`.
- Important symbols/configuration: recursive mode `-r *`; `&& die` pattern expects zstd commands to fail.
- Dependencies: `zstd`, harness helpers.
- Integration role: ensures safety/UX guardrail for output directory arguments.
- Risks: `*` expansion may vary with working directory contents, though core option validation should trigger first.
- Study notes: script asserts empty string should be invalid and recommends using `.` instead.

### `sources/base-system/zstd/tests/cli-tests/basic/output_dir.sh.stderr.exact`
- Purpose: exact stderr expectations for empty output-dir cases.
- Important symbols/configuration: identical message twice, one per option variant.
- Dependencies: zstd error text stability.
- Integration role: enforces precise diagnostic for misconfigured output directory.
- Risks: brittle to punctuation/message wording edits.
- Study notes: message includes actionable remediation hint (`'.'`).

### `sources/base-system/zstd/tests/cli-tests/basic/output_dir.sh.stdout.exact`
- Purpose: exact stdout trace for `output_dir.sh`.
- Important symbols/configuration: two traced invocations with explicit `""` argument.
- Dependencies: `println`.
- Integration role: confirms both option forms are exercised.
- Risks: low; mostly ordering/format coupling.
- Study notes: useful for debugging quoting/argument-passing issues.

### `sources/base-system/zstd/tests/cli-tests/basic/version.sh`
- Purpose: smoke-tests version flags `-V` and `--version`.
- Important symbols/configuration: `set -e` guarantees both calls must succeed.
- Dependencies: `zstd`.
- Integration role: validates CLI identity/version reporting remains accessible via both aliases.
- Risks: minimal; mostly output format compatibility with paired golden file.
- Study notes: intentionally quiet script, relying on stdout golden for verification.

### `sources/base-system/zstd/tests/cli-tests/basic/version.sh.stdout.glob`
- Purpose: expected version output pattern.
- Important symbols/configuration: globbed architecture bitness and semantic version (`v1.*.*`), repeated twice.
- Dependencies: zstd banner format.
- Integration role: ensures consistent branding/version banner for both version flags.
- Risks: banner text changes (even cosmetic) will require updates.
- Study notes: confirms both aliases are functionally equivalent in emitted banner.

