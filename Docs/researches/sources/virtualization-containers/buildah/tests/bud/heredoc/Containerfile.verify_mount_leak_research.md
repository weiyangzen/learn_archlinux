# Research: sources/virtualization-containers/buildah/tests/bud/heredoc/Containerfile.verify_mount_leak

Source group: `group-027404-db7b21b35cd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/tests/bud/heredoc/Containerfile`

- **Purpose**: End-to-end test fixture for Buildah `bud` heredoc support across `RUN`, `ADD`, and `COPY`, including multiple heredocs, FD wiring, and inline file creation.
- **Important symbols/configuration**:
  - `RUN <<EOF ... EOF`: basic heredoc command execution.
  - `ADD <<EOF /index.html`: heredoc as inline build context content for `ADD`.
  - `COPY <<robots.txt <<humans.txt /test/`: multiple named heredocs as sources to `COPY`.
  - Complex FD cases:
    - `RUN cat /proc/self/fd/5 /proc/self/fd/6 5<<FILE1 6<<FILE2 > test6.txt`
    - `RUN 5<<file ... 6<<FILE | ... 6<<File > test7.txt`
    - `RUN <<FILE1 cat > test8.1 && <<FILE2 cat > test8.2`
- **Dependencies**:
  - Base image: `alpine`.
  - Shell/Unix tooling expected in image: `sh`, `echo`, `cat`, redirection, `/proc/self/fd/*`.
  - Buildah parser/executor behavior for Dockerfile heredoc syntax.
- **Integration role**:
  - Serves as parser+runtime regression coverage for heredoc semantics in `bud`.
  - Verifies content propagation to files and command stdin/FDs via later `cat` checks.
- **Risks / fragility**:
  - Relies on shell parsing details and FD ordering; subtle engine/runtime changes can break expectations.
  - Uses `/proc/self/fd/*`; behavior can vary if runtime/sandboxing changes.
  - Output-text-sensitive; whitespace/newline handling regressions are likely failure points.
- **Study notes**:
  - Compare how unnamed `<<EOF` vs named delimiters (`<<FILE1`) are tokenized and mapped.
  - Trace command-line heredoc placement around pipes/`&&` to understand evaluation order.
  - Treat this file as the primary heredoc behavior matrix for this test area.

## `sources/virtualization-containers/buildah/tests/bud/heredoc/Containerfile.bash_file`

- **Purpose**: Tests heredoc script-body handling and tab-stripping behavior with `<<EOF` vs `<<-EOF`.
- **Important symbols/configuration**:
  - `RUN <<EOF` with inline `#!/bin/sh` and multi-line `echo` into `test9.txt`.
  - `RUN <<-EOF` variant writing `test10.txt` (dash form strips leading tabs in heredoc body).
- **Dependencies**:
  - Base image: `busybox`.
  - Busybox shell support for heredoc execution and file writes.
- **Integration role**:
  - Validates that Buildah passes heredoc content correctly to shell, including indentation-sensitive mode.
- **Risks / fragility**:
  - Whitespace/tab handling is easy to regress and hard to spot without exact-output assertions.
  - Shebang inside heredoc may be interpreted as content rather than executable script depending on runner path.
- **Study notes**:
  - Focus on resulting file bytes/newlines/tabs between `test9.txt` and `test10.txt`.
  - Confirm whether parser normalizes indentation before handing to runtime.

## `sources/virtualization-containers/buildah/tests/bud/heredoc/Containerfile.she_bang`

- **Purpose**: Verifies heredoc shebang dispatch to a non-default interpreter (`rev`) during `RUN`.
- **Important symbols/configuration**:
  - `RUN <<EOF` body starts with `#!/usr/bin/env rev`, followed by reversed text lines.
- **Dependencies**:
  - Base image: `alpine`.
  - Availability of `/usr/bin/env` and `rev` in image/path at build time.
- **Integration role**:
  - Ensures heredoc content can be treated as script with interpreter chosen by shebang, not only `/bin/sh`.
- **Risks / fragility**:
  - If `rev` is missing in the base image, test fails for environment reasons rather than parser logic.
  - Shebang handling path differs across runtimes; may expose platform-specific behavior.
- **Study notes**:
  - Good probe for “execute-as-script” semantics versus “pipe-to-shell” semantics in Buildah `RUN`.
  - Check companion expected-output assertions elsewhere in test harness.

## `sources/virtualization-containers/buildah/tests/bud/heredoc/Containerfile.verify_mount_leak`

- **Purpose**: Negative/cleanup test to confirm heredoc backing mounts (e.g., `/dev/pipes`) persist during a `RUN` step but are removed afterward.
- **Important symbols/configuration**:
  - First heredoc `RUN` creates `test.txt` and executes `ls -a /dev/pipes/` (must succeed in-step).
  - Later `RUN ls -a /dev/pipes` comment indicates expected failure after step boundary.
- **Dependencies**:
  - Base image: `alpine`.
  - Runtime implementation exposing heredoc transport via `/dev/pipes`.
- **Integration role**:
  - Security/isolation regression guard: checks ephemeral mount lifecycle and leak prevention across layers/steps.
- **Risks / fragility**:
  - Depends on implementation detail (`/dev/pipes` path); backend refactors may require test updates.
  - Failure expectation in final `RUN` is intentional; harness must assert non-zero correctly.
- **Study notes**:
  - This is primarily a lifecycle cleanup contract test, not just functional heredoc output validation.
  - Pair with runtime/mount management code when investigating leaks or stuck tmp mounts.

