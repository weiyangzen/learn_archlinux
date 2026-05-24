# Research: sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/usermod.test

Source group: `group-008082-9ce2009bdfca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/config.txt`

### Purpose
Defines the account/group fixture assumptions for this test case, so the `usermod` run happens against a controlled identity state.

### Important symbols / configuration
- Password comments document expected credentials:
  - root: `rootF00barbaz`
  - myuser: `myuserF00barbaz`
- User/group topology for `foo` is intentionally mixed across `group` vs `gshadow`:
  - `users` only in `/etc/group`
  - `tty` only in `/etc/gshadow`
  - `floppy` member
  - `disk` admin
  - `fax` admin + member
  - `cdrom` admin + member, only in `/etc/gshadow`

### Dependencies
- Consumed by test harness config setup (`save_config`/`change_config`) from shared scripts.
- Paired with `config/etc/*` baseline files later compared in the test script.

### Integration role
Acts as fixture metadata for a negative CLI-usage test. The richness of group state helps detect unintended file mutations when command validation should fail early.

### Risks
- If fixture interpretation in shared setup changes, this case could pass/fail for setup reasons rather than `usermod` behavior.
- Asymmetry between `/etc/group` and `/etc/gshadow` is deliberate but fragile; normalization behavior elsewhere could invalidate assumptions.

### Study notes
- This case is about option exclusivity (`-L` with `-p`), not identity semantics.
- The complex group declarations are mainly a guardrail for “no side effects” verification.

---

## FILE: `sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/usermod.test`

### Purpose
Validates that `usermod` rejects simultaneous `-L` and `-p` usage, returning status `2`, emitting the expected usage/error text, and leaving account DB files unchanged.

### Important symbols / configuration
- `set -e`: fail-fast behavior.
- Shared harness includes:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - trap on exit: failure log + restore (`trap '... restore_config' 0`)
- Core command under test:
  - `usermod -L -p newpass foo 2>tmp/usage.out`
- Assertions:
  - exit status equals `2`
  - stderr matches golden file `data/usage.out` via `diff -au`
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`

### Dependencies
- External binary: `usermod`
- Harness utilities from `common/`
- Golden output file: `data/usage.out`
- Baseline config snapshots: `config/etc/*`
- Perl comparator: `../../../common/compare_file.pl`

### Integration role
This is a regression/contract test in the `shadow` usertools suite ensuring CLI argument validation precedence and immutability of system account files on invalid invocation.

### Risks
- Message-text diff is brittle across localization or wording changes (even if behavior is correct).
- Hard-coded expected status `2` assumes stable exit-code contract.
- Uses real `/etc/*` paths inside harness-managed environment; harness isolation correctness is critical.

### Study notes
- The script explicitly captures stderr and inverts success expectation (`&& exit 1 || { status=$?; }`) to enforce failure path.
- Strong negative-test pattern: verify both diagnostics and zero side effects on all identity stores.

