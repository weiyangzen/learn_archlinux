# Research: sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/useradd.test

Source group: `group-007969-cd794640a5b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config.txt`

**Purpose**
- Defines test fixture expectations for a `useradd` behavior case: default supplementary groups are applied to new user `foo`.
- Documents known credentials context for the test environment (comments only) and expected resulting group memberships.

**Important symbols / configuration**
- Fixture assertions are encoded as plain lines:
  - `user foo, in group bin`
  - `user foo, in group adm`
  - `user foo, in group man`
  - `user foo, in group cdrom`
- This implies `/etc/default/useradd` has `GROUPS` configured to these groups in this scenario.

**Dependencies**
- Consumed indirectly by the surrounding shadow test harness for this case directory.
- Relies on group names existing/being valid in baseline test data/environment.

**Integration role**
- Serves as human-readable scenario config/expectation input paired with `useradd.test`.
- Helps map test intent to generated account database snapshots (`data/passwd`, `data/group`, etc.).

**Risks**
- If baseline group set differs across environments, expected membership may fail despite correct logic.
- Comments with passwords may be sensitive in non-test contexts (even if fixture-only).

**Study notes**
- Key behavior under test is *name-based* supplementary group assignment from default config, not explicit `-G` CLI usage.
- Confirm where this file is parsed in harness if deeper traceability is needed.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/useradd.test`

**Purpose**
- End-to-end shell test validating that `useradd foo` picks up supplementary groups from `GROUPS` in `/etc/default/useradd`.

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- Harness imports:
  - `. ../../../common/config.sh`
  - `. ../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0` for cleanup on exit/failure.
- Validation steps compare system files to fixtures using `../../../common/compare_file.pl`:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- External harness scripts (`config.sh`, `log.sh`) and Perl comparator.
- Expected fixture files in local `data/` directory.
- Privileged/system-capable test environment where `useradd` and `/etc/*` modifications are allowed.

**Integration role**
- Part of shadow’s usertools regression suite; ensures default-group semantics remain stable across changes.
- Verifies both account creation and group linkage via full DB file diffing, not just single command output.

**Risks**
- Broad file comparisons can be brittle if unrelated account DB ordering/metadata differs.
- Test assumes deterministic state after `change_config`; hidden preexisting users/groups can cause false failures.
- Uses real `/etc/*` paths, so isolation (container/chroot) is critical to avoid host contamination.

**Study notes**
- The case intentionally omits explicit group flags to isolate default-config behavior.
- Coverage includes both visible account/group entries and secure DB counterparts (`shadow`, `gshadow`), improving confidence in complete account provisioning semantics.

