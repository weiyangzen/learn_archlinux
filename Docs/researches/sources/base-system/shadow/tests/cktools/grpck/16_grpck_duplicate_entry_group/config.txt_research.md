# Research: sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/config.txt

Source group: `group-004882-dcb5d7601def`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/config.txt`
- **Purpose:** Declares test fixture mutations: a `user foo` entry and a malformed/duplicate group scenario (`group foo with typo in group`) to trigger `grpck` validation.
- **Important symbols/config:** Plain directive-style lines consumed by shared test harness (`change_config` in the `.test` script) to prepare `/etc/*` test state.
- **Dependencies:** Indirectly depends on common test tooling that parses this file and rewrites system database files for the test sandbox.
- **Integration role:** Provides the scenario setup for case `16_grpck_duplicate_entry_group`; without it, `grpck` would not encounter the expected duplicate group condition.
- **Risks:** Semantics are parser-dependent and opaque here; wording like “with typo in group” is fragile if parser grammar changes.
- **Study notes:** Trace how `../../../common/config.sh` interprets these directives to confirm exact resulting `/etc/group` and IDs.

### `sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/grpck.exp`
- **Purpose:** Drives an interactive `grpck` session via Expect, verifies duplicate-entry detection, confirms deletion, and checks expected exit status.
- **Important symbols/config:**
  - `set timeout 2`: strict timing.
  - `expect_after default { ... FAIL ... }`: global failure handler.
  - Prompt setup via root-shell check and `PS1`.
  - Expected dialogue:
    - `"duplicate group entry"`
    - `"delete line 'foo:x:1000:daemon'? "` then sends `yes`
    - `"grpck: the files have been updated"`
  - Exit code check expects `2`.
- **Dependencies:** `/usr/bin/expect`, `/bin/sh`, `grpck`, shell utilities (`id`, `echo`).
- **Integration role:** Core behavioral assertion for this case: `grpck` must detect and repair duplicate group entry interactively and return the tested status.
- **Risks:** Highly brittle to prompt text, localization, timing, and output formatting changes; hardcoded `'foo:x:1000:daemon'` ties test to exact fixture output.
- **Study notes:** Verify whether exit code `2` is contractually defined for “files updated” in `grpck`; if yes, this is a strong regression guard.

### `sources/base-system/shadow/tests/cktools/grpck/16_grpck_duplicate_entry_group/grpck.test`
- **Purpose:** Orchestrates end-to-end test lifecycle: setup, run Expect script, validate resulting account database files, and cleanup.
- **Important symbols/config:**
  - `set -e`: fail fast.
  - Sources shared helpers: `../../../common/config.sh`, `../../../common/log.sh`.
  - `save_config`, `change_config`, `restore_config`: fixture management.
  - Trap on exit for failure logging + restoration.
  - Runs `./grpck.exp`.
  - Post-checks with `../../../common/compare_file.pl`:
    - `config/etc/passwd` vs `/etc/passwd`
    - `data/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`
- **Dependencies:** POSIX shell, shared test framework scripts, Perl compare utility, system account files.
- **Integration role:** Connects fixture definition and interactive check to deterministic file-level assertions; confirms only intended DB changes occurred (notably group update while others remain baseline).
- **Risks:** Operates against `/etc/*` paths, so safety depends entirely on harness isolation; trap-based cleanup can be bypassed by abnormal termination.
- **Study notes:** Good pattern for mutation tests: explicit before/after file comparisons plus cleanup discipline; inspect common scripts to confirm test sandboxing guarantees.

