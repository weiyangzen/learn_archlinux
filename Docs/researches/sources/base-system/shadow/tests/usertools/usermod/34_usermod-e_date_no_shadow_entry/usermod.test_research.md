# Research: sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/usermod.test

Source group: `group-008146-f6c1d51250a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/config.txt`

**Purpose**
- Declares initial test fixture identities before running `usermod` behavior checks.

**Important symbols/configuration**
- `user foo exists, UID 1000`
- `user foo2 exists, UID 1001`
- Implies at least `foo` is the mutation target; `foo2` is a control/background account.

**Dependencies**
- Consumed indirectly by shared test setup logic (`change_config` and related helpers in common scripts).

**Integration role**
- Provides preconditions for test case `34_usermod-e_date_no_shadow_entry`: user database state must include `foo` prior to expiry-date update.

**Risks**
- Minimal detail: only user existence/UIDs are specified; missing explicit shadow-entry state in this file means that condition is enforced elsewhere.
- Any mismatch between this declaration and generated `/etc/*` fixtures can cause confusing failures.

**Study notes**
- Validate where this text is parsed/applied (likely in common fixture tooling) to confirm exact mapping to passwd/shadow content.


## FILE: `sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/usermod.test`

**Purpose**
- Verifies `usermod -e` can set expiry for `foo` even when no shadow entry exists, and that expected account database files are produced.

**Important symbols/configuration**
- `set -e`: fail-fast on command errors.
- `log_start`, `log_status`: standardized test lifecycle logging.
- `save_config` / `restore_config` / `change_config`: fixture snapshot, mutation, and cleanup workflow.
- Exit trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup and failure log on premature exit.
- Core action: `usermod -e 2011-12-12 foo`.
- Validation steps compare:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `data/shadow` vs `/etc/shadow`
  - `config/etc/gshadow` vs `/etc/gshadow`

**Dependencies**
- Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
- Comparator utility: `../../../common/compare_file.pl`.
- Expected-output fixtures under `config/` and `data/`.

**Integration role**
- Part of shadow’s usermod regression suite; specifically guards behavior where expiry-date update must create/adjust shadow data without disturbing unrelated account files.

**Risks**
- Hard-coded date (`2011-12-12`) assumes deterministic conversion/storage semantics.
- Relies on exact file content matching; benign formatting/order differences could fail test.
- Trap logic logs `FAILURE` on any early exit; success path must clear trap (`trap '' 0`) correctly, which this script does.

**Study notes**
- `data/shadow` is the key oracle for this case; inspect it to understand expected newly created shadow entry fields.
- Compare with adjacent `usermod` tests to see boundary coverage (existing shadow entry vs missing entry cases).

