# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/chgpasswd.test

Source group: `group-005738-13e9a193fa56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/chgpasswd.test`

**Purpose**
- Validates `chgpasswd -e` behavior when `/etc/gshadow` is locked via `/etc/gshadow.lock`.
- Confirms failure is reported cleanly and no account database files are modified.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failure.
- `log_start`, `log_status`: suite logging hooks from common test helpers.
- `save_config` / `change_config` / `restore_config`: fixture lifecycle around real `/etc/*` files.
- Exit trap:
  - Default trap marks `FAILURE`, restores config, removes `/etc/gshadow.lock`.
  - On success path, trap is cleared (`trap '' 0`) after explicit `SUCCESS`.
- Core assertion pattern:
  - Creates `/etc/gshadow.lock`.
  - Runs:
    - `echo 'nogroup:test\nlp:test2' | chgpasswd -e 2>tmp/chgpasswd.err`
  - Expects non-zero exit (specifically `1`), and checks stderr against `data/chgpasswd.err`.
- File integrity checks via `../../../common/compare_file.pl` for:
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- `../../../common/config.sh`
- `../../../common/log.sh`
- `../../../common/compare_file.pl`
- Expected stderr fixture: `data/chgpasswd.err`
- Config snapshots under `config/etc/*`
- System tool under test: `chgpasswd`

**Integration role**
- Negative-path regression test in shadow’s group tools suite (`chgpasswd`, case `31_*locked_gshadow`).
- Ensures lock handling is enforced before any persistent file mutation.

**Risks / fragility**
- Requires permission to create/remove `/etc/gshadow.lock` and modify test-managed `/etc/*`.
- Exact `diff` on stderr is sensitive to message text changes (and potentially locale/environment differences).
- Assumes fixture users/groups (`nogroup`, `lp`) and baseline files are correctly provisioned by `change_config`.

**Study notes**
- Good example of “fail expected” handling under `set -e` using `&& exit 1 || { status=$?; }`.
- Demonstrates full-state validation, not just return code/message checks.

---

## `sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/config.txt`

**Purpose**
- No explicit per-test config content provided (empty file).

**Important symbols / configuration**
- None in file body.

**Dependencies / integration role**
- Presence likely follows suite convention for per-test metadata/overrides, but this case relies on default/common setup only.

**Risks**
- Empty config means all behavior depends on shared harness defaults; implicit assumptions live outside this file.

**Study notes**
- Treat as intentionally blank unless neighboring tests indicate required local overrides format.

