# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/chpasswd.test

Source group: `group-007590-5c97f38edcb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/chpasswd.test`

- **Purpose**: Negative CLI/PAM behavior test for `chpasswd`; verifies `--sha-rounds` (`-s`) is rejected unless `-c` is also provided.
- **Important symbols/configuration**:
  - `set -e`: aborts on unhandled command failure.
  - Sources `../../../common/config.sh` and `../../../common/log.sh` for test harness helpers.
  - `save_config`, `change_config`, `restore_config`: snapshot/mutate/revert account DB state.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup and failure logging on early exit.
  - Core assertion command: `echo 'nobody:test' | chpasswd --sha-rounds 12 2>tmp/usage.out`.
  - Expects non-zero with `status=2`, then exact stderr match via `diff -au data/usage.out tmp/usage.out`.
  - Post-checks system files unchanged with `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Runtime tools: `chpasswd`, `diff`, `cat`, shell.
  - Test infra: shared `common/*.sh`, `common/compare_file.pl`, fixture `data/usage.out`, writable `tmp/`.
  - Environment assumption: test can read system account files and compare against prepared config snapshots.
- **Integration role**:
  - Part of `chpasswd-PAM` usage/argument-validation coverage.
  - Guards contract that invalid option combinations fail with the expected exit code and usage text, without mutating auth databases.
- **Risks / fragility**:
  - Exact stderr diff is brittle to wording, formatting, locale, or upstream message changes.
  - Hardcoded expected exit code (`2`) may vary across implementations/versions.
  - Uses real `/etc/*` paths for comparison; harness isolation must be correct to avoid host-specific noise.
- **Study notes**:
  - Confirm in upstream `chpasswd` option parser where `--sha-rounds` requires `-c`.
  - Check neighboring tests for matrix coverage (`-c` present, different crypto methods, non-PAM variants).
  - If failures are flaky, inspect locale/env handling and `data/usage.out` normalization.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/11_chpasswd_usage-s_without-c/config.txt`

- **Purpose**: Human-readable fixture description for the account/group topology used by this test directory.
- **Important symbols/configuration**:
  - Documents seeded credentials context (comments for root/myuser) and that testsuite password is not set.
  - Describes user `foo` with mixed membership/admin cases across `group` and `gshadow`, including asymmetric entries (present only in one file).
- **Dependencies**:
  - Consumed indirectly by harness/config generation logic (not shown here), alongside `config/etc/*` files referenced by the test.
- **Integration role**:
  - Acts as scenario metadata so maintainers understand why `/etc/group` and `/etc/gshadow` comparisons are meaningful.
  - Supports broader shadow-suite consistency checks around split group/gshadow representations.
- **Risks / fragility**:
  - If config comments drift from actual fixture files, debugging becomes misleading.
  - Asymmetric membership notes imply subtle invariants; accidental fixture edits can break unrelated tests.
- **Study notes**:
  - Cross-check this description against actual `config/etc/group` and `config/etc/gshadow` content when diagnosing diffs.
  - Keep this file updated whenever fixture topology changes to preserve test intent readability.

