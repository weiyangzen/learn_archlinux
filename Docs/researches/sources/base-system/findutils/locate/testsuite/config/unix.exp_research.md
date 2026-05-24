# Research: sources/base-system/findutils/locate/testsuite/config/unix.exp

Source group: `group-002089-82d8c7c4eb04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/findutils/locate/testsuite/config/unix.exp`

**Purpose**
- DejaGNU test harness support for `locate`/`updatedb` tests on Unix-like systems.
- Prepares test environment, resolves local-built binaries, runs common test flows, compares outputs, and handles cleanup/version reporting.

**Important Symbols / Configuration**
- `normalize_dir dir`: normalizes paths (prefers `file normalize`, falls back to `cd && /bin/pwd`).
- Environment setup:
  - `env{find}` / `env(find)`: points scripts to in-tree `find`.
  - `env(LIBEXECDIR)`: points to local helper commands.
  - `env(PRUNEFS) ""`: disables filesystem pruning during tests.
- Global binary paths: `UPDATEDB`, `FRCODE`, `LOCATE`, `FIND` via `findfile`.
- Optional flags: `UPDATEDBFLAGS`, `LOCATEFLAGS` default to empty.
- Main procedures:
  - `locate_version`, `updatedb_version`: print first `--version` line.
  - `locate_textonly`: text -> `frcode` DB -> `locate` output match check.
  - `locate_roundtrip`: newline-terminated roundtrip invariant check.
  - `locate_start`: end-to-end `updatedb` then `locate`, optional hook/input files, compare with `.xo`.
  - `locate_from_db`: run `locate` against fixture DB, compare with `.xo`.
  - `locate_exit`: cleanup temp artifacts.

**Dependencies**
- DejaGNU/Tcl APIs: `findfile`, `transform`, `which`, `send_log`, `pass`, `fail`, `warning`, `clone_output`.
- External tools/paths: `/bin/sh`, `/bin/pwd`, `sed`, `cmp`, `rm`, `/dev/null`.
- Built artifacts expected in tree: `updatedb`, `frcode`, `locate`, `find`.

**Integration Role**
- Acts as shared Unix test config (`unix.exp`) loaded by locate tests.
- Standardizes binary discovery and command execution so individual `.exp` tests can call helper procs instead of duplicating orchestration logic.

**Risks / Fragility**
- Portability assumptions: hardcoded `/bin/*` tools and `/dev/null`.
- Command construction via string + `catch "exec ..."` and `eval` (`between_hook`) is fragile and injection-prone (acceptable for controlled tests, but still a risk).
- `updatedb` is required to be completely silent; benign warnings/output can cause false failures.
- Likely typo: `listfle` in `catch { file delete -force $listfle }` (intended `listfile`), so pre-delete may not target expected file.

**Study Notes**
- Test flow is DB-centric: path list text -> `frcode` -> `locate.db` -> `locate -d`.
- `.xo` file convention: if present, strict `cmp` expected output; if absent, output must be empty.
- “fail_good” behavior (`passfail` starting with `f`) flips expected failure handling mainly for `locate` exit behavior.

