# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/20_chpasswd_password_SHA256_rounds_900/chpasswd.test

Source group: `group-007622-64e8bc739a8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/20_chpasswd_password_SHA256_rounds_900/chpasswd.test`

**Purpose**
- Regression/behavior test for `chpasswd` with PAM + SHA256 hashing.
- Verifies that requesting `-s 900` rounds still results in a stored SHA256 hash with **at least 1000 rounds** (minimum-enforcement behavior).

**Important symbols / configuration**
- `set -e`: fail fast on any command error.
- `log_start`, `log_status`: test lifecycle logging from shared helpers.
- `save_config` / `change_config` / `restore_config`: sandbox/fixture state management from `../../../common/config.sh`.
- `trap '... restore_config' 0`: always restore state on script exit; marks failure unless explicitly cleared.
- Core command under test:
  - `chpasswd --crypt-method SHA256 -s 900`
- Key assertion:
  - `grep nobody /etc/shadow | grep -q ':\$5\$rounds=1000\$'`
  - `$5$` indicates SHA256 in shadow format; assertion checks minimum rounds normalized to 1000.

**Dependencies**
- Shell helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Comparator utility:
  - `../../../common/compare_file.pl`
- Fixture files:
  - `config/etc/passwd`, `config/etc/group`, `config/etc/gshadow`
  - `data/shadow`
- System tools: `chpasswd`, `grep`, working `/etc/*` test environment.

**Integration role**
- Part of shadow’s usertools PAM test matrix (`chpasswd-PAM`), specifically scenario `20_*_SHA256_rounds_900`.
- Confirms both:
  - No unintended changes to non-target account databases (`passwd`, `group`, `gshadow`).
  - Expected/controlled change in `shadow` format and rounds policy.

**Risks / fragility**
- Environment-sensitive: requires controlled `/etc` test context and likely elevated privileges.
- Assertion is narrow to `nobody`; does not separately validate `lp` hash rounds.
- `grep` pattern assumes exact serialized field shape (`rounds=1000` explicitly present).
- Exit-trap style (`trap ... 0`) is portable in many `/bin/sh` implementations but still shell-behavior sensitive.

**Study notes**
- This test documents an implicit security floor: SHA256 rounds below policy minimum are clamped upward.
- Good companion checks would include:
  - behavior at exactly `-s 1000`,
  - higher value pass-through (e.g., `-s 5000`),
  - equivalent checks for other hash methods used by `chpasswd`.

