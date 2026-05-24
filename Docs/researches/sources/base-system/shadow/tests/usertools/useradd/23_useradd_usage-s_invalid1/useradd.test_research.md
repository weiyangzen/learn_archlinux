# Research: sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/useradd.test

Source group: `group-007785-b09ece42ff2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/config.txt`

### Purpose
Defines the initial account/group state assumptions for the test fixture used by this `useradd` negative-usage case.

### Important symbols / configuration
- Commented credentials indicate expected known test passwords:
  - `root` / `rootF00barbaz`
  - `myuser` / `myuserF00barbaz`
- Declares synthetic user/group relationships for `foo`, including intentionally split membership/admin data across:
  - `/etc/group` only
  - `/etc/gshadow` only
- Includes edge-like group states:
  - Member-only, admin-only, admin+member, and gshadow-only entries.

### Dependencies
- Consumed indirectly by test harness setup (`save_config`, `change_config`, `restore_config` from shared scripts).
- Paired with `config/etc/*` snapshots checked later by the test script.

### Integration role
Provides a controlled baseline so the test can prove `useradd` failure path does **not** mutate identity databases.

### Risks
- Comments are descriptive, not executable; drift between comments and actual `config/etc/*` fixture files could mislead maintainers.
- Reliance on nuanced `/etc/group` vs `/etc/gshadow` asymmetry can be brittle if tooling normalizes these files differently.

### Study notes
- Treat this file as scenario documentation for fixture semantics, not the authoritative state file itself.
- Verify actual expected state in `config/etc/passwd|group|shadow|gshadow` when debugging failures.

---

## `sources/base-system/shadow/tests/usertools/useradd/23_useradd_usage-s_invalid1/useradd.test`

### Purpose
Regression test ensuring `useradd` rejects an invalid `-s` value containing `:` (`'/home/no:body'`) with:
- exit status `3`
- expected usage/error output
- no changes to account database files.

### Important symbols / configuration
- `set -e`: fail-fast behavior.
- Shared includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap '...; restore_config' 0` for cleanup on failure.
- Core assertion flow:
  1. Run invalid command: `useradd -s '/home/no:body' nobody`
  2. Capture failure status via `|| { status=$?; }`
  3. Assert `status == 3`
  4. Diff stderr against golden file: `diff -au data/usage.out tmp/usage.out`
  5. Verify `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`.

### Dependencies
- Shell runtime (`/bin/sh`), `useradd`, `diff`, `cat`, `test`, `rm`.
- Local harness utilities and Perl comparator:
  - `../../../common/compare_file.pl`
- Fixture directories/files:
  - `data/usage.out`
  - `config/etc/*`
  - writable `tmp/`.

### Integration role
Acts as a negative CLI-validation test in the `shadow` usertools test suite, checking both API contract (status/output) and side-effect safety (no DB writes).

### Risks
- Exit code `3` and full usage text are strict; may fail across distro/vendor patches or localization differences.
- Output comparison is exact diff; minor wording/format changes break test even if behavior is acceptable.
- Assumes test harness reliably swaps/restores real `/etc/*` context; cleanup robustness depends on shared scripts.

### Study notes
- This is a “usage contract” test, not just syntax checking: status code + stderr content + immutability are all required.
- If failures occur, classify quickly:
  - status mismatch
  - message drift (`data/usage.out`)
  - unintended file mutation (compare step).

