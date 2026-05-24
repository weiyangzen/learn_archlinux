# Research: sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config/etc/default/useradd

Source group: `group-005310-256e1bf79dde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupmod/06_groupmod_-g_no_gshadow_open_failure/config/etc/default/useradd`

- **Purpose**: Fixture copy of `/etc/default/useradd` used in a Shadow test environment. It defines default `useradd(8)` behavior for this test case’s synthetic root/config tree.
- **Important symbols/config**:
  - `SHELL=/bin/foobar` (intentionally nonstandard shell path).
  - `GROUP=10` (default primary group when applicable).
  - `HOME=/tmp`.
  - `INACTIVE=12`.
  - `EXPIRE=2007-12-02`.
  - Commented optional knobs: `SKEL`, `CREATE_MAIL_SPOOL`.
- **Dependencies**: Parsed by Shadow’s `useradd` configuration-reading logic (and any helper routines that consume `/etc/default/useradd`). Not directly a `groupmod` flag/config file.
- **Integration role in this work item**: Even though the test target is `groupmod -g` with gshadow-open failure, the fixture includes a broader `/etc` baseline; this file contributes environmental completeness and guards against accidental reliance on host defaults.
- **Risks/edge concerns**:
  - Nonexistent shell (`/bin/foobar`) can break tests if `useradd` execution is unexpectedly involved.
  - Very old `EXPIRE` date and unusual `HOME` could trigger behavior differences if date/home logic is touched.
  - If test unexpectedly depends on `useradd` defaults, these values may create side effects unrelated to gshadow failure handling.
- **Study notes**:
  - Verify whether this specific failure test ever invokes `useradd` paths or only ships this file as generic fixture data.
  - Cross-check sibling fixture files (`group`, `gshadow`, `login.defs`, test driver script) to confirm which configs are actually exercised by `groupmod`.

