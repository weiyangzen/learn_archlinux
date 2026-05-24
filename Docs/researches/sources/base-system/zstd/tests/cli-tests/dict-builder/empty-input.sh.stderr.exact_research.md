# Research: sources/base-system/zstd/tests/cli-tests/dict-builder/empty-input.sh.stderr.exact

Source group: `group-009617-e3d9d6a7bf13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/zstd/tests/cli-tests/dict-builder/empty-input.sh`

- **Purpose**: Regression test for dictionary training with a mixed sample set that includes an empty file; expected to succeed without error output beyond command echo.
- **Important symbols/config**:
  - `set -e`: fail fast on any command error during setup.
  - `for i in $(seq 50); do datagen -s$i > file$i; done`: generates 50 non-empty sample files.
  - `touch empty`: adds a zero-byte sample.
  - `set -v`: shell echoes executed commands to stderr/stdout stream used by harness capture.
  - `zstd -q --train empty file*`: quiet dictionary training run over all samples.
- **Dependencies**:
  - `sh`, `seq`, `touch`.
  - `datagen` test utility (from zstd test tooling).
  - `zstd` CLI with `--train`.
- **Integration role**: Input/setup script paired with `.stderr.exact` golden output to verify handling of empty inputs in dict-builder CLI tests.
- **Risks**:
  - Relies on shell glob (`file*`) and local test dir cleanliness.
  - Assumes `datagen` is available in test environment.
  - `set -v` output format differences across shells can affect strict stderr matching in some environments.
- **Study notes**: Key behavior under test is “empty sample allowed when overall sample count/quality is sufficient.”

## FILE: `sources/base-system/zstd/tests/cli-tests/dict-builder/empty-input.sh.stderr.exact`

- **Purpose**: Exact expected stderr transcript for `empty-input.sh`.
- **Important symbols/config**:
  - Contains only:
    - `zstd -q --train empty file*`
  - This corresponds to `set -v` command echo, not an error message.
- **Dependencies**: Consumed by CLI test harness matcher for exact stderr comparison.
- **Integration role**: Confirms no warnings/errors are emitted by `zstd --train` in the empty-input mixed-sample case.
- **Risks**:
  - Exact-match files are brittle to CLI/log formatting changes.
- **Study notes**: Absence of warning/error text is the assertion.

## FILE: `sources/base-system/zstd/tests/cli-tests/dict-builder/no-inputs.sh`

- **Purpose**: Negative test for invoking dictionary training with no samples.
- **Important symbols/config**:
  - `set -v`: command echo is expected in stderr golden.
  - `zstd --train`: intentionally invalid usage (no input files).
- **Dependencies**:
  - `sh`, `zstd` CLI.
- **Integration role**: Drives failure path validated by paired `.exit` and `.stderr.exact` fixtures.
- **Risks**:
  - Diagnostic wording may vary between zstd versions, affecting exact stderr test.
- **Study notes**: Complements positive tests by pinning expected user guidance/error behavior for missing samples.

## FILE: `sources/base-system/zstd/tests/cli-tests/dict-builder/no-inputs.sh.exit`

- **Purpose**: Expected process exit status for `no-inputs.sh`.
- **Important symbols/config**:
  - `14` maps to zstd’s “nb of samples too low” failure in this scenario.
- **Dependencies**: Used by harness to assert non-zero failure code.
- **Integration role**: Ensures semantic error classification is stable, not just message text.
- **Risks**:
  - Exit code contract changes in zstd would break this test even if behavior is otherwise acceptable.
- **Study notes**: Exit-code fixture strengthens coverage beyond stderr matching.

## FILE: `sources/base-system/zstd/tests/cli-tests/dict-builder/no-inputs.sh.stderr.exact`

- **Purpose**: Exact expected stderr for no-input training invocation.
- **Important symbols/config**:
  - Captures command echo plus warning/help lines and terminal error:
    - warning about too few samples,
    - guidance on one-file-per-sample / `--split=#`,
    - `Error 14 : nb of samples too low`.
- **Dependencies**: Harness exact stderr comparator.
- **Integration role**: Verifies user-facing diagnostics remain explicit and actionable for this failure mode.
- **Risks**:
  - High brittleness to punctuation/spacing/message copy edits.
- **Study notes**: Encodes both UX expectations (guidance text) and error identity (`14`).

