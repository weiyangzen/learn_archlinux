# Research: sources/base-system/zstd/tests/cli-tests/decompression/pass-through.sh.stderr.exact

Source group: `group-009615-8b271318cd32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/tests/cli-tests/decompression/detectErrors.sh`

**Purpose**
- Negative decompression test: verifies `zstd -t` rejects known-corrupt/invalid inputs.

**Important symbols/config**
- `set -e`: aborts on unexpected non-zero status.
- `GOLDEN_DIR="$ZSTD_REPO_DIR/tests/golden-decompression-errors/"`: relies on harness-provided repo root.
- Loop: `for file in "$GOLDEN_DIR"/*; do ...; done`.
- Assertion pattern: `zstd -t $file && die "should have detected an error"` (success is failure for this test).

**Dependencies**
- CLI binary `zstd` in PATH.
- Harness function `die` (not defined locally).
- Test corpus under `tests/golden-decompression-errors/`.

**Integration role**
- Acts as a guardrail for decompression error detection behavior (no silent acceptance of bad frames/files).

**Risks / edge notes**
- `$file` is unquoted in `zstd -t $file`; paths with spaces/globs could misbehave.
- If golden dir is empty, loop does nothing and test passes vacuously.
- `die` must exist in caller environment.

**Study notes**
- This script encodes “must fail” semantics via shell short-circuit, a common pattern in this test suite.

---

### FILE: `sources/base-system/zstd/tests/cli-tests/decompression/golden.sh`

**Purpose**
- Bulk integrity check over a known-good decompression corpus.

**Important symbols/config**
- `set -e`.
- `GOLDEN_DIR="$ZSTD_REPO_DIR/tests/golden-decompression/"`.
- `zstd -r -t "$GOLDEN_DIR"`: recursive test mode (`-r`) with integrity check (`-t`), no output materialization.

**Dependencies**
- `zstd` CLI.
- Harness environment variable `ZSTD_REPO_DIR`.
- Golden test data tree.

**Integration role**
- Baseline positive test complementing error-detection tests.

**Risks / edge notes**
- Recursive behavior means new files added under the tree automatically affect outcomes.
- Any permission/path issue in corpus can fail the test independently of decompression logic.

**Study notes**
- Minimal script: all behavioral coverage is delegated to corpus content and `zstd -t` implementation.

---

### FILE: `sources/base-system/zstd/tests/cli-tests/decompression/pass-through.sh`

**Purpose**
- Validates pass-through behavior for non-zstd input across `zstd`, `zstdcat`, and symlinked `zcat`/`gzcat`, including enabled and disabled modes.

**Important symbols/config**
- `. "$COMMON/platform.sh"` imports harness helpers/vars.
- Test fixtures created: tiny files `1..4` and plain-text `file`.
- `println "+ passthrough enabled"` / `println "+ passthrough disabled"` delimit phases.
- Enable-path checks:
  - `zstd -dc --pass-through ...` on short/plain files.
  - `zstdcat`, symlinked `zcat`/`gzcat`.
  - Mixed compressed/uncompressed arguments.
  - Legacy implicit pass-through via `-dcf` / `-df` and stdin combinations.
  - Content verification via `$DIFF file pass-through-file`.
- Disable-path checks:
  - Commands expected to fail use `&& die "should fail"`.
  - Final line uses `||:` to neutralize `set -e` after expected failure.

**Dependencies**
- `platform.sh` for `println`, `die`, `DIFF`, `ZSTD_SYMLINK_DIR`.
- `zstd` plus symlink variants under `ZSTD_SYMLINK_DIR`.
- Shell redirection/stdin semantics.

**Integration role**
- Regression coverage for CLI compatibility and UX around non-compressed input handling, including historical behavior.

**Risks / edge notes**
- Relies on exact CLI exit statuses for many cases; platform differences could surface.
- Uses bare filenames in cwd; parallel test execution in same dir could conflict.
- Legacy behavior assertions (`-fc` implications) can break when compatibility defaults change.

**Study notes**
- This is both functional and compatibility testing: current `--pass-through` and legacy implicit pass-through are both exercised.

---

### FILE: `sources/base-system/zstd/tests/cli-tests/decompression/pass-through.sh.stderr.exact`

**Purpose**
- Golden stderr for `pass-through.sh`; anchors expected diagnostics and one compression progress line.

**Important symbols/config**
- Includes repeated `unsupported format` errors for `file` and stdin (`/*stdin*\:` pattern).
- First line shows compression ratio/progress for creating `file.zst`.

**Dependencies**
- Harness comparison mechanism likely requires exact match.
- Error wording/format from `zstd` binary.

**Integration role**
- Detects regressions in error emission paths and CLI message formatting.

**Risks / edge notes**
- Highly brittle to wording/format changes, localization, spacing, or progress-format tweaks.
- Escaped stdin marker suggests regex-like or literal-escaped matching conventions in harness.

**Study notes**
- Confirms disabled pass-through paths fail loudly with `unsupported format`.

---

### FILE: `sources/base-system/zstd/tests/cli-tests/decompression/pass-through.sh.stdout.exact`

**Purpose**
- Golden stdout for `pass-through.sh`; verifies visible data-flow outputs and phase markers.

**Important symbols/config**
- Contains:
  - `+ passthrough enabled` and `+ passthrough disabled`.
  - Expected echoed contents from pass-through operations (`2`, `23`, `234`, repeated `some data`).
- Order reflects command sequence in script.

**Dependencies**
- Deterministic stdout from `zstd`/`zstdcat` and harness `println`.

**Integration role**
- Validates that successful pass-through emits original payloads in expected order.

**Risks / edge notes**
- Exact-output matching is sensitive to newline differences or command output changes.
- Any incidental stdout from tools would break this file.

**Study notes**
- Combined with stderr golden, this file separates data-plane correctness (stdout) from diagnostics/control-plane behavior (stderr).

