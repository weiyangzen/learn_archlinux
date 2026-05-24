# Research: sources/multimedia/libcamera/utils/hooks/post-commit

Source group: `group-025502-1c4e080c4836`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/utils/hooks/post-commit`

- **Purpose**: Runs style checks immediately *after* a commit succeeds, so developers get fast feedback without blocking the commit itself.
- **Important symbols/config**:
  - `./utils/checkstyle.py`: sole action; invoked with no arguments.
  - Installation hint in comments: copy to `.git/hooks/post-commit`.
- **Dependencies**:
  - POSIX shell (`/bin/sh`).
  - Executable `utils/checkstyle.py` at repo-relative path.
  - Assumes hook runs from repository root (or equivalent path layout).
- **Integration role**:
  - Complements stricter gates by encouraging rapid cleanup via `git commit --amend`.
  - Developer-experience hook, not a hard policy gate.
- **Risks / edge cases**:
  - If executed outside expected cwd, relative path may fail.
  - Non-blocking behavior means style violations can still enter history if not amended.
- **Study notes**:
  - This is advisory enforcement; compare with `pre-commit` for blocking behavior.
  - Good example of “soft fail” workflow in Git hooks.

## `sources/multimedia/libcamera/utils/hooks/pre-commit`

- **Purpose**: Enforces style checks *before* commit, blocking commits on style issues.
- **Important symbols/config**:
  - Parent process inspection: `ps -ocommand= -p $PPID | grep -- "--amend"`.
  - Dynamic arg selection:
    - `--amend` when amending.
    - `--staged` otherwise.
  - Final command: `./utils/checkstyle.py $args`.
- **Dependencies**:
  - POSIX shell, `ps`, `grep`.
  - `utils/checkstyle.py` supporting `--amend` / `--staged`.
- **Integration role**:
  - First-line quality gate in local workflow.
  - Encodes different check scopes for normal commit vs amend, likely to reduce false positives and target relevant diffs.
- **Risks / edge cases**:
  - `ps` output format/availability can vary across platforms; amend detection may be brittle.
  - Relative path assumption to `utils/checkstyle.py`.
  - Users can bypass with `git commit -n`, so not a final enforcement layer.
- **Study notes**:
  - Useful pattern: infer Git operation mode and pass mode-aware flags to linters.
  - Should be paired with server/CI checks for non-bypassable policy.

## `sources/multimedia/libcamera/utils/hooks/pre-push`

- **Purpose**: Blocks pushes to `master` and `integration/*` when commit metadata/message policy violations are detected.
- **Important symbols/config**:
  - `z40=000...000`: sentinel for null SHA (branch create/delete semantics).
  - Reads stdin tuples: `<local ref> <local sha> <remote ref> <remote sha>`.
  - Protected refs:
    - `refs/heads/master`
    - `refs/heads/integration/*`
  - Range selection logic:
    - New integration branch: `remotes/$remote_name/master..$local_sha`
    - Existing branch update: `$remote_sha..$local_sha`
    - New `master` push explicitly skipped due to known legacy invalid commits.
  - Per-commit checks:
    1. Reject local changelog marker `^--- *$`.
    2. Require `Signed-off-by` for committer, author, and each `Co-developed-by`.
    3. Require at least one `Reviewed-by` or `Acked-by`.
    4. Reject `Change-Id:`.
- **Dependencies**:
  - Bash (`#!/bin/bash`) and process substitution (`done < <(...)`).
  - Git CLI: `rev-list`, `cat-file`.
  - Core text tools: `grep`, `cut`, `head`, `rev`, `echo`.
- **Integration role**:
  - Strong outbound policy gate before commits reach shared protected branches.
  - Encodes project contribution standards (sign-offs, review tags, message hygiene).
- **Risks / edge cases**:
  - Parsing commit object text with shell/text tools is fragile if formats vary unexpectedly.
  - Check `if [ $errors != 0 ]` uses string operator; works in bash but is stylistically less strict than numeric `-ne`.
  - Iterating `for commit in $(git rev-list ...)` relies on whitespace-safe SHA output (safe in practice).
  - Local hook can be bypassed by not installing it; needs CI/server-side mirror for guaranteed enforcement.
- **Study notes**:
  - Demonstrates branch-sensitive policy scope and null-SHA handling for push events.
  - Captures DCO/review workflow assumptions directly in hook logic; good reference for lightweight governance without full server hooks.

