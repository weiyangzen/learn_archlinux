# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/11_chgpasswd_usage-s_without-c/chgpasswd.test

Source group: `group-005683-041a60145c4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/11_chgpasswd_usage-s_without-c/chgpasswd.test`

- **Purpose**: Negative CLI test for `chgpasswd`; verifies `--sha-rounds` (`-s`) is rejected when `-c` is not provided.
- **Important symbols/config**:
  - `set -e`: fail-fast shell behavior.
  - `log_start`, `log_status` from `../../../common/log.sh`.
  - `save_config`, `change_config`, `restore_config` from `../../../common/config.sh`.
  - `trap ... 0`: on exit, mark failure and restore config unless cleared at success path.
  - Captures stderr to `tmp/usage.out`; expects exit code `2`; diffs against `data/usage.out`.
- **Dependencies**:
  - `chgpasswd` executable.
  - Test harness scripts in `../../../common/`.
  - Golden output file `data/usage.out`.
  - `../../../common/compare_file.pl` and baseline `config/etc/*`.
  - Access to `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` for integrity checks.
- **Integration role**:
  - Guards argument-validation behavior and error UX (usage text).
  - Confirms invalid invocation causes **no mutation** of account databases.
- **Risks / fragility**:
  - Exact `diff` of usage text is brittle across version/help-text changes and locale differences.
  - Test appears to touch real `/etc/*`; if harness isolation fails, this is high-impact.
  - Prompt text (`"Password must use md5 and another method..."`) seems inconsistent with actual assertion and may confuse maintainers.
- **Study notes**:
  - Pair this with positive tests using `-s` + `-c` to understand full option contract.
  - Check whether exit status `2` is standardized across related tools or specific to current implementation.

---

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/11_chgpasswd_usage-s_without-c/config.txt`

- **Purpose**: Fixture description for synthetic passwd/group state used by this test case.
- **Important symbols/config**:
  - Comments define known passwords for `root` and `myuser`.
  - Declarative lines describe `foo` membership/admin patterns, including asymmetric entries:
    - only in `/etc/group`
    - only in `/etc/gshadow`
    - member/admin combinations across groups (`disk`, `fax`, `cdrom`, etc.).
- **Dependencies**:
  - Consumed by the test harness (`change_config` flow) that materializes `config/etc/*` and/or live test files.
  - Implies parser support for this domain-specific text format.
- **Integration role**:
  - Provides controlled account/group topology so post-run file comparisons can detect unintended side effects precisely.
- **Risks / fragility**:
  - Human-readable DSL can be parser-sensitive; minor wording changes may silently alter generated state.
  - Asymmetric group/gshadow membership is useful for edge coverage but can be easy to misinterpret during maintenance.
- **Study notes**:
  - Verify how this `config.txt` is translated (script/parser path in `common/`) before editing fixture language.
  - Keep fixture comments synchronized with actual generated hashes/accounts to avoid misleading test debugging.

