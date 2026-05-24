# Research: sources/base-system/shadow/tests/subids/49_usermod_-v_invalid_range4/usermod.test

Source group: `group-007170-414b812088e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/49_usermod_-v_invalid_range4/config.txt`

**Purpose**
- Human-readable fixture notes describing `foo`’s group/admin relationships used by this test case setup.

**Important symbols / configuration**
- Declares mixed membership/admin states across `users`, `tty`, `floppy`, `disk`, `fax`, `cdrom`.
- Explicitly marks split-brain cases where membership exists only in `/etc/group` or only in `/etc/gshadow`.

**Dependencies**
- Indirectly depends on test fixture files under `config/etc/*` matching these stated relationships.
- Not executable by itself; supports understanding/validation of the test environment.

**Integration role**
- Documents identity/group state complexity while `usermod -v` subid-range parsing is tested.
- Helps explain why both `/etc/group` and `/etc/gshadow` are later checked for no mutation.

**Risks**
- If this documentation drifts from actual fixture files, debugging becomes misleading.
- Ambiguous wording (“only in …”) can be misread if one assumes fully synchronized group databases.

**Study notes**
- Treat this as scenario metadata, not as authoritative machine-checked input.
- Cross-check against `config/etc/group` and `config/etc/gshadow` when investigating failures.

---

### FILE: `sources/base-system/shadow/tests/subids/49_usermod_-v_invalid_range4/usermod.test`

**Purpose**
- Verifies `usermod -v` rejects an invalid subordinate-ID range (`-100000-110000`) and exits with the expected error status without changing account databases.

**Important symbols / configuration**
- `set -e`: fail-fast script behavior.
- Sources:
  - `../../common/config.sh` (environment/setup helpers like `save_config`, `change_config`, `restore_config`)
  - `../../common/log.sh` (`log_start`, `log_status`)
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup on failure/exit.
- Core assertion path:
  - Run: `usermod -v -100000-110000 foo 2>tmp/usermod.err`
  - Expect non-zero and capture `status`
  - Assert `status == 3`
  - Diff stderr against golden file `data/usermod.err`
- Integrity checks:
  - `compare_file.pl` confirms `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` unchanged from `config/etc/*`.

**Dependencies**
- Shadow test harness scripts in `tests/common`.
- `usermod` binary semantics (specifically exit code `3` for parse/argument failure in this scenario).
- Golden output file: `data/usermod.err`.
- Perl helper: `../../common/compare_file.pl`.
- Writable `tmp/` directory for stderr capture.

**Integration role**
- Negative test in subids suite, focused on parser validation for `-v` range syntax/values.
- Guards against regressions where invalid subuid/subgid ranges either pass or partially mutate system files.

**Risks**
- Exit-code coupling: if upstream changes error-code mapping, this test will fail even with correct rejection behavior.
- stderr text diff is brittle to wording/format changes in diagnostics.
- Relies on harness cleanup correctness; trap mistakes can contaminate subsequent tests.

**Study notes**
- The test checks both behavior (`reject + code 3`) and side effects (`no file changes`), which is key for account-management safety.
- The unusual membership layout from `config.txt` is likely deliberate to ensure no collateral group/shadow edits occur during failure paths.

