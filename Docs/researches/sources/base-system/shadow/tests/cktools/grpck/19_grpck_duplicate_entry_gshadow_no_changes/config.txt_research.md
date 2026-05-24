# Research: sources/base-system/shadow/tests/cktools/grpck/19_grpck_duplicate_entry_gshadow_no_changes/config.txt

Source group: `group-004890-5f2315beba3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` — Scenario metadata for duplicate `gshadow` entry test

**Purpose**
- Declares the test fixture identity: user/group `foo`, with note `group foo with typo in group`.
- Acts as lightweight scenario documentation for this case (`19_grpck_duplicate_entry_gshadow_no_changes`), likely consumed by the surrounding cktools test harness conventions.

**Important symbols / configuration**
- `user foo`
- `group foo with typo in group` (human-readable descriptor; exact parser behavior is not shown here).

**Dependencies**
- Indirectly tied to fixture files under `config/etc/*` and the shell/expect drivers in this directory.
- Depends on whatever parser in the broader test framework reads `config.txt` (not shown in provided files).

**Integration role**
- Provides per-test context so `grpck.test` can apply `change_config` and execute a known corruption scenario.

**Risks**
- Free-form wording (`with typo in group`) may be fragile if parsing is strict.
- Meaning is ambiguous without harness parser/source.

**Study notes**
- Verify in `../../../common/*` how `config.txt` is interpreted (metadata-only vs behavioral input).
- Confirm whether “typo in group” corresponds to deliberate duplicate lines in `config/etc/gshadow`.

---

## `grpck.exp` — Interactive validation of `grpck` duplicate `gshadow` handling with “no” responses

**Purpose**
- Automates an interactive `grpck` run and verifies behavior when duplicate shadow-group entries are found and the operator declines both deletion prompts.
- Confirms expected exit status (`2`) and message `grpck: no changes`.

**Important symbols / configuration**
- `#!/usr/bin/expect`
- `set timeout 2` and `expect_after default { ... FAIL ... }` for strict/fail-fast behavior.
- Spawns `/bin/sh`, forces root-style prompt check (`expect "# "`), then runs:
  - `grpck`
  - expects prompt: `delete line 'foo:*::daemon'? ` → sends `no`
  - expects prompt: `delete line 'foo:*::bin'? ` → sends `no`
  - expects `grpck: no changes`
  - checks `$?` equals `2`
- Emits `OK` and exits `0` on success.

**Dependencies**
- Runtime: `expect`, `/bin/sh`, `grpck`, `id`.
- Data dependency: system `/etc/gshadow` prepared by test setup to contain duplicate `foo` shadow-group entries (`daemon`/`bin` variants).

**Integration role**
- Core behavioral assertion engine used by `grpck.test`; validates interactive path and return code semantics.

**Risks**
- Prompt text is matched literally; any upstream wording/localization change will fail test.
- Assumes root prompt `# ` and specific shell behavior.
- Tight timeout (`2s`) can cause flakiness on slow systems/CI.

**Study notes**
- Exit code `2` is treated as expected “issues detected / no applied fix” state in this scenario.
- This test specifically guards against unintended mutation when user answers “no”.

---

## `grpck.test` — End-to-end harness wrapper and post-run immutability checks

**Purpose**
- Orchestrates fixture setup, runs `grpck.exp`, and verifies no changes occurred in core account databases.
- Ensures cleanup/restore even on failure.

**Important symbols / configuration**
- `set -e` for immediate shell failure.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `log_start`
  - `save_config`
  - `trap '... restore_config' 0`
  - `change_config`
  - `./grpck.exp`
  - `compare_file.pl` checks for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*`
  - `log_status ... "SUCCESS"`, `restore_config`, clear trap.

**Dependencies**
- Common harness functions in `../../../common/`.
- Perl comparator `../../../common/compare_file.pl`.
- Fixture directory `config/etc/`.
- `grpck.exp` interactive script.

**Integration role**
- Provides regression guarantee for “duplicate gshadow entry + decline fixes” path: tool reports issue but does not mutate any auth/account files.

**Risks**
- Relies on privileged ability to modify/read real `/etc/*` during test run.
- Any mismatch in fixture restoration could affect host/container state.
- Description string in `log_start` (“check the number of fields and can change the system database”) appears generic and not specific to this duplicate-entry/no-change case.

**Study notes**
- Strong safety pattern: save/restore + trap + explicit file-by-file diff.
- This test complements interactive assertions by adding filesystem state invariants.

