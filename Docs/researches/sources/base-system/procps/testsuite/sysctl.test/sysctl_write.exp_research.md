# Research: sources/base-system/procps/testsuite/sysctl.test/sysctl_write.exp

Source group: `group-004406-267ae1f8c4b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/testsuite/sysctl.test/sysctl_read.exp`

**Purpose**
- DejaGNU/Expect read-path tests for `procps` `sysctl` CLI behavior, including usage output, key parsing, output formatting, path safety, and permission-error handling.

**Important symbols / configuration**
- `set sysctl ${topdir}src/sysctl`: test target binary path from harness root.
- `set hostname [ exec cat "/proc/sys/kernel/hostname" ]`: runtime ground truth for assertions.
- Key test cases:
  - no args => usage text
  - `kernel/hostname` vs `kernel.hostname` equivalence
  - `-n` (suppress key), `-N` (suppress value)
  - traversal input `/../../etc/passwd` rejected with `/proc/sys` boundary error
- Privilege branch:
  - root (`id -u == 0`) marks recursive-permission test unsupported.
  - non-root + existing `/proc/sys/net/ipv6`: expects permission-denied messages and exit code `1`.

**Dependencies**
- Linux `/proc/sys/*` interface and kernel keys (`kernel.hostname`, `net.ipv6`).
- DejaGNU/Expect helpers: `spawn`, `expect_pass`, `expect eof`, `expect_spawn_retval`, `unsupported`.
- External `id`, `cat`, Tcl file checks.

**Integration role**
- Validates read-only safety/UX contract of `src/sysctl` in CI.
- Protects against regressions in delimiter parsing, output modes, and path traversal defenses.

**Risks**
- Environment-sensitive: message text, permissions, and IPv6 sysctl tree availability can vary.
- Regex tied to exact stderr wording; upstream wording tweaks may cause false failures.
- Root/non-root branching may hide failures if CI always runs as root.

**Study notes**
- Compare against `sysctl` option semantics in `src/sysctl` implementation (`-n`, `-N`, recursion behavior).
- Check where `expect_pass` is defined to confirm whether it matches stdout/stderr jointly.
- Review exit-code policy consistency: ordinary read failures vs recursive permission-denied paths.

---

## `sources/base-system/procps/testsuite/sysctl.test/sysctl_write.exp`

**Purpose**
- DejaGNU/Expect write-path tests (mostly `--dry-run`) for `sysctl` command-line and file-based assignment flows, plus permission and path-safety error handling.

**Important symbols / configuration**
- `set sysctl ${topdir}src/sysctl`.
- Write tests:
  - CLI assignment with dot key and slash key forms.
  - `--dry-run -f` config ingestion from:
    - `${topdir}testsuite/sysctl_glob_test.conf`
    - `${topdir}testsuite/sysctl_slash_test.conf`
- Permission tests on `/proc/sys/kernel/hostname`:
  - If writable => marked unsupported (test expects non-writable context).
  - `-q kernel.hostname=...` expects permission denied + exit `1`.
  - `-q -- -kernel.hostname=...` expects “ignoring” + exit `0` (leading `-` key-ignore behavior).
- Traversal-like write path `/../../../etc=1` must be rejected as outside `/proc/sys`.

**Dependencies**
- Same test harness primitives (`spawn`, `expect_pass`, `expect_spawn_retval`, `unsupported`).
- Presence of referenced conf files under `testsuite/`.
- Runtime `/proc/sys/kernel/hostname` permissions.

**Integration role**
- Verifies write parser and error semantics without mutating system state (`--dry-run`).
- Confirms config-file input path and slash/dot normalization behavior.
- Guards security boundary checks for write targets.

**Risks**
- Mixed reliance on real permission state can make outcomes host-dependent.
- Regex expects specific diagnostics and ordering for multi-key config output.
- Ignore-on-failure behavior (`-key`) is subtle and could drift without broad coverage.

**Study notes**
- Inspect parser logic for `--` and `-<key>=<value>` handling to understand ignore semantics.
- Trace how `--dry-run` shares code paths with real writes (coverage quality).
- Correlate with read tests to ensure consistent path canonicalization and delimiter normalization.

