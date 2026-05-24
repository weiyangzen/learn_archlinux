# Research: sources/base-system/zstd/tests/cli-tests/cltools/zstdless.sh.stderr.exact

Source group: `group-009612-fc9c94500494`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/cli-tests/cltools/setup`
- **Purpose:** Test fixture setup for `cltools` CLI tests.
- **Important symbols/config:** `set -e`; creates `file` with `1234`; compresses it via `zstd file` to produce `file.zst`.
- **Dependencies:** `sh`, `echo`, `zstd` executable in `PATH`.
- **Integration role:** Shared precondition for later tests (`zstdgrep.sh`, `zstdless.sh`) that read both plain and compressed inputs.
- **Risks:** Assumes write permission in working dir and deterministic `zstd` behavior; failures abort immediately due to `set -e`.
- **Study notes:** This file defines the canonical tiny corpus (`1234`) used by output golden files.

### `sources/base-system/zstd/tests/cli-tests/cltools/zstdgrep.sh`
- **Purpose:** Validates `zstdgrep` on valid and missing inputs.
- **Important symbols/config:** `set -e`; `println` markers (`+ good path`, `+ bad path`); calls `zstdgrep "1234" file file.zst` then `zstdgrep "1234" bad.zst`.
- **Dependencies:** Test harness-provided `println`; `zstdgrep`; fixture files from `setup`.
- **Integration role:** Produces stdout/stderr/exit behavior checked by companion golden files.
- **Risks:** Relies on exact missing-file handling and exit semantics of `zstdgrep` (including GNU grep-compatible status behavior).
- **Study notes:** Script is designed to reach the failing case after proving normal behavior on both uncompressed and compressed input.

### `sources/base-system/zstd/tests/cli-tests/cltools/zstdgrep.sh.exit`
- **Purpose:** Declares expected process exit code for `zstdgrep.sh`.
- **Important symbols/config:** Single value `1`.
- **Dependencies:** Test harness convention mapping `.exit` files to expected status.
- **Integration role:** Confirms missing-input phase causes non-zero termination.
- **Risks:** Could drift if tool changes to tolerate missing files with zero exit.
- **Study notes:** Pairs with `set -e` in script: first non-zero command terminates script as expected.

### `sources/base-system/zstd/tests/cli-tests/cltools/zstdgrep.sh.stderr.exact`
- **Purpose:** Golden stderr for `zstdgrep.sh`.
- **Important symbols/config:** Exact text: `zstd: can't stat bad.zst ... -- ignored`.
- **Dependencies:** Stable stderr wording from zstd tooling.
- **Integration role:** Ensures error path emits the precise missing-file diagnostic.
- **Risks:** Fragile across localization, platform wording, or upstream message text changes.
- **Study notes:** Uses `.exact`, so whitespace/message suffix differences will fail test.

### `sources/base-system/zstd/tests/cli-tests/cltools/zstdgrep.sh.stdout.glob`
- **Purpose:** Golden stdout for `zstdgrep.sh`.
- **Important symbols/config:** Expected marker lines and match lines:
  - `file:1234`
  - `file.zst:1234`
- **Dependencies:** Harness glob-matching mode for stdout.
- **Integration role:** Verifies both plain and compressed inputs are searched correctly before bad-path step.
- **Risks:** Formatting changes (prefixes/order) may break expectations.
- **Study notes:** The `+ bad path` marker appears with no following match output, consistent with failure branch.

### `sources/base-system/zstd/tests/cli-tests/cltools/zstdless.sh`
- **Purpose:** Validates `zstdless` content display, option pass-through, and missing-file behavior.
- **Important symbols/config:** `set -e`; markers; runs:
  - `zstdless file.zst`
  - `zstdless -N file.zst` (comment notes pass-through to `less`)
  - `zstdless bad.zst >&2`
- **Dependencies:** `zstdless`, `less` behavior in non-interactive test harness, fixture from `setup`, `println`.
- **Integration role:** Exercises wrapper behavior (decompress + pager) and argument forwarding.
- **Risks:** Pager behavior can vary by environment/TTY; option effects may differ when piped.
- **Study notes:** Redirection `>&2` keeps stdout golden clean while still asserting error messages via stderr golden.

### `sources/base-system/zstd/tests/cli-tests/cltools/zstdless.sh.stderr.exact`
- **Purpose:** Golden stderr for `zstdless.sh` bad-path case.
- **Important symbols/config:** Two expected lines:
  - zstd missing-file warning
  - `bad.zst: No such file or directory`
- **Dependencies:** Exact diagnostic text from both zstd layer and pager/toolchain layer.
- **Integration role:** Confirms error propagation from decompression wrapper and downstream command.
- **Risks:** Highly sensitive to platform-specific wording and localization.
- **Study notes:** Presence of two-layer errors helps confirm both stages were invoked.

### `sources/base-system/zstd/tests/cli-tests/cltools/zstdless.sh.stdout.glob`
- **Purpose:** Golden stdout for `zstdless.sh`.
- **Important symbols/config:** Marker lines plus `1234` output for both normal and `-N` runs.
- **Dependencies:** Harness glob compare; deterministic pager output in test mode.
- **Integration role:** Verifies payload is correctly displayed and option forwarding does not break decompression.
- **Risks:** Output differences if pager injects formatting/line-number artifacts in some environments.
- **Study notes:** Confirms functional equivalence of default and `-N` run in this non-interactive test context.

