# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/07_chpasswd_usage_bad_option/chpasswd.test

Source group: `group-007582-e0e800acc201`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/07_chpasswd_usage_bad_option/chpasswd.test`

**Purpose**
- Negative CLI-behavior test for `chpasswd`: verifies that an unrecognized option (`--foo`) triggers usage output, exits with status `2`, and does not modify account databases.

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command failures.
- `log_start`, `log_status`: test lifecycle logging (from shared test infra).
- `save_config` / `change_config` / `restore_config`: snapshot and restore account-file state.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on any premature exit.
- Expected stderr fixture: `data/usage.out`.
- Temp capture path: `tmp/usage.out`.

**Dependencies**
- Shared scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Validation tool:
  - `../../../common/compare_file.pl`
- System command under test: `chpasswd`.
- File fixtures in local `config/etc/*` and `data/usage.out`.

**Integration role**
- Fits into Shadow’s usertools/PAM test matrix as a guardrail for argument parsing and non-destructive failure behavior.
- Confirms both UX contract (usage text + exit code) and safety contract (no writes to `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`).

**Risks / fragility**
- Exact `diff` against `data/usage.out` is brittle to wording/format changes in usage text.
- Exit code assumption (`2`) may vary if CLI parser behavior changes upstream.
- Relies on stable test harness behavior (`change_config`, path layout, temp directory presence).

**Study notes**
- Control flow intentionally bypasses `set -e` around the negative test via `&& exit 1 || { status=$?; }`.
- Final explicit restore + trap disable (`trap '' 0`) indicates successful completion path hygiene.
- Good example of “error-path test must prove no side effects.”

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/07_chpasswd_usage_bad_option/config.txt`

**Purpose**
- Human-readable fixture notes describing intended account/group topology for this test directory.

**Important symbols / configuration**
- Commented credential hints:
  - root password marker
  - `myuser` password marker
- Group-membership statements for `foo`, including asymmetric presence across `/etc/group` vs `/etc/gshadow` and admin/member combinations.

**Dependencies**
- Indirectly tied to generated fixture files under `config/etc/*` used by `chpasswd.test`.
- Consumed by test maintainers (documentation), not executed by shell.

**Integration role**
- Documents nuanced group state likely needed across tests in this scenario set (including split visibility between group and gshadow files).
- Supports reproducibility and review of why fixture files look unusual.

**Risks / fragility**
- If `config/etc/*` evolves without updating this text, documentation drift can mislead debugging.
- Plain-text notes are not machine-validated.

**Study notes**
- The file encodes edge-case group metadata (member/admin and file-level asymmetry), useful when interpreting compare-file checks after test runs.

