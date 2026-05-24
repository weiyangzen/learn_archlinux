# Research: sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/data/grpunconv.err

Source group: `group-005057-f41e9454e5c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/10_grpunconv_error_gshadow_locked/data/grpunconv.err`

**Purpose**
- Captures expected stderr output for a failure-path test of `grpunconv` when `/etc/gshadow` is already locked.
- Acts as a golden/error fixture to verify exact user-facing diagnostics.

**Important symbols / configuration**
- Lock target paths in messages:
  - `/etc/gshadow.lock`
  - `/etc/gshadow`
- Error semantics encoded in text:
  - Existing lock file has no PID.
  - Lock acquisition fails and suggests retry later.
- Prefix `grpunconv:` indicates command-specific diagnostic format that tests likely assert literally.

**Dependencies**
- Implicit dependency on the `grpunconv` binary’s stderr wording and lock-handling behavior.
- Test harness likely compares this file against captured stderr output (string match or near-exact diff).

**Integration role**
- This fixture belongs to test case `10_grpunconv_error_gshadow_locked`, so it validates robustness around lock-file edge cases in `shadow` convtools tests.
- Helps prevent regressions in error reporting and lock failure handling.

**Risks**
- Brittle to upstream message wording/punctuation/path changes; even minor text edits can fail tests.
- Environment/path assumptions (`/etc/...`) may reduce portability if tests are run in nonstandard layouts without path remapping.

**Study notes**
- If related tests fail, first check whether failure is behavioral (lock logic) or purely textual (message drift).
- Compare localization settings: translated stderr would break exact fixture matching unless locale is pinned.


