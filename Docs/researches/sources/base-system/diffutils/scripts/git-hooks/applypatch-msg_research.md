# Research: sources/base-system/diffutils/scripts/git-hooks/applypatch-msg

Source group: `group-001472-27c0df502241`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/diffutils/scripts/git-hooks/applypatch-msg`
- **Purpose:** `applypatch-msg` hook entrypoint for `git am`/applypatch workflows; validates or rewrites commit message before commit creation.
- **Important symbols/config:**
  - `. git-sh-setup` imports Git hook environment (`$GIT_DIR`, helpers).
  - `test -x "$GIT_DIR/hooks/commit-msg" && exec ...` delegates to `commit-msg` if present/executable.
  - Uses legacy-safe argument forwarding `${1+"$@"}`.
- **Dependencies:** Git shell setup script; optional downstream `commit-msg` hook.
- **Integration role:** Thin adapter so email/applied patches reuse the same message policy as normal commits.
- **Risks:** If `commit-msg` is missing/non-executable, hook becomes a no-op (`:`), so policy enforcement can be bypassed unintentionally.
- **Study notes:** This file is a template; comments indicate it must be renamed to `applypatch-msg` to activate.

### `sources/base-system/diffutils/scripts/git-hooks/commit-msg`
- **Purpose:** Enforces commit message style/quality and interactively asks author to fix violations.
- **Important symbols/config:**
  - Editor resolution: `git var GIT_EDITOR`, fallback to `vi`.
  - Allowed first-line prefixes in `@valid` (`diff`, `diff3`, `cmp`, `sdiff`, `tests`, `doc`, etc.).
  - `bad_first_line` checks: required colon, no trailing period, only approved prefix tokens.
  - Structural checks: second line must be blank; line length max `72` (except after scissors marker match).
  - URL normalization checks:
    - `bugzilla.redhat.com/show_bug.cgi?id=...` -> short form.
    - `debbugs.gnu.org/...` -> `https://bugs.gnu.org/<id>`.
    - lists.gnu.org `/archive/html/` discouraged in favor of `/r/`.
  - Interactive repair loop: `rewrite` inserts commented diagnostic at top, then `re_edit` launches editor.
- **Dependencies:** Perl; Git CLI (`git var`); POSIX shell (`system 'sh', '-c', ...`).
- **Integration role:** Primary policy hook for commit messages; also reused by `applypatch-msg` wrapper for mail-based patch ingestion.
- **Risks:**
  - Strict prefix whitelist can reject valid new subsystem names until maintained.
  - Interactive-only recovery (`-t STDOUT` check): non-TTY environments fail immediately.
  - Shell-invoked editor command uses string interpolation; unusual editor config could behave unexpectedly.
- **Study notes:** Script intentionally does **not** strip comment/blank lines itself, trusting Git’s cleanup behavior to avoid mismatches.

### `sources/base-system/diffutils/scripts/git-hooks/pre-applypatch`
- **Purpose:** `pre-applypatch` hook entrypoint for validating staged content during applypatch flows.
- **Important symbols/config:**
  - `. git-sh-setup` for Git hook context.
  - Delegates to `$GIT_DIR/hooks/pre-commit` when executable.
- **Dependencies:** Git shell setup; optional `pre-commit` hook.
- **Integration role:** Ensures `git am` commits can reuse pre-commit content checks.
- **Risks:** Silent pass-through when `pre-commit` is absent/non-executable.
- **Study notes:** Another template; must be renamed to `pre-applypatch` to activate.

### `sources/base-system/diffutils/scripts/git-hooks/pre-commit`
- **Purpose:** Validates staged content before `git commit`.
- **Important symbols/config:**
  - `against` target:
    - `HEAD` for normal commits.
    - Empty-tree object `4b825dc...` for initial commit.
  - `allownonascii=$(git config hooks.allownonascii)` toggle.
  - Non-ASCII filename check on newly added files (`git diff --cached --name-only --diff-filter=A -z ... | tr -d '[ -~]\0' | wc -c`).
  - Final gate: `git diff-index --check --cached $against --` to fail on whitespace errors.
- **Dependencies:** Git CLI (`rev-parse`, `diff`, `diff-index`, `config`), `tr`, `wc`, POSIX shell.
- **Integration role:** Content-level hygiene hook; also indirectly used by `pre-applypatch`.
- **Risks:**
  - Default ASCII-only policy may block legitimate i18n filenames unless explicitly opted out.
  - Whitespace check is strict and can interrupt fast patch application workflows.
- **Study notes:** Output is redirected to stderr (`exec 1>&2`) so failures remain visible in commit tooling.

