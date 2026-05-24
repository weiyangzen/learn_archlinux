# Research: sources/base-system/shadow/tests/grouptools/groupmod/11_groupmod_set_password_no_gshadow_file/groupmod.test

Source group: `group-006201-da0dc9befd50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/11_groupmod_set_password_no_gshadow_file/config.txt`

**Purpose**
- Minimal fixture seed: defines a single group entry `foo` with `GID 1000`.

**Important symbols/config**
- `group foo, GID 1000`: baseline state before the test runs `groupmod -p`.

**Dependencies**
- Consumed by the test harness (`change_config` flow from shared scripts) to materialize test account/group state.

**Integration role**
- Establishes deterministic initial group metadata for this specific `groupmod` scenario.

**Risks / notes**
- Very sparse fixture; behavior coverage depends heavily on external defaults from shared config scripts.
- To fully understand expected mutation, pair with `data/group` fixture used in verification.

---

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/11_groupmod_set_password_no_gshadow_file/groupmod.test`

**Purpose**
- Verifies `groupmod -p` can set a group password when `/etc/gshadow` is absent, and that `gshadow` is not recreated.

**Important symbols/configuration**
- Shared harness calls:
  - `save_config`, `change_config`, `restore_config` from `common/config.sh`
  - `log_start`, `log_status` from `common/log.sh`
- Failure safety:
  - `trap '... restore_config' 0` ensures cleanup on exit.
- Core action:
  - `rm -f /etc/gshadow`
  - `groupmod -p foopassw foo`
- Assertions:
  - Compare `/etc/passwd`, `/etc/group`, `/etc/shadow` against fixtures via `compare_file.pl`
  - `test ! -f /etc/gshadow`

**Dependencies**
- External commands: `groupmod`, `rm`, `test`, shell.
- Helper scripts/tools: `../../../common/config.sh`, `../../../common/log.sh`, `../../../common/compare_file.pl`.
- Fixture files under `config/` and `data/`.

**Integration role**
- One targeted regression/behavior test in the `grouptools/groupmod` suite for “no gshadow present” edge case.

**Risks**
- Uses `groupmod -p foopassw` literal; `-p` semantics typically expect encrypted password, so this validates raw field handling rather than secure password workflow.
- Echo text says “Change GID ...” but command changes password; likely copy/paste drift in test messaging.
- Test is system-file-coupled (`/etc/*`), so it relies on harness isolation correctness.

**Study notes**
- Check `data/group` expected output to confirm exact group line mutation.
- Confirm whether unchanged `/etc/shadow`/`/etc/passwd` is intentional invariant for group password operations without `gshadow`.

