# Research: sources/base-system/shadow/tests/grouptools/groupdel/04_groupdel_delete_group_error_busy_group/groupdel.test

Source group: `group-006129-ed09d79d1339`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/04_groupdel_delete_group_error_busy_group/config.txt`

**Purpose**
- Declares the test fixture state for a negative `groupdel` scenario: group `foo` is still in use as a primary group, so deletion must fail.

**Important symbols / configuration**
- Commented credentials for fixture accounts (`root`, `myuser`) indicate reusable lab context.
- Key invariant: `user foo, in group users` (plus fixture files under `config/etc/*`) establishes that `foo` group is “busy” and not deletable.

**Dependencies**
- Consumed indirectly by shared harness scripts (`change_config`, `save_config`, `restore_config`) from `../../../common/config.sh`.
- Relies on corresponding baseline files in `config/etc/` for passwd/group/shadow/gshadow comparisons.

**Integration role**
- Provides preconditions for `groupdel.test`; this file is the human-readable scenario descriptor matching expected on-disk fixture state.

**Risks**
- If fixture user/group mapping drifts from `config/etc/*`, test may fail for wrong reasons.
- Ambiguity in wording (“user foo, in group users”) can be misread unless cross-checked with actual `/etc/group` and `/etc/passwd` fixture entries.

**Study notes**
- Treat this as scenario metadata, not executable logic.
- Verify primary-group linkage in fixture passwd/group files when debugging false failures.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/04_groupdel_delete_group_error_busy_group/groupdel.test`

**Purpose**
- Validates that `groupdel` refuses to delete a group used as a user’s primary group, returning the expected error code and leaving account databases unchanged.

**Important symbols / configuration**
- `set -e`: fail-fast behavior for unexpected command errors.
- Harness imports:
  - `../../../common/config.sh` for fixture swap (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` for structured test logging.
- Failure-preserving trap: `trap 'log_status ... "FAILURE"; restore_config' 0` ensures cleanup on any early exit.
- Core assertion flow:
  - Run `groupdel foo` and capture non-zero status.
  - Expect `status == 8`.
  - Compare stderr with golden file `data/groupdel.err`.
  - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against fixture originals using `compare_file.pl`.

**Dependencies**
- Runtime tools: `groupdel`, `diff`, `cat`, shell utilities.
- Local helpers: `compare_file.pl`, common shell libs.
- Fixture and expected-output files: `config/etc/*`, `data/groupdel.err`, writable `tmp/`.

**Integration role**
- Part of Shadow’s grouptools regression suite; specifically guards error-path behavior and non-destructive semantics for busy groups.

**Risks**
- Status code check is strict (`8`); platform/version differences in exit codes could cause portability issues.
- Golden stderr comparison is exact; message wording/localization changes may fail test despite correct behavior.
- Writes directly against test-controlled `/etc/*`; requires reliable fixture isolation from host environment.

**Study notes**
- This test is as much about **no side effects** as about the error itself.
- The `&& exit 1 || { status=$?; }` idiom intentionally inverts success to enforce failure-path validation.

