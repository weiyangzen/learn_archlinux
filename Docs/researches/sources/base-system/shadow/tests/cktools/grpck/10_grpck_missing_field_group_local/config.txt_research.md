# Research: sources/base-system/shadow/tests/cktools/grpck/10_grpck_missing_field_group_local/config.txt

Source group: `group-004864-7a64879c3f04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `10_grpck_missing_field_group_local/config.txt`

**Purpose**
- Declares fixture metadata for this test case: `user foo` and a malformed group descriptor (`group foo with typo in group`).
- Signals the scenario under test: a bad `/etc/group`-style entry with missing/incorrect fields.

**Important symbols/configuration**
- `user foo`: test identity seed.
- `group foo with typo in group`: intentionally invalid group definition (drives expected `grpck` validation errors).

**Dependencies**
- Consumed by the surrounding Shadow test harness (not directly executable).
- Tied to expected outputs in `config/etc/*` and `data/*` comparisons in the shell test.

**Integration role**
- Provides declarative setup context for the `grpck` interactive repair flow tested in this directory.

**Risks**
- Minimal by itself; risk is ambiguity if harness parsing rules for “with typo in group” change.

**Study notes**
- Treat this file as test intent documentation plus harness input, not as standalone config syntax.


## `10_grpck_missing_field_group_local/grpck.exp`

**Purpose**
- Automates an interactive `grpck tmp/group tmp/gshadow` session with `expect`.
- Verifies that invalid entries are detected and that answering `yes` removes bad records.

**Important symbols/configuration**
- `set timeout 2`: strict timing; can make CI flaky on slow systems.
- `expect_after default { ... FAIL ... }`: hard-fail on unexpected dialogue.
- Expects sequence:
  - `invalid group file entry`
  - prompt to delete `foo:x`
  - `no matching group file entry in tmp/group`
  - prompt to delete `foo:*::`
  - `grpck: the files have been updated`
- Exit status check expects `2` (`echo $?`), indicating corrections were made.

**Dependencies**
- `expect` runtime.
- `/bin/sh`, `id -u`, and `grpck` binary in PATH.
- Input files `tmp/group` and `tmp/gshadow` provisioned by `grpck.test`.

**Integration role**
- Core behavioral check for interactive repair path; validates prompts, user choices, and exit code semantics.

**Risks**
- Prompt text coupling: exact string matching can break with localization or wording changes.
- Root prompt assumption (`expect "# "`) may fail if shell prompt differs.
- Tight timeout increases nondeterministic failures.

**Study notes**
- Exit code `2` is an important contract here: “updated/fixed,” not generic success/failure.


## `10_grpck_missing_field_group_local/grpck.test`

**Purpose**
- End-to-end driver for this case: prepares environment, runs `grpck.exp`, and validates file integrity/mutations.

**Important symbols/configuration**
- `set -e`: abort on command error.
- Sources shared harness:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config` + `change_config`
  - trap for failure path: `restore_config`
  - copies `/etc/group` and `/etc/gshadow` to `tmp/`
  - runs `./grpck.exp`
  - compares expected vs actual with `compare_file.pl`
  - cleans temp backup artifacts (`tmp/group-`, `tmp/gshadow-`)
  - logs success and restores config.

**Dependencies**
- Shadow test common scripts and Perl comparator.
- System files `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- Expected fixtures under `config/etc/*` and `data/*`.

**Integration role**
- Verifies local-file `grpck` operation does not corrupt unrelated system DB files and correctly edits only temp group/gshadow copies.

**Risks**
- High privilege sensitivity: reads/copies system account databases; harness isolation is critical.
- Assumes fixture and comparator paths are correct and stable.
- Any `grpck` output/dialog change can fail via `grpck.exp`.

**Study notes**
- Validation matrix is explicit:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match expected system snapshots.
  - `tmp/group` and `tmp/gshadow` must match repaired `data/*` fixtures.

