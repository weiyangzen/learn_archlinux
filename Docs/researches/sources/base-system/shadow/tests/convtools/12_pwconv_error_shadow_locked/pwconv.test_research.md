# Research: sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/pwconv.test

Source group: `group-005061-47f8700997b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/config.txt`

**Purpose**
- Defines the test fixture scenario for `pwconv` when shadow conversion should fail due to lock conditions.
- Documents intended account/group password setup for this case.

**Important symbols / configuration**
- Comments indicate known plaintext credentials for fixture users (`root`, `myuser`) used by the test dataset.
- Key scenario line: `group foo with a password, not in gshadow`  
  This implies a deliberately inconsistent `group`/`gshadow` state in the fixture inputs.

**Dependencies**
- Consumed indirectly by the test harness that materializes `config/etc/*` files (not shown in this snippet).
- Relies on surrounding `convtools` test infrastructure conventions.

**Integration role**
- Acts as human-readable spec metadata for the case directory `12_pwconv_error_shadow_locked`.
- Aligns fixture intent with expected behavior validated by `pwconv.test`.

**Risks**
- If fixture-generation scripts diverge from this text, comments can become misleading.
- The free-form line about `foo` is not self-validating; correctness depends on actual `config/etc/group` and `config/etc/gshadow` files.

**Study notes**
- Verify this descriptor against concrete fixture files in `config/etc/` to confirm the mismatch scenario is truly encoded.
- Check whether similar `convtools` cases use the same plain-language pattern and whether tooling parses or only documents it.

---

## `sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/pwconv.test`

**Purpose**
- Executes a negative test: ensure `pwconv` fails when `/etc/shadow` is locked (`/etc/shadow.lock` present).
- Confirms failure status, error output, and no mutation of account database files.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior, with explicit exception handling around `pwconv`.
- `. ../../common/config.sh`, `. ../../common/log.sh`: shared harness functions (`save_config`, `change_config`, `restore_config`, logging).
- `trap '...; restore_config; rm -f /etc/shadow.lock' 0`: cleanup and failure logging on any exit path.
- `touch /etc/shadow.lock`: creates lock condition.
- `pwconv 2>tmp/pwconv.err && exit 1 || { status=$?; }`: enforces expected failure and captures exit code.
- `test "$status" = "5"`: expected return code is `5`.
- `diff -au data/pwconv.err tmp/pwconv.err`: strict check of expected error text.
- `compare_file.pl ... /etc/{passwd,group,shadow,gshadow}`: validates files remain unchanged.

**Dependencies**
- Runtime tools: `sh`, `touch`, `rm`, `diff`, `cat`, `test`.
- System command under test: `pwconv`.
- Harness scripts/perl utility in `../../common/`.
- Access to `/etc/*` test environment (likely isolated by broader test framework).

**Integration role**
- One case in `shadow/tests/convtools` validating lock-handling semantics and error reporting for conversion tools.
- Guards against regressions in both exit-code contract and immutability on failure.

**Risks**
- Test directly manipulates `/etc/shadow.lock`; unsafe outside isolated test environments.
- Hard-coded expected status `5` and exact stderr diff can be brittle across implementations/localization/message wording.
- `set -e` plus compound command logic is subtle; refactors can accidentally change control flow.

**Study notes**
- Confirm what exit code `5` means in `pwconv` source/docs, and whether it is API-stable.
- Review sibling tests for lock behavior in related tools (`grpconv`, `pwunconv`) to map consistency.
- Check whether stderr matching should be semantic (regex) vs exact file diff for portability.

