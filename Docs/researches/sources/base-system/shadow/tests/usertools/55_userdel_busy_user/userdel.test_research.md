# Research: sources/base-system/shadow/tests/usertools/55_userdel_busy_user/userdel.test

Source group: `group-007526-900173192273`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/55_userdel_busy_user/config.txt`

### Purpose
Defines the scenario seed for this test case: a `foo` identity/group state focused on `/etc/group` membership behavior.

### Important symbols/configuration
- `user foo, in group users according to /etc/group only`
- This indicates `foo`’s group linkage is intentionally constrained to `/etc/group` data for the test fixture.

### Dependencies
- Consumed by the shared test harness (`save_config` / `change_config`) from `../../common/config.sh`.
- Effective meaning depends on how the harness materializes `config/etc/*` files for the test environment.

### Integration role
- Acts as fixture metadata for `userdel.test`, helping set up account/group state before invoking `userdel`.

### Risks / caveats
- The sentence is descriptive, not machine-validated by itself; real behavior depends on generated `config/etc/*`.
- Ambiguity: “according to /etc/group only” can be misread without inspecting generated passwd/shadow/group fixtures.

### Study notes
- To fully understand this case, pair this file with actual `config/etc/passwd`, `config/etc/group`, and `config/etc/shadow` contents created by `change_config`.

---

## `sources/base-system/shadow/tests/usertools/55_userdel_busy_user/userdel.test`

### Purpose
Regression test for `userdel` behavior when deleting a user that currently has a running process (busy user case), with expectations tied to this fixture’s shadow/group state.

### Important symbols/configuration
- Harness setup/teardown:
  - `. ../../common/config.sh`
  - `. ../../common/log.sh`
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config; kill $pid' 0`
- Busy-user simulation:
  - `su -l foo -c "sleep 10" ... &`
- Core assertion:
  - `userdel foo` must fail, expecting exit status `8`.
- Output normalization:
  - `sed -i -e "s/ [0-9]*$/ <PID>/" tmp/userdel.err`
  - `diff -au data/userdel.err tmp/userdel.err`

### Dependencies
- System tools: `su`, `userdel`, `sleep`, `sed`, `diff`, `kill`, `wait`.
- Project scripts: `../../common/compare_file.pl`.
- Expected error golden file: `data/userdel.err`.
- Test temp path: `tmp/userdel.err`.

### Integration role
- Part of the `shadow` usertools test suite validating correct refusal semantics and diagnostics for deleting active users.
- Also checks config rollback by comparing resulting system files against fixture baselines.

### Risks / caveats
- Exit handling is subtle: captures `$!` (background `su` PID) and `$?` (userdel status) in a compact idiom; easy to misread/fragile for maintainers.
- Trap uses `kill $pid` even when `pid` may be unset in early failures.
- Copy/paste issue likely present:
  - “Check the shadow file...” compares `config/etc/gshadow` vs `/etc/gshadow` (not `/etc/shadow`), then repeats same gshadow check again.
- Log text typo: `"userdel accepts when the user is not is shadow"` reduces clarity.

### Study notes
- Status `8` is the key contract under test (busy-user rejection).
- The normalization step (`<PID>`) is important for stable golden-file comparison across runs.
- Verify whether intended coverage includes `/etc/shadow` integrity; current assertions suggest a probable missed check.

