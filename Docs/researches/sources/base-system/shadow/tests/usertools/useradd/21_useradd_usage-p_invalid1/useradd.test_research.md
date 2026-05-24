# Research: sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/useradd.test

Source group: `group-007777-9d1c6523a117`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/config.txt`

- **Purpose:** Defines the fixture identity/group state used by this test case before `useradd` is invoked.
- **Important configuration:**  
  - Commented credentials indicate known test passwords for `root` and `myuser`.  
  - Declares `foo` with intentionally mixed membership/admin presence across `/etc/group` and `/etc/gshadow` (including “only in” asymmetries).
- **Dependencies:** Indirectly depends on the test harness that converts this descriptor into concrete fixture files (`config/etc/{passwd,group,shadow,gshadow}`), but that conversion logic is not shown here.
- **Integration role:** Provides a non-trivial baseline so the test can verify `useradd` failure leaves all account/group databases unchanged.
- **Risks:**  
  - Fixture includes deliberate group/gshadow inconsistencies; fragile parsers or environment differences could expose unrelated failures.  
  - Password comments may mislead if reused outside isolated test environments.
- **Study notes:** Track how this text maps into generated `config/etc/*` files in common harness scripts; verify whether these asymmetries are required for this specific test or shared fixture style.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/21_useradd_usage-p_invalid1/useradd.test`

- **Purpose:** Validates that `useradd -p 'no:body' nobody` is rejected, returns exit status `3`, emits expected usage/error text, and does not mutate account/group files.
- **Important symbols/configuration:**  
  - `set -e` for fail-fast behavior.  
  - Harness calls: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.  
  - Trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0` ensures cleanup/logging on abnormal exit.  
  - Core assertion path: run command, capture nonzero status, require `status == 3`, `diff -au data/usage.out tmp/usage.out`, then compare live files with fixture copies via `compare_file.pl`.
- **Dependencies:**  
  - Shell helpers: `../../../common/config.sh`, `../../../common/log.sh`.  
  - External tools: `useradd`, `diff`, `cat`, `rm`, and Perl comparator `../../../common/compare_file.pl`.  
  - Expected output file: `data/usage.out`.
- **Integration role:** Regression/behavioral test in shadow’s `usertools/useradd` suite, specifically for invalid `-p` argument handling and no-side-effects guarantees.
- **Risks:**  
  - Exit code and exact usage text are version/implementation sensitive.  
  - Output matching may be locale-sensitive if test environment is not forced to C locale.  
  - Test manipulates system account DB files through harness; cleanup reliability is critical.
- **Study notes:**  
  - Confirm what exit code `3` maps to in shadow’s source constants.  
  - Review why colon in `-p` is treated as invalid input (field separator constraints).  
  - Check whether `data/usage.out` is stable across distro patches/localization settings.

