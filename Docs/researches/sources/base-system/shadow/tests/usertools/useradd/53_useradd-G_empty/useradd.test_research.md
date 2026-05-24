# Research: sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/useradd.test

Source group: `group-007905-ed14933da62a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/config.txt`

### Purpose
Defines the pre-test account/group database scenario for test `53_useradd-G_empty`: a controlled baseline with specific `foo` group/admin memberships split across `/etc/group` and `/etc/gshadow`.

### Important symbols / configuration
- Commented credential notes for `root` and `myuser` (test fixture context).
- Structured membership/admin cases for `foo`:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` regular group
  - `disk` admin-only
  - `fax` admin + member
  - `cdrom` admin + member, only in `/etc/gshadow`
- This mix stresses parser/merge behavior between group and gshadow records.

### Dependencies
- Consumed indirectly by shared test harness (`change_config`/restore flow in common scripts).
- Must align with expected fixture outputs under `data/` used by the test script.

### Integration role
Acts as fixture metadata for a regression-style test around `useradd -G ""`, ensuring empty supplementary-group input does not corrupt existing group/gshadow semantics.

### Risks
- If fixture meaning drifts from generated expected files, failures may be confusing.
- Split definitions across `/etc/group` vs `/etc/gshadow` are subtle and easy to misread during maintenance.

### Study notes
- Cross-check this file against `data/group` and `data/gshadow` to understand exact expected normalization behavior.
- Useful as a map of edge cases for admin/member combinations across both files.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/53_useradd-G_empty/useradd.test`

### Purpose
Executable test validating that `useradd -G "" foo` is accepted and results in exact expected account database state.

### Important symbols / configuration
- `set -e`: hard-fail on command errors.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for cleanup on exit/failure
  - `change_config` to install test fixture state
- Core action:
  - `useradd -G "" foo`
- Verification:
  - `compare_file.pl` checks `passwd`, `group`, `shadow`, `gshadow` against `data/*`.
- Explicit success path:
  - `log_status ... "SUCCESS"`
  - `restore_config`
  - clear trap.

### Dependencies
- Shadow test harness common scripts (`config.sh`, `log.sh`).
- Perl comparator `../../../common/compare_file.pl`.
- Expected-output fixtures in local `data/` directory.
- System tools/files: `useradd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

### Integration role
Regression coverage in `shadow` usertools suite for empty supplementary-group list handling; protects behavior around CLI parsing and DB writes.

### Risks
- Requires privilege and writable `/etc/*` in test environment; brittle outside controlled harness/container.
- Uses `trap ... 0` (EXIT); cleanup relies on shell semantics and sourced helper correctness.
- Quoting-sensitive case (`-G ""`) is the focal edge; accidental script edits could silently change test intent.

### Study notes
- Read alongside `data/passwd`, `data/group`, `data/shadow`, `data/gshadow` to see exact expected deltas after `useradd`.
- Compare with neighboring `useradd` tests to identify broader group-option behavior matrix (`-G`, default groups, invalid lists).

