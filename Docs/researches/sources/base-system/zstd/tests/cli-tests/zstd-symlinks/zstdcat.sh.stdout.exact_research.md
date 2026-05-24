# Research: sources/base-system/zstd/tests/cli-tests/zstd-symlinks/zstdcat.sh.stdout.exact

Source group: `group-009622-843cc4a89c27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/tests/cli-tests/zstd-symlinks/setup`

**Purpose**
- Prepares fixture inputs for the `zstd-symlinks` CLI test scenario.
- Creates two plaintext files and compresses them so downstream tests can validate `zstdcat` symlink behavior.

**Important symbols / configuration**
- `#!/bin/sh` + `set -e`: POSIX shell; fail fast on any command error.
- `println "hello" > hello`, `println "world" > world`: writes deterministic test content.
- `zstd hello world`: generates `hello.zst` and `world.zst` from inputs.

**Dependencies**
- Shell environment with a `println` helper available (likely from test harness context, not standard POSIX utility).
- `zstd` executable in `PATH`.

**Integration role**
- Acts as setup stage for `zstdcat.sh`; the latter expects `hello`, `world`, `hello.zst`, and `world.zst` to exist.

**Risks**
- If `println` is not provided by the harness/environment, setup fails immediately.
- Relies on `zstd` default output naming and behavior.

**Study notes**
- Confirms test is deliberately minimal and deterministic; no cleanup logic here, so isolation is likely handled by outer test runner.

---

### FILE: `sources/base-system/zstd/tests/cli-tests/zstd-symlinks/zstdcat.sh`

**Purpose**
- Verifies that `zstdcat` symlink invocation correctly behaves like decompression-to-stdout mode.
- Tests both installed `zstdcat` command and a locally created symlink named `zstdcat` pointing to `zstd`.

**Important symbols / configuration**
- `set -e`: any failed invocation aborts the test.
- Invocation matrix:
  - `zstdcat hello.zst`
  - `zstdcat hello.zst world`
  - `zstdcat hello world.zst`
  - `zstdcat hello.zst world.zst`
- Local symlink check:
  - `ln -s $(which zstd) ./zstdcat`
  - `./zstdcat hello.zst`

**Dependencies**
- `zstdcat` available in `PATH` (first half of test).
- `which` command and `zstd` in `PATH`.
- Prepared fixture files from `setup`.

**Integration role**
- Core behavior test within CLI symlink suite: ensures executable-name dispatch (`argv[0]`-based mode selection) works for both packaged and ad-hoc symlinks.

**Risks**
- `which` is not strictly portable and can vary across environments.
- `ln -s ... ./zstdcat` can fail if `./zstdcat` already exists.
- Mixed compressed/uncompressed arguments assume specific tool semantics; behavior changes could break expected output ordering.

**Study notes**
- This test checks concatenated multi-input output ordering, not just single-file decode success.
- Useful for catching regressions in symlink name detection logic.

---

### FILE: `sources/base-system/zstd/tests/cli-tests/zstd-symlinks/zstdcat.sh.stdout.exact`

**Purpose**
- Exact golden output for `zstdcat.sh`, used by harness for strict stdout comparison.

**Important symbols / configuration**
- Contains 8 lines:
  - `hello`
  - `hello`
  - `world`
  - `hello`
  - `world`
  - `hello`
  - `world`
  - `hello`

**Dependencies**
- Depends on stable output ordering and newline behavior from `zstdcat.sh` commands.

**Integration role**
- Oracle file for pass/fail decision in CLI test framework (`.stdout.exact` convention indicates exact-match assertion).

**Risks**
- Any change in output formatting/order (including newline handling) causes test failure.
- Sensitive to platform/tool differences if command behavior diverges.

**Study notes**
- Sequence maps directly to each command in `zstdcat.sh`, including the final local-symlink invocation output.

