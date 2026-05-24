# Research: sources/base-system/shadow/tests/log/lastlog/20_lastlog-b_invalid/lastlog.test

Source group: `group-006577-09927c4fbdab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/lastlog/20_lastlog-b_invalid/config.txt`

### Purpose
Defines preconditions for this test scenario: user `foo` must already exist with UID `1000`.

### Important symbols / configuration
- `user foo exists, UID 1000`: fixture requirement consumed by the test harness (not by shell directly).

### Dependencies
- Depends on the broader Shadow test framework that parses `config.txt` and provisions/verifies users.
- Implicit dependency on NSS/user database state in the test environment.

### Integration role
Acts as declarative setup metadata for `lastlog.test`, ensuring deterministic user-space context before executing the CLI validation test.

### Risks
- If fixture parsing changes, this line may be ignored silently.
- Hardcoded UID (`1000`) can conflict on systems where UID allocation differs.

### Study notes
- Confirm how `../../../common/config.sh` interprets this file and whether UID strictness is enforced or just existence-checked.
- Check whether test isolation guarantees the same UID mapping across CI backends.

---

## FILE: `sources/base-system/shadow/tests/log/lastlog/20_lastlog-b_invalid/lastlog.test`

### Purpose
Validates that `lastlog` rejects an invalid `-b` argument (`2a`), returns exit status `1`, and prints the expected usage/error output.

### Important symbols / configuration
- `set -e`: aborts on unhandled command failure.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup/failure reporting.
- Assertions:
  - command must fail: `lastlog -b 2a ... && exit 1 || status=$?`
  - status check: `test "$status" = "1"`
  - stderr golden file check: `diff -au data/lastlog.err tmp/lastlog.err`

### Dependencies
- Runtime binary: `lastlog`.
- Writable `/var/log/lastlog` path (creates/truncates file).
- Expected output fixture: `data/lastlog.err`.
- Shell utilities: `diff`, `cat`, redirection.
- Test harness behavior from shared scripts.

### Integration role
This is a negative-argument regression test in Shadow’s logging suite; it locks CLI contract for invalid numeric parsing of `-b` and expected diagnostics.

### Risks
- Test mutates real `/var/log/lastlog` and explicitly says it “will not be restored”; risky outside isolated test environments.
- Exact stderr diff is brittle to wording/locale changes.
- Assumes exit code `1`; upstream behavior changes could break test even if rejection remains correct.
- `set -e` plus compound command logic can be fragile if shell semantics differ.

### Study notes
- Verify whether locale is forced (`LC_ALL=C`) elsewhere; if not, message diff may fail in localized environments.
- Check harness cleanup guarantees for `/var/log/lastlog` side effects.
- Review neighboring `lastlog` tests to confirm consistent exit-code and message conventions for invalid options.

