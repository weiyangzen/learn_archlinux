# Research: sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/usermod.test

Source group: `group-007474-6b5f431a85b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/config.txt`

**Purpose**
- Minimal fixture precondition: ensures user `foo` exists before running the `usermod -g` negative test.

**Important symbols/configuration**
- `user foo exists.` is interpreted by the shared test harness (from `../../common/config.sh`) to prepare local passwd/group state.

**Dependencies**
- Depends on common fixture parser/loader logic in the shared test framework.
- Indirectly depends on writable test-local copies of account DB files (`/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`) managed by harness scripts.

**Integration role**
- Supplies baseline identity state so `usermod` can fail specifically on invalid group name, not on missing user.

**Risks**
- If fixture parsing semantics change, this line may silently stop creating/validating `foo`, causing misleading failures.
- Extremely sparse fixture may hide assumptions (e.g., default group mapping) in other shared setup code.

**Study notes**
- Confirm exact grammar for `config.txt` directives in `common/config.sh` when auditing neighboring tests.
- Check whether user creation here also initializes consistent shadow/gshadow entries.

---

### FILE: `sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/usermod.test`

**Purpose**
- Verifies `usermod -g <invalid-group> foo` rejects nonexistent primary group names, returns expected exit code, emits expected error, and leaves account DB files unchanged.

**Important symbols/configuration**
- `set -e`: abort on unhandled command failure.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `change_config` / `restore_config`: snapshot-and-restore environment wrappers from shared harness.
- `trap '... restore_config' 0`: guarantees cleanup on exit/failure.
- Core assertion flow:
  - `usermod -g 'fooinvalid' foo 2>tmp/usermod.err && exit 1 || { status=$?; }`
  - `test "$status" = "6"` expects shadow-tools exit status `6` for invalid group.
  - `diff -au data/usermod.err tmp/usermod.err` enforces exact stderr text.
  - `compare_file.pl` checks no mutation of passwd/group/shadow/gshadow.

**Dependencies**
- Shell + system `usermod`.
- Shared test libs: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Golden stderr file: `data/usermod.err`.
- Temporary path `tmp/usermod.err`.

**Integration role**
- Part of `shadow` usertools regression suite validating error semantics and atomicity/integrity of account files under invalid input.

**Risks**
- Error-message diff is brittle across localization or wording changes; can fail despite correct behavior.
- Exit code contract (`6`) is implementation-specific; portability risk if upstream semantics shift.
- Echo text says “invalid shell” though test is about invalid group name (copy/paste artifact), which can confuse maintainers.
- Relies on harness correctly redirecting system account files to test copies; misconfiguration could touch real `/etc/*`.

**Study notes**
- Cross-check expected exit-code mapping in `usermod` source/docs to confirm why `6` is chosen.
- Review neighboring tests for consistent negative-case pattern and shared helper behavior.
- Consider whether stderr matching should be pattern-based instead of exact diff if localization is enabled.

