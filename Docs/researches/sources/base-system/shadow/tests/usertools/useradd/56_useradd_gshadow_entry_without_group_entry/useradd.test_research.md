# Research: sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/useradd.test

Source group: `group-007917-aefe378e40b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/config.txt`

**Purpose**
- Defines the pre-test account/group state and edge cases for `useradd` behavior when `/etc/group` and `/etc/gshadow` are inconsistent.

**Important symbols / configuration**
- Comments document known passwords for test identities (`root`, `myuser`), likely used by shared test harness assumptions.
- Declares user `foo` with mixed membership/admin states across groups:
  - `users`: only in `/etc/group`
  - `tty`: only in `/etc/gshadow`
  - `floppy`: normal membership
  - `disk`: admin-only
  - `fax`: admin + member
  - `cdrom`: admin + member, only in `/etc/gshadow`

**Dependencies**
- Consumed indirectly by shared test setup scripts (`change_config`/`save_config` conventions in common harness).
- Relies on fixture-generation logic outside this file to materialize `/etc/{group,gshadow,...}`.

**Integration role**
- Acts as scenario seed data for the `56_*` test case, targeting repair/tolerance of partial group database corruption.

**Risks**
- Human-readable prose format is implicit; parser expectations are not visible here.
- Ambiguous state definitions (“only in …”) can drift from actual fixture files if generator logic changes.

**Study notes**
- Key learning target: semantic differences between member/admin lists in `/etc/group` vs `/etc/gshadow`.
- Useful as a compact catalog of consistency edge cases for group databases.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/useradd.test`

**Purpose**
- End-to-end regression test ensuring `useradd` succeeds and produces expected account DB files under inconsistent group/gshadow conditions.

**Important symbols / configuration**
- `set -e`: fail-fast behavior.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...FAILURE...; restore_config' 0` for cleanup on any exit
- Core operation:
  - `useradd -G bin,adm,12,cdrom foo`
  - Mixes named groups and numeric group specifier (`12`), exercising parser/path handling.
- Assertions:
  - `compare_file.pl` checks `passwd`, `group`, `shadow`, `gshadow` against fixture data.

**Dependencies**
- External system tool: `useradd`.
- Shared test utilities: config/log shell libs and Perl comparator.
- Fixture files under local `data/` directory.

**Integration role**
- Fits the shadow testsuite pattern: mutate system-like files in sandboxed test context, run tool, compare full-file golden outputs.
- Validates integration across all four account databases, not just group/gshadow.

**Risks**
- Log title says “even if `/etc/gshadow` is missing,” while this case name suggests “gshadow entry without group entry”; mismatch may confuse maintenance intent.
- Full-file golden comparisons are sensitive to unrelated formatting/order changes in upstream `useradd`.
- Numeric group `12` may be environment-sensitive if fixture assumptions drift.

**Study notes**
- This is a strong “behavioral contract” test: expected final files are authoritative.
- Review alongside neighboring numbered tests to distinguish missing-file handling vs inconsistency-reconciliation handling.

