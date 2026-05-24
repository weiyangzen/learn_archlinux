# Research: sources/base-system/shadow/tests/chage/21_chage_no_shadow_file/config.txt

Source group: `group-004608-0be214f995c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/21_chage_no_shadow_file/chage.test`

**Purpose**
- Regression/integration test for `chage` behavior when `/etc/shadow` is missing.
- Verifies `chage -I 12 bin` fails with the expected exit status and exact stderr usage output, while leaving account DB files unchanged.

**Important symbols / configuration**
- `set -e`: abort on unhandled command failure.
- `save_config`, `change_config`, `restore_config`: imported helpers controlling test fixture state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on premature exit.
- Hard assertions:
  - `/etc/shadow` removed before test.
  - command exit code must be `15`.
  - stderr must match `data/usage.out` exactly (`diff -au`).
  - `/etc/passwd`, `/etc/group`, `/etc/gshadow` must match baseline files.
  - `/etc/shadow` must remain absent.

**Dependencies**
- Shell helpers: `../../common/config.sh`, `../../common/log.sh`.
- Validator script: `../../common/compare_file.pl`.
- Fixture files: `config/etc/{passwd,group,gshadow}`, `data/usage.out`.
- Writable test workspace (`tmp/usage.out`) and permission to manipulate `/etc/*` inside test environment.

**Integration role**
- Part of `shadow` test suite (`tests/chage/...`), specifically negative-path behavior when shadow support data file is absent.
- Confirms both CLI contract (status/output) and side-effect safety (no unintended DB mutation).

**Risks / fragility**
- Exact stderr diff is brittle across message wording/localization/build-option changes.
- Hardcoded exit status `15` couples test to implementation-specific error mapping.
- Direct `/etc/*` operations require strong isolation; unsafe outside container/chroot test harness.
- Relies on `bin` as an invalid target for this invocation path; assumptions may vary by environment policy.

**Study notes**
- Follow-up files worth checking for full semantics: `../../common/config.sh` (fixture setup), `data/usage.out` (expected message), and nearby `chage` tests for status-code conventions.

---

### FILE: `sources/base-system/shadow/tests/chage/21_chage_no_shadow_file/config.txt`

**Purpose**
- No content present; likely placeholder or marker for test-case-local configuration.

**Important symbols / configuration**
- None (empty file).

**Dependencies**
- None directly observable from this file.

**Integration role**
- In this work item, no active effect can be inferred without external harness logic that may detect file presence.

**Risks**
- Ambiguity: empty placeholder files can confuse maintainers if convention is undocumented.

**Study notes**
- Check test harness docs/scripts to confirm whether empty `config.txt` has semantic meaning (e.g., opt-in marker).

